"""微信公共组件的数据模型.

Attributes:
    REQUEST_FIELDS_CONFIG: 嵌套业务字段的校验配置。
    validate_json_object: 校验 JSON 对象的函数。
"""

from datetime import date
from typing import Annotated, Any, ClassVar, Literal, Optional, TypeVar, Union
from unicodedata import east_asian_width

from pydantic import (
    AfterValidator,
    AliasChoices,
    BaseModel,
    BeforeValidator,
    ConfigDict,
    Field,
    JsonValue,
    PlainSerializer,
    StrictInt,
    TypeAdapter,
    ValidationInfo,
    with_config,
)
from typing_extensions import TypedDict

# Literal[0, 1] also accepts booleans and integral floats without a strict check.
_Choice = TypeVar("_Choice", bound=int)
IntOption = Annotated[_Choice, BeforeValidator(TypeAdapter(StrictInt).validate_python)]
BinaryFlag = IntOption[Literal[0, 1]]

JSONNumber = Union[int, float]
JSONValue = JsonValue
JSONObject = dict[str, JSONValue]


REQUEST_FIELDS_CONFIG = ConfigDict(extra="allow", strict=True)


@with_config(REQUEST_FIELDS_CONFIG)
class RequestFields(TypedDict, total=False):
    """声明嵌套对象中需要校验的字段，允许微信接口的其他业务字段."""


_Fields = TypeVar("_Fields")
validate_json_object = TypeAdapter(
    JSONObject,
    config=ConfigDict(strict=True, allow_inf_nan=False, hide_input_in_errors=True),
).validate_python
# 先校验整个 JSON 对象。序列化时保留调用方显式传入的嵌套 null。
RequestObject = Annotated[
    _Fields,
    BeforeValidator(validate_json_object),
    PlainSerializer(lambda value: value, return_type=JSONObject),
]


def text_width(minimum: int, maximum: int) -> AfterValidator:
    """按微信说明的中英文宽度校验文本，全角字符计两个单位.

    Args:
        minimum (int): 允许的最小值。
        maximum (int): 允许的最大值。

    Returns:
        AfterValidator: 按字符宽度校验文本的验证器。
    """

    def validate(value: str) -> str:
        """校验当前字段值.

        Args:
            value (str): 当前字段的值。

        Returns:
            str: 校验通过的原始字段值。
        """
        width = sum(2 if east_asian_width(char) in ("F", "W") else 1 for char in value)
        if not minimum <= width <= maximum:
            raise ValueError(f"文本宽度须在 {minimum} 至 {maximum} 个半角字符之间")
        return value

    return AfterValidator(validate)


def max_utf8_bytes(limit: int) -> AfterValidator:
    """限制文本的 UTF-8 编码字节数.

    Args:
        limit (int): 允许的上限。

    Returns:
        AfterValidator: 限制 UTF-8 字节长度的验证器。
    """

    def validate(value: str) -> str:
        """校验当前字段值.

        Args:
            value (str): 当前字段的值。

        Returns:
            str: 校验通过的原始字段值。
        """
        if len(value.encode("utf-8")) > limit:
            raise ValueError(f"字段的 UTF-8 编码长度不能超过 {limit} 字节")
        return value

    return AfterValidator(validate)


def _as_date(value: str) -> date:
    """将日期文本转换为日期对象.

    Args:
        value (str): 待转换的日期字符串。

    Returns:
        date: 日期文本对应的日历日期。
    """
    digits = value.replace("-", "")
    return date(int(digits[:4]), int(digits[4:6]), int(digits[6:]))


def _calendar_date(value: str) -> str:
    """校验日期是否为有效日历日期.

    Args:
        value (str): 日期字符串。

    Returns:
        str: 校验通过的原始日期字符串。
    """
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
    """校验起止时间戳的顺序和跨度.

    Args:
        start (int): 区间起始值。
        end (int): 区间结束值。
        maximum (int): 允许的最大值。
        minimum (int): 允许的最小值。
    """
    if not isinstance(start, int) or not isinstance(end, int):
        raise ValueError("起止时间须使用整数时间戳")
    if not minimum <= end - start <= maximum:
        raise ValueError(f"起止时间差须在 {minimum} 至 {maximum} 秒之间")


