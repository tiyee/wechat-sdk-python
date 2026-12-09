"""Serialization of top-level WeCom TypedDict fields with explicit protocol aliases."""

from functools import lru_cache
from typing import Annotated, get_args, get_origin, get_type_hints

from pydantic import ConfigDict, TypeAdapter, ValidationError, with_config
from pydantic.fields import FieldInfo
from pydantic_core import PydanticCustomError
from typing_extensions import Required

from ..core.models import JSONObject, validate_json_object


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


@lru_cache(maxsize=None)
def _body_adapter(schema: type) -> TypeAdapter:
    return TypeAdapter(with_config(ConfigDict(hide_input_in_errors=True))(schema))


def wire_body(
    schema: type, fields: JSONObject, *, required=(), any_of=()
) -> JSONObject:
    """Translate declared top-level keys and keep extra fields and nested data intact."""
    body = {}
    aliases = _wire_names(schema)
    for name, value in fields.items():
        key = aliases.get(name, name)
        if key in body and body[key] != value:
            raise ValueError(f"Values for {key} and its Python alias must match")
        body[key] = value
    errors = []
    for key in sorted(schema.__required_keys__.union(required)):
        wire_name = wire_key(schema, key)
        if wire_name not in body:
            errors.append({"type": "missing", "loc": (key,), "input": None})
        elif body[wire_name] is None:
            errors.append(
                {
                    "type": PydanticCustomError("null_field", "Field cannot be null"),
                    "loc": (key,),
                    "input": None,
                }
            )
    if any_of and all(body.get(wire_key(schema, key)) in (None, "") for key in any_of):
        errors.append(
            {
                "type": PydanticCustomError(
                    "missing_alternative",
                    "Provide at least one of {keys}",
                    {"keys": ", ".join(any_of)},
                ),
                "loc": (),
                "input": None,
            }
        )
    if errors:
        raise ValidationError.from_exception_data(
            schema.__name__, errors, hide_input=True
        )
    # Top-level aliases are resolved above. Nested dictionaries use protocol keys.
    _body_adapter(schema).validate_python(
        body, strict=True, by_alias=True, by_name=False
    )
    return validate_json_object(body)
