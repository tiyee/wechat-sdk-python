"""Shared request fields and media types for WeChat APIs."""

from contextlib import nullcontext
from functools import wraps
from inspect import iscoroutinefunction
from io import TextIOBase
from os import PathLike
from typing import (
    Annotated,
    Any,
    BinaryIO,
    Callable,
    ContextManager,
    Dict,
    TypeVar,
    Union,
)

from pydantic import BaseModel, ConfigDict, InstanceOf, PlainValidator, validate_call
from typing_extensions import ParamSpec

# Compile each public signature on first use. Preserve protocol types before signing.
validate_request = validate_call(
    config=ConfigDict(
        strict=True,
        hide_input_in_errors=True,
        arbitrary_types_allowed=True,
        defer_build=True,
    )
)


_Params = ParamSpec("_Params")
_Return = TypeVar("_Return")


def renamed_keywords(
    **aliases: str,
) -> Callable[[Callable[_Params, _Return]], Callable[_Params, _Return]]:
    """Accept former keyword names while exposing the current Python signature."""

    def decorate(method: Callable[_Params, _Return]) -> Callable[_Params, _Return]:
        @wraps(method)
        def call(*args, **kwargs):
            for previous, current in aliases.items():
                if previous in kwargs:
                    if current in kwargs:
                        raise TypeError(f"Use only one of {current!r} and {previous!r}")
                    kwargs[current] = kwargs.pop(previous)
            return method(*args, **kwargs)

        if iscoroutinefunction(method):

            @wraps(method)
            async def async_call(*args, **kwargs):
                return await call(*args, **kwargs)

            return async_call
        return call

    return decorate


def _readable_stream(value: Any) -> BinaryIO:
    if isinstance(value, TextIOBase) or not callable(getattr(value, "read", None)):
        raise ValueError("Expected a readable binary stream")
    return value


BinaryStream = Annotated[BinaryIO, PlainValidator(_readable_stream)]
JSON = Dict[str, Any]
File = Union[str, InstanceOf[PathLike], BinaryStream]
MediaResponse = Union[bytes, JSON]

RequestT = TypeVar("RequestT", bound=BaseModel)
RequestParser = Callable[[object], BaseModel]


def request_parser(model_class: type[RequestT]) -> Callable[[object], RequestT]:
    """创建请求体解析器，由接口指定的模型校验请求体字段。"""
    return model_class.model_validate


def parse_body(body: object, parser: RequestParser) -> JSON:
    """在编码或签名前校验请求体，并按微信字段名导出。"""
    return parser(body).model_dump(mode="json", by_alias=True, exclude_none=True)


def parse_query(model_class: type[BaseModel], params: JSON) -> JSON:
    """校验接口的查询字段并导出为 URL 参数。"""
    return model_class.model_validate(params).model_dump(
        mode="json", by_alias=True, exclude_none=True
    )


def fields(**values: Any) -> JSON:
    """Keep zero, false and empty collections when omitting optional fields."""
    return {key: value for key, value in values.items() if value is not None}


def open_media(media: File) -> ContextManager[BinaryIO]:
    if isinstance(media, (str, PathLike)):
        return open(media, "rb")
    return nullcontext(media)
