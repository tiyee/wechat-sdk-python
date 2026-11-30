from datetime import date
from typing import Annotated, Optional, TypeVar, Union
from unicodedata import east_asian_width

from pydantic import (
    AfterValidator,
    BaseModel,
    BeforeValidator,
    ConfigDict,
    Field,
    JsonValue,
    PlainSerializer,
    TypeAdapter,
    ValidationInfo,
    with_config,
)
from typing_extensions import TypedDict

JSONNumber = Union[int, float]
JSONValue = JsonValue
JSONObject = dict[str, JSONValue]


@with_config(ConfigDict(extra="allow", strict=True))
class RequestFields(TypedDict, total=False):
    """声明嵌套对象中需要校验的字段，允许微信接口的其他业务字段。"""


_Fields = TypeVar("_Fields")
_json_object = TypeAdapter(
    JSONObject, config=ConfigDict(strict=True, allow_inf_nan=False)
)
# 先校验整个 JSON 对象。序列化时保留调用方显式传入的嵌套 null。
RequestObject = Annotated[
    _Fields,
    BeforeValidator(_json_object.validate_python),
    PlainSerializer(lambda value: value, return_type=JSONObject),
]


def text_width(minimum: int, maximum: int) -> AfterValidator:
    """按微信说明的中英文宽度校验文本，全角字符计两个单位。"""

    def validate(value: str) -> str:
        width = sum(2 if east_asian_width(char) in ("F", "W") else 1 for char in value)
        if not minimum <= width <= maximum:
            raise ValueError(f"文本宽度须在 {minimum} 至 {maximum} 个半角字符之间")
        return value

    return AfterValidator(validate)


def max_utf8_bytes(limit: int) -> AfterValidator:
    def validate(value: str) -> str:
        if len(value.encode("utf-8")) > limit:
            raise ValueError(f"字段的 UTF-8 编码长度不能超过 {limit} 字节")
        return value

    return AfterValidator(validate)


def _as_date(value: str) -> date:
    digits = value.replace("-", "")
    return date(int(digits[:4]), int(digits[4:6]), int(digits[6:]))


def _calendar_date(value: str) -> str:
    _as_date(value)
    return value


ISODateString = Annotated[
    str, Field(pattern=r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$"), AfterValidator(_calendar_date)
]
CompactDateString = Annotated[
    str, Field(pattern=r"^[0-9]{8}$"), AfterValidator(_calendar_date)
]


def check_timestamp_span(
    start: int, end: int, maximum: int, *, minimum: int = 0
) -> None:
    if not isinstance(start, int) or not isinstance(end, int):
        raise ValueError("起止时间须使用整数时间戳")
    if not minimum <= end - start <= maximum:
        raise ValueError(f"起止时间差须在 {minimum} 至 {maximum} 秒之间")


def date_span(allowed_days: Union[range, tuple[int, ...]]) -> AfterValidator:
    """按起止日期之差校验查询区间，保留接口的日期字符串格式。"""

    def validate(end: str, info: ValidationInfo) -> str:
        begin = info.data.get("begin_date")
        if begin is not None:
            if (_as_date(end) - _as_date(begin)).days not in allowed_days:
                raise ValueError("起止日期超出接口允许的查询时间跨度")
        return end

    return AfterValidator(validate)


class BaseRequest(BaseModel):
    """微信业务请求参数，严格校验类型和字段名。"""

    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        allow_inf_nan=False,
        hide_input_in_errors=True,
        defer_build=True,
    )

    def to_payload(self) -> JSONObject:
        """按微信协议字段名导出 JSON 请求体，略去未提供的可选项。"""
        return self.model_dump(mode="json", by_alias=True, exclude_none=True)


class EmptyRequest(BaseRequest):
    """请求体为一个空 JSON 对象。"""


class BaseResponse(BaseModel):
    """微信结构化响应。保留上游新增的字段及微信协议中的别名。"""

    model_config = ConfigDict(
        extra="allow",
        hide_input_in_errors=True,
        serialize_by_alias=True,
        defer_build=True,
    )


class StatusResponse(BaseResponse):
    """微信操作状态。部分接口只返回 errcode，部分接口使用字符串状态码。"""

    errcode: Optional[Union[int, str]] = Field(
        None, description="微信接口错误码，0 表示成功"
    )
    errmsg: Optional[str] = Field(None, description="微信接口返回的状态说明")


class AccessTokenResponse(BaseResponse):
    """当前账号的服务端调用凭据及其剩余有效秒数。"""

    model_config = ConfigDict(strict=True)

    access_token: str = Field(min_length=1, description="获取到的凭证")
    expires_in: int = Field(gt=0, description="接口调用凭据的有效期，单位为秒")


class EmptyResponse(BaseResponse):
    """微信支付无应答包体时，SDK 返回空响应模型。"""
