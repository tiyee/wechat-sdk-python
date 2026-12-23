"""Shared request fields and media types for WeChat APIs.

Attributes:
    validate_request: 校验接口实参的装饰器。
    JSON: 微信接口的 JSON 对象类型。
"""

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
    """Accept former keyword names while exposing the current Python signature.

    Args:
        **aliases (str): 旧关键字到当前 Python 参数名的映射。

    Returns:
        Callable[[Callable[_Params, _Return]], Callable[_Params, _Return]]: 接受旧参数名的装饰器。
    """

    def decorate(method: Callable[_Params, _Return]) -> Callable[_Params, _Return]:
        """包装方法以兼容旧版调用参数.

        Args:
            method (Callable[_Params, _Return]): 需要兼容旧参数的方法。

        Returns:
            Callable[_Params, _Return]: 兼容旧调用方式的方法。
        """

        @wraps(method)
        def call(*args, **kwargs):
            """转换兼容参数并调用原方法.

            Args:
                *args: 传递给目标函数的位置参数。
                **kwargs: 传递给目标函数的关键字参数。

            Returns:
                原方法的返回值。
            """
            for previous, current in aliases.items():
                if previous in kwargs:
                    if current in kwargs:
                        raise TypeError(f"Use only one of {current!r} and {previous!r}")
                    kwargs[current] = kwargs.pop(previous)
            return method(*args, **kwargs)

        if iscoroutinefunction(method):

            @wraps(method)
            async def async_call(*args, **kwargs):
                """转换兼容参数并异步调用原方法.

                Args:
                    *args: 传递给目标函数的位置参数。
                    **kwargs: 传递给目标函数的关键字参数。

                Returns:
                    原方法的返回值。
                """
                return await call(*args, **kwargs)

            return async_call
        return call

    return decorate


def _readable_stream(value: Any) -> BinaryIO:
    """检查上传对象是否为可读的二进制流.

    Args:
        value (Any): 上传文件的候选数据流。

    Returns:
        BinaryIO: 已确认可读的二进制流。
    """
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
    """创建请求体解析器，由接口指定的模型校验请求体字段.

    Args:
        model_class (type[RequestT]): 用于解析响应的模型类。

    Returns:
        Callable[[object], RequestT]: 按指定类型校验业务字段的函数。
    """
    return model_class.model_validate


def parse_body(body: object, parser: RequestParser) -> JSON:
    """在编码或签名前校验请求体，并按微信字段名导出.

    Args:
        body (object): 请求或回调的消息体。
        parser (RequestParser): 解析原始数据的函数。

    Returns:
        JSON: 通过校验的请求体字段。
    """
    return parser(body).model_dump(mode="json", by_alias=True, exclude_none=True)


def parse_query(model_class: type[BaseModel], params: JSON) -> JSON:
    """校验接口的查询字段并导出为 URL 参数.

    Args:
        model_class (type[BaseModel]): 用于校验请求数据的模型类。
        params (JSON): URL 查询参数。

    Returns:
        JSON: 通过校验的查询参数。
    """
    return model_class.model_validate(params).model_dump(
        mode="json", by_alias=True, exclude_none=True
    )


def fields(**values: Any) -> JSON:
    """Keep zero, false and empty collections when omitting optional fields.

    Args:
        **values (Any): 待处理的字段值。

    Returns:
        JSON: 需要提交的字段字典。
    """
    return {key: value for key, value in values.items() if value is not None}


def open_media(media: File) -> ContextManager[BinaryIO]:
    """打开素材并在使用结束后释放自有资源.

    Args:
        media (File): 素材文件或可读数据流。

    Returns:
        ContextManager[BinaryIO]: 管理文件读取过程的上下文管理器。
    """
    if isinstance(media, (str, PathLike)):
        return open(media, "rb")
    return nullcontext(media)
