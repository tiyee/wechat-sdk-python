"""Regenerate the asyncio resources with `uv run python tools/generate_aio_api.py`."""

import ast
import re
import subprocess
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


def render(source, destination):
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
    content = re.sub(
        r"(from wechat_sdk\.(?:channels|miniapp|official_account|pay(?:\.v2)?|store|work))\.api\b",
        r"\1.aio_api",
        content,
    )
    content = content.replace(
        "from wechat_sdk.miniapp.base_api import",
        "from wechat_sdk.miniapp.aio_api._base import",
    )
    content = re.sub(
        r"from (\.+)base_api import OfficialAccountAPI",
        "from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI",
        content,
    )
    if "api" not in source.relative_to(SRC).parts:
        # Product base modules and x402 move one level deeper into aio_api.
        content = re.sub(r"^(\s*from )(\.+)", r"\1.\2", content, flags=re.M)
    header = (
        f"# Generated from {source.relative_to(ROOT)} by tools/generate_aio_api.py.\n"
    )
    destination.parent.mkdir(exist_ok=True, parents=True)
    destination.write_text(header + content, encoding="utf-8")


def main():
    roots = sorted(SRC.rglob("api"))
    for api in roots:
        for path in sorted(api.rglob("*.py")):
            render(path, api.parent / "aio_api" / path.relative_to(api))
    for product in ("miniapp", "official_account"):
        render(SRC / product / "base_api.py", SRC / product / "aio_api/_base.py")
    aipay = SRC / "pay/aipay"
    render(aipay / "x402.py", aipay / "aio_api/x402.py")
    (aipay / "aio_api/__init__.py").write_text(
        '"""Asynchronous x402 payment resources."""\n'
    )
    packages = [str(p) for p in sorted(SRC.rglob("aio_api"))]
    subprocess.run(["ruff", "check", "--select", "I", "--fix", *packages], check=True)
    subprocess.run(["ruff", "format", *packages], check=True)


if __name__ == "__main__":
    main()
