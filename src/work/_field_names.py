"""Serialization of top-level WeCom TypedDict fields with explicit protocol aliases."""

from functools import lru_cache
from typing import Annotated, get_args, get_origin, get_type_hints

from pydantic.fields import FieldInfo
from typing_extensions import Required

from wechat_sdk.core.models import JSONObject


@lru_cache(maxsize=None)
def _wire_names(schema: type) -> dict[str, str]:
    names = {}
    for name, annotation in get_type_hints(schema, include_extras=True).items():
        if get_origin(annotation) is Required:
            (annotation,) = get_args(annotation)
        if get_origin(annotation) is Annotated:
            for metadata in get_args(annotation)[1:]:
                if isinstance(metadata, FieldInfo) and metadata.alias:
                    names[name] = metadata.alias
    return names


def wire_key(schema: type, name: str) -> str:
    """Return the protocol spelling of a declared Python field."""
    return _wire_names(schema).get(name, name)


def wire_body(schema: type, fields: JSONObject) -> JSONObject:
    """Translate declared top-level keys and keep extra fields and nested data intact."""
    body = {}
    aliases = _wire_names(schema)
    for name, value in fields.items():
        key = aliases.get(name, name)
        if key in body and body[key] != value:
            raise ValueError(f"Values for {key} and its Python alias must match")
        body[key] = value
    return body
