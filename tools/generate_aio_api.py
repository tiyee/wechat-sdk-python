"""Regenerate the asyncio resources with `uv run python tools/generate_aio_api.py`."""

import argparse
import ast
import subprocess
from os.path import commonpath
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"

# Only calls that perform I/O change. Parsers, signing and credential access
# are still the synchronous functions used by the original resource.
RESOURCE_CALLS = {
    "_request",
    "_upload",
    "_multipart",
    "_xpay",
    "_encryptable_request",
    "_call",
    "_advertising",
    "_upload_article_image",
    "_image_request",
    "_upload_image",
}
CLIENT_CALLS = {
    "_encryptable_request",
    "_b2b_request",
    "_xpay",
    "_send",
    "_sensitive_request",
    "_download",
    "_upload_image",
}


def module_path(path):
    """将源文件路径转换为模块路径.

    Args:
        path: Python 文件路径。

    Returns:
        Path: 包目录或去掉扩展名的模块路径。
    """
    return path.parent if path.name == "__init__.py" else path.with_suffix("")


def mirrored_import(node, source, destination, async_modules):
    """计算生成模块使用的相对导入路径.

    Args:
        node: 相对导入语句。
        source: 同步文件路径。
        destination: 异步文件路径。
        async_modules: 同步模块到异步模块的路径映射。

    Returns:
        str: 相对于异步文件的新导入路径。
    """
    # Resolve against the original package before moving the resource.
    parent = source.parents[node.level - 1]
    target = parent.joinpath(*node.module.split(".")) if node.module else parent
    target = async_modules.get(target, target)
    shared = commonpath((destination.parent, target))
    level = len(destination.parent.relative_to(shared).parts) + 1
    return "." * level + ".".join(target.relative_to(shared).parts)


def render(source, destination, async_modules):
    """按同步接口的语法树生成异步资源.

    Args:
        source: 同步文件路径。
        destination: 异步文件路径。
        async_modules: 同步模块到异步模块的路径映射。

    Returns:
        str: 包含生成标记的异步文件内容。
    """
    content = source.read_text(encoding="utf-8")
    # AST positions are UTF-8 byte offsets, including in Chinese source files.
    data = content.encode()
    offsets = [0]
    for line in data.splitlines(keepends=True):
        offsets.append(offsets[-1] + len(line))

    edits = []

    def insert(node, value):
        """在语法节点前记录文本插入操作.

        Args:
            node: 定位插入点的语法节点。
            value: 插入的文本。
        """
        pos = offsets[node.lineno - 1] + node.col_offset
        edits.append((pos, pos, value.encode()))

    tree = ast.parse(content)
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.level:
            original = "." * node.level + (node.module or "")
            replacement = mirrored_import(node, source, destination, async_modules)
            if replacement != original:
                start = offsets[node.lineno - 1] + node.col_offset + len("from ")
                edits.append((start, start + len(original), replacement.encode()))

    work = SRC / "work" in source.parents
    needs_thread = False
    for cls in (n for n in tree.body if isinstance(n, ast.ClassDef)):
        methods = [n for n in cls.body if isinstance(n, ast.FunctionDef)]
        asynchronous = set()
        for method in methods:
            if work and any(
                ast.unparse(d) == "overload" for d in method.decorator_list
            ):
                asynchronous.add(method.name)
            for call in (n for n in ast.walk(method) if isinstance(n, ast.Call)):
                if (
                    work
                    and isinstance(call.func, ast.Name)
                    and call.func.id
                    in {
                        "multipart_media",
                        "payment_image",
                    }
                ):
                    # Preparing a multipart body may read a non-seekable stream.
                    start = offsets[call.lineno - 1] + call.col_offset
                    end = offsets[call.args[0].lineno - 1] + call.args[0].col_offset
                    edits.append(
                        (start, end, f"await _run_sync_io({call.func.id}, ".encode())
                    )
                    needs_thread = True
                    continue
                if not isinstance(call.func, ast.Attribute):
                    continue
                receiver = ast.unparse(call.func.value)
                name = call.func.attr
                if (
                    work
                    and receiver == "self.client"
                    and name in {"_suite_credentials", "_model_credentials"}
                ):
                    pos = offsets[call.func.end_lineno - 1] + call.func.end_col_offset
                    edits.append((pos - len(name) + 1, pos - len(name) + 1, b"a"))
                elif receiver == "self.client" and name in CLIENT_CALLS:
                    # Add the mode after positional arguments and before **options.
                    if call.keywords:
                        insert(call.keywords[0], "asynchronous=True, ")
                    else:
                        arg = call.args[-1]
                        pos = offsets[arg.end_lineno - 1] + arg.end_col_offset
                        edits.append((pos, pos, b", asynchronous=True"))
                elif receiver in ("self", "super()") and name in RESOURCE_CALLS:
                    if name == "_request":
                        pos = (
                            offsets[call.func.end_lineno - 1] + call.func.end_col_offset
                        )
                        edits.append((pos - len(name), pos, b"_arequest"))
                    elif name == "_call":
                        insert(call.keywords[0], "asynchronous=True, ")
                else:
                    continue
                insert(call, "await ")
                asynchronous.add(method.name)

        for method in methods:
            if method.name in asynchronous:
                insert(method, "async ")
                if method.name == "_request":
                    pos = offsets[method.lineno - 1] + method.col_offset + len("def ")
                    edits.append((pos, pos + len("_request"), b"_arequest"))
            elif (ast.get_docstring(method) or "").startswith("接口英文名："):
                raise ValueError(f"Missing async dispatch for {source}:{method.name}")

    if needs_thread:
        first = next(
            n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))
        )
        level = len(destination.relative_to(SRC).parts)
        insert(first, "from " + "." * level + "_transport import _run_sync_io\n")
    for start, end, value in sorted(edits, reverse=True):
        data = data[:start] + value + data[end:]
    content = data.decode()
    header = (
        f"# Generated from {source.relative_to(ROOT)} by tools/generate_aio_api.py.\n"
    )
    return header + content


