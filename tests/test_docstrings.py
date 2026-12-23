"""Check the SDK's docstring rules beyond Ruff's public API checks."""

import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)


def section(doc, title):
    """Read one Google-style section, including continuations and bullet lists."""
    _, _, content = doc.partition(f"\n{title}:\n")
    return re.split(r"\n(?=\S)", content, maxsplit=1)[0].rstrip()


def entries(doc, title):
    for line in section(doc, title).splitlines():
        if line.startswith("    ") and not line.startswith("     "):
            key, _, description = line.strip().partition(": ")
            assert description.strip(), line
            yield key


def check_method(node, doc, location):
    args = node.args
    params = [
        arg
        for arg in [
            *args.posonlyargs,
            *args.args,
            args.vararg,
            *args.kwonlyargs,
            args.kwarg,
        ]
        if arg and arg.arg not in {"self", "cls"}
    ]
    documented = list(entries(doc, "Args"))
    assert [key.split(" (")[0].lstrip("*") for key in documented] == [
        arg.arg for arg in params
    ], location
    result = section(doc, "Returns")
    if node.returns and ast.unparse(node.returns) not in ("None", "NoReturn"):
        assert result or section(doc, "Yields"), location
    if not doc.startswith("接口英文名："):
        return
    assert re.match(r"接口英文名：\S[^\n]*\.\n\n该接口用于.+。", doc), location
    for arg, key in zip(params, documented):
        assert key.lstrip("*") == f"{arg.arg} ({ast.unparse(arg.annotation)})", location
        if (
            location[0].parts[:2] == ("src", "work")
            and arg is args.kwarg
            and ast.unparse(arg.annotation).startswith("Unpack[")
        ):
            # Nested descriptions must not be mistaken for method parameters.
            fields = section(doc, "Args").partition(f"    {key}: ")[2]
            assert re.search(r"^        \w+: \S", fields, re.M), location
    assert result.startswith(f"    {ast.unparse(node.returns)}: "), location
    assert result.partition(": ")[2].strip(), location


def is_overload(node):
    return any(
        isinstance(d, ast.Name) and d.id == "overload"
        for d in getattr(node, "decorator_list", ())
    )


def check_members(node, doc, location, resource):
    attributes = set(entries(doc, "Attributes"))
    for member in node.body:
        if isinstance(member, ast.AnnAssign) and isinstance(member.target, ast.Name):
            name = member.target.id
            if not name.startswith("_"):
                assert name in attributes, (location, name)
        if (
            resource
            and isinstance(node, ast.ClassDef)
            and isinstance(member, FUNCTIONS)
        ):
            if not member.name.startswith("_") and not is_overload(member):
                assert (ast.get_docstring(member) or "").startswith("接口英文名："), (
                    location,
                    member.name,
                )


def test_sdk_docstrings():
    for folder in ("src", "wechat_sdk"):
        for path in (ROOT / folder).rglob("*.py"):
            relative = path.relative_to(ROOT)
            resource = bool({"api", "aio_api"}.intersection(relative.parts))
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            for node in ast.walk(tree):
                if not isinstance(node, (ast.Module, ast.ClassDef, *FUNCTIONS)):
                    continue
                if is_overload(node):
                    continue
                location = (relative, getattr(node, "lineno", 1))
                doc = ast.get_docstring(node)
                assert doc and doc.splitlines()[0].endswith("."), location
                assert not re.search(
                    r"^:(?:param |type |returns:|rtype:)", doc, re.M
                ), location
                if isinstance(node, FUNCTIONS):
                    check_method(node, doc, location)
                else:
                    check_members(node, doc, location, resource)
