from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, max_utf8_bytes
from ...core.models import StatusResponse as StatusResponse


class GetInvoiceListResponse(StatusResponse):
    """获取发票列表的返回字段。"""

    has_more: Optional[int] = Field(None, description="是否有更多")
    next_cursor: Optional[str] = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    invoice_list: Optional[list[JSONObject]] = Field(None, description="发票列表")


class GetOrderDetailResponse(StatusResponse):
    """获取收款订单详情的返回字段。"""

    pay_order: Optional[JSONObject] = Field(None, description="订单详情")


class GetOrderListResponse(StatusResponse):
    """获取收款订单列表的返回字段。"""

    next_cursor: Optional[str] = Field(
        None, description="分页游标，下次请求时填写以获取之后分页的记录"
    )
    has_more: Optional[int] = Field(None, description="是否还有更多数据")
    pay_order_list: Optional[list[JSONObject]] = Field(None, description="订单列表")


class OrderSignatureFields(TypedDict, total=False):
    nonce_str: str
    ts: int


class OpenOrderBody(OrderSignatureFields, total=False):
    """收款订单的顶层业务参数，商品明细沿用对应产品的协议字段。"""

    business_type: int
    custom_corp_id: Annotated[str, Field(alias="custom_corpid")]
    pay_type: int
    bank_receipt_media_id: str
    creator: str
    product_list: JSONObject


class OpenOrderResponse(StatusResponse):
    """创建收款订单的返回字段。"""

    order_id: Optional[str] = Field(None, description="收款订单号")
    order_url: Optional[str] = Field(
        None,
        description="收款订单链接客户支付订单为订单支付链接，服务商代支付和免支付订单为订单确认链接",
    )
    origin_price: Optional[int] = Field(
        None, description="原价，单位分, 仅部分可以确定价格的请求下会返回"
    )
    paid_price: Optional[int] = Field(
        None,
        description="折后价，单位分, 仅部分可以确定价格的请求下会返回代开发应用的原价和折后价一致",
    )


class OrderIdBody(OrderSignatureFields):
    order_id: str


class GetInvoiceListBody(TypedDict, total=False):
    start_time: int
    end_time: int
    cursor: str
    limit: Annotated[int, Field(ge=0, le=100)]


class GetOrderListBody(OrderSignatureFields, total=False):
    business_type: int
    start_time: int
    end_time: int
    cursor: str
    limit: Required[Annotated[int, Field(ge=1, le=2000)]]


class MarkInvoiceStatusRequestBody(TypedDict):
    order_id: Annotated[str, Field(min_length=1)]
    oper_user_id: Annotated[str, Field(alias="oper_userid", min_length=1)]
    invoice_status: Annotated[int, Field(ge=1, le=3)]
    invoice_note: Annotated[str, max_utf8_bytes(200)]