def date_span(allowed_days: Union[range, tuple[int, ...]]) -> AfterValidator:
    """按起止日期之差校验查询区间，保留接口的日期字符串格式.

    Args:
        allowed_days (Union[range, tuple[int, ...]]): 允许查询的天数。

    Returns:
        AfterValidator: 校验日期跨度的验证器。
    """

    def validate(end: str, info: ValidationInfo) -> str:
        """校验当前字段值.

        Args:
            end (str): 区间结束值。
            info (ValidationInfo): Pydantic 提供的字段校验上下文。

        Returns:
            str: 校验通过的原始字段值。
        """
        begin = info.data.get("begin_date")
        if begin is not None:
            if (_as_date(end) - _as_date(begin)).days not in allowed_days:
                raise ValueError("起止日期超出接口允许的查询时间跨度")
        return end

    return AfterValidator(validate)


class _AliasedFields(BaseModel):
    """Keep earlier field names usable as attributes after a Python rename."""

    model_config = ConfigDict(validate_by_name=True)
    _wire_names: ClassVar[dict[str, str]] = {}

    @classmethod
    def __pydantic_init_subclass__(cls, **kwargs: Any) -> None:
        """建立 Python 属性名和协议字段名之间的映射.

        Args:
            **kwargs (Any): 传递给目标函数的关键字参数。
        """
        super().__pydantic_init_subclass__(**kwargs)
        cls._wire_names = {
            field.alias: name for name, field in cls.model_fields.items() if field.alias
        }
        for name, field in cls.model_fields.items():
            if isinstance(field.validation_alias, AliasChoices):
                for alias in field.validation_alias.choices:
                    if isinstance(alias, str):
                        cls._wire_names[alias] = name

    def __getattr__(self, name: str) -> Any:
        """解析兼容名称并读取对应属性.

        Args:
            name (str): 名称。

        Returns:
            Any: 与名称对应的对象或属性值。
        """
        if name in type(self)._wire_names:
            return getattr(self, type(self)._wire_names[name])
        return super().__getattr__(name)

    def __setattr__(self, name: str, value: Any) -> None:
        """将兼容字段名映射到 Python 属性后赋值.

        Args:
            name (str): 名称。
            value (Any): 目标属性的新值。
        """
        super().__setattr__(type(self)._wire_names.get(name, name), value)


class BaseRequest(_AliasedFields):
    """微信业务请求参数，严格校验类型和字段名."""

    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        allow_inf_nan=False,
        hide_input_in_errors=True,
        defer_build=True,
    )

    def to_payload(self) -> JSONObject:
        """按微信协议字段名导出 JSON 请求体，保留非空默认值，省略值为 None 的字段.

        Returns:
            JSONObject: 以协议字段名为键的请求字典。
        """
        return self.model_dump(mode="json", by_alias=True, exclude_none=True)


class EmptyRequest(BaseRequest):
    """请求体为一个空 JSON 对象."""


class BaseResponse(_AliasedFields):
    """微信结构化响应.

    保留上游新增的字段及微信协议中的别名。
    """

    model_config = ConfigDict(
        extra="allow",
        hide_input_in_errors=True,
        serialize_by_alias=True,
        defer_build=True,
    )


class StatusResponse(BaseResponse):
    """微信操作状态.

    部分接口只返回 errcode，部分接口使用字符串状态码。

    Attributes:
        err_code: 微信接口错误码，0 表示成功。协议字段为 errcode。
        err_msg: 微信接口返回的状态说明。协议字段为 errmsg。
    """

    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="微信接口错误码，0 表示成功"
    )
    err_msg: Optional[str] = Field(
        None, alias="errmsg", description="微信接口返回的状态说明"
    )


class AccessTokenResponse(BaseResponse):
    """当前账号的服务端调用凭据及其剩余有效秒数.

    Attributes:
        access_token: 获取到的凭证。
        expires_in: 接口调用凭据的有效期，单位为秒。
    """

    model_config = ConfigDict(strict=True)

    access_token: str = Field(min_length=1, description="获取到的凭证")
    expires_in: int = Field(gt=0, description="接口调用凭据的有效期，单位为秒")


class EmptyResponse(BaseResponse):
    """微信支付无应答包体时，SDK 返回空响应模型."""
