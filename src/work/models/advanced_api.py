from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CancelOrderBody(TypedDict, total=False):
    """取消订单的 JSON 业务字段。"""

    order_id: Required[JSONValue]


class CreateOrderBody(TypedDict, total=False):
    """为企业下单购买高级接口的 JSON 业务字段。"""

    advanced_api_type: JSONValue
    custom_corp_id: Required[Annotated[JSONValue, Field(alias="custom_corpid")]]
    buyer_user_id: Required[Annotated[JSONValue, Field(alias="buyer_userid")]]
    order_type: JSONValue
    chat_archive_api: JSONObject
    doc_archive_api: JSONObject


class CreateOrderResponse(StatusResponse):
    """为企业下单购买高级接口的返回字段。"""

    order_id: JSONValue = Field(None, description="订单号")


class GetCorpBuyInfoBody(TypedDict, total=False):
    """获取企业已购信息的 JSON 业务字段。"""

    advanced_api_type: Required[JSONValue]
    custom_corp_id: Required[Annotated[JSONValue, Field(alias="custom_corpid")]]


class GetCorpBuyInfoResponse(StatusResponse):
    """获取企业已购信息的返回字段。"""

    chat_archive_api_buy_info: JSONValue = Field(
        None, description="“会话内容数据接口”的购买信息, advanced_api_type为1时返回"
    )
    doc_acthive_api_buy_info: JSONValue = Field(
        None, description="doc_acthive_api_buy_info"
    )


class GetOrderBody(TypedDict, total=False):
    """获取订单详情的 JSON 业务字段。"""

    order_id: Required[JSONValue]


class GetOrderResponse(StatusResponse):
    """获取订单详情的返回字段。"""

    order: JSONValue = Field(None, description="参考Order结构说明")


class ListOrderBody(TypedDict, total=False):
    """获取订单列表的 JSON 业务字段。"""

    custom_corp_id: Annotated[JSONValue, Field(alias="custom_corpid")]
    start_time: JSONValue
    end_time: JSONValue
    advanced_api_type: Required[JSONValue]
    cursor: JSONValue
    limit: JSONValue


class ListOrderResponse(StatusResponse):
    """获取订单列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    has_more: JSONValue = Field(None, description="是否有更多")
    order_list: JSONValue = Field(None, description="订单列表")


class SubmitPayBody(TypedDict, total=False):
    """使用余额支付订单的 JSON 业务字段。"""

    payer_user_id: Required[Annotated[JSONValue, Field(alias="payer_userid")]]
    order_id: Required[JSONValue]
