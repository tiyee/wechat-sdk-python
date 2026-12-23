"""微信支付 V2 通用请求的数据模型."""

from typing import Annotated, Optional, Union

from pydantic import ConfigDict, Field

from ....core.models import BaseRequest, JSONObject, JSONValue

# Keep the XML spelling for the signature, including any leading zeros.
XMLPositiveInteger = Union[
    Annotated[int, Field(gt=0)], Annotated[str, Field(pattern=r"^0*[1-9][0-9]*$")]
]
XMLScalar = Union[str, int, float, bool]
XMLJSONField = Union[XMLScalar, JSONObject, list[JSONValue]]


class V2Request(BaseRequest):
    """微信支付 V2 业务字段.

    扩展字段使用 XML 标量，指定字段也支持内嵌 JSON。

    Attributes:
        detail: 订单商品明细。
        scene_info: 支付场景信息。
        attach: 随订单返回的附加数据。
        trades: 交易上报数据。
    """

    model_config = ConfigDict(extra="allow")
    __pydantic_extra__: dict[str, Optional[XMLScalar]] = Field(init=False)

    detail: Optional[XMLJSONField] = Field(None, description="订单商品明细")
    scene_info: Optional[XMLJSONField] = Field(None, description="支付场景信息")
    attach: Optional[XMLJSONField] = Field(None, description="随订单返回的附加数据")
    trades: Optional[XMLJSONField] = Field(None, description="交易上报数据")
