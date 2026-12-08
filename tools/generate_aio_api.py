"""Regenerate the asyncio resources with `uv run python tools/generate_aio_api.py`."""

import ast
import subprocess
from os.path import commonpath
from pathlib import Path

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
    return path.parent if path.name == "__init__.py" else path.with_suffix("")


def mirrored_import(node, source, destination, async_modules):
    # Resolve against the original package before moving the resource.
    parent = source.parents[node.level - 1]
    target = parent.joinpath(*node.module.split(".")) if node.module else parent
    target = async_modules.get(target, target)
    shared = commonpath((destination.parent, target))
    level = len(destination.parent.relative_to(shared).parts) + 1
    return "." * level + ".".join(target.relative_to(shared).parts)


def render(source, destination, async_modules):
    content = source.read_text(encoding="utf-8")
    # AST positions are UTF-8 byte offsets, including in Chinese source files.
    data = content.encode()
    offsets = [0]
    for line in data.splitlines(keepends=True):
        offsets.append(offsets[-1] + len(line))

    edits = []

    def insert(node, value):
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

    for cls in (n for n in tree.body if isinstance(n, ast.ClassDef)):
        methods = [n for n in cls.body if isinstance(n, ast.FunctionDef)]
        asynchronous = set()
        for method in methods:
            for call in (n for n in ast.walk(method) if isinstance(n, ast.Call)):
                if not isinstance(call.func, ast.Attribute):
                    continue
                receiver = ast.unparse(call.func.value)
                name = call.func.attr
                if receiver == "self.client" and name in CLIENT_CALLS:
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

    for start, end, value in sorted(edits, reverse=True):
        data = data[:start] + value + data[end:]
    content = data.decode()
    header = (
        f"# Generated from {source.relative_to(ROOT)} by tools/generate_aio_api.py.\n"
    )
    destination.parent.mkdir(exist_ok=True, parents=True)
    destination.write_text(header + content, encoding="utf-8")


def main():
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
        render(source, destination, async_modules)
    (aipay / "aio_api/__init__.py").write_text(
        '"""Asynchronous x402 payment resources."""\n'
    )
    packages = [str(p) for p in sorted(SRC.rglob("aio_api"))]
    subprocess.run(["ruff", "check", "--select", "I", "--fix", *packages], check=True)
    subprocess.run(["ruff", "format", *packages], check=True)


if __name__ == "__main__":
    main()