def generate(stage, check):
    """在临时目录生成资源，格式化后检查差异或更新目标文件.

    Args:
        stage: 临时输出目录。
        check: 为真时仅校验，不写入源代码目录。
    """
    resources = {}
    for api in sorted(SRC.rglob("api")):
        for source in sorted(api.rglob("*.py")):
            resources[source] = api.parent / "aio_api" / source.relative_to(api)
    for product in ("miniapp", "official_account"):
        resources[SRC / product / "base_api.py"] = SRC / product / "aio_api/_base.py"
    aipay = SRC / "pay/aipay"
    resources[aipay / "x402.py"] = aipay / "aio_api/x402.py"

    async_modules = {
        module_path(source): module_path(destination)
        for source, destination in resources.items()
    }
    for source, destination in resources.items():
        output = stage / destination.relative_to(SRC)
        output.parent.mkdir(exist_ok=True, parents=True)
        output.write_text(render(source, destination, async_modules), encoding="utf-8")
    (stage / "pay/aipay/aio_api/__init__.py").write_text(
        '"""Asynchronous x402 payment resources."""\n'
    )
    for args in (["check", "--select", "I", "--fix"], ["format"]):
        subprocess.run(
            ["ruff", *args, "--config", str(ROOT / "pyproject.toml"), str(stage)],
            check=True,
        )
    expected = {p.relative_to(stage) for p in stage.rglob("*.py")}
    current = {
        p.relative_to(SRC)
        for folder in SRC.rglob("aio_api")
        for p in folder.rglob("*.py")
    }
    changed = sorted(
        p
        for p in expected
        if p not in current or (stage / p).read_bytes() != (SRC / p).read_bytes()
    )
    if current - expected or (check and changed):
        raise SystemExit(
            f"Extra resources: {sorted(current - expected)}. Missing or changed: {changed}"
        )
    for relative in changed:
        target = SRC / relative
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_bytes((stage / relative).read_bytes())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    with TemporaryDirectory() as temp:
        generate(Path(temp), parser.parse_args().check)
