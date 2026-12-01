from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetBillListBody(TypedDict, total=False):
    """获取对外收款记录的 JSON 业务字段。"""

    begin_time: Required[JSONValue]
    end_time: Required[JSONValue]
    payee_user_id: Annotated[JSONValue, Field(alias="payee_userid")]
    cursor: JSONValue
    limit: JSONValue


class GetBillListResponse(StatusResponse):
    """获取对外收款记录的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段",
    )
    bill_list: JSONValue = Field(None, description="交易单详情列表")


class GetFundFlowBody(TypedDict, total=False):
    """获取资金流水的 JSON 业务字段。"""

    begin_time: Required[JSONValue]
    end_time: Required[JSONValue]
    mch_id: JSONValue
    cursor: JSONValue
    limit: JSONValue


class GetFundFlowResponse(StatusResponse):
    """获取资金流水的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段",
    )
    fund_flow_list: JSONValue = Field(None, description="资金流水记录列表")


class GetPaymentInfoBody(TypedDict, total=False):
    """获取收款项目的商户单号的 JSON 业务字段。"""

    payment_id: Required[JSONValue]


class GetPaymentInfoResponse(StatusResponse):
    """获取收款项目的商户单号的返回字段。"""

    bill_list: JSONValue = Field(None, description="bill_list")


class GetMerchantBody(TypedDict, total=False):
    """查询商户号详情的 JSON 业务字段。"""

    mch_id: Required[JSONValue]


class GetMerchantResponse(StatusResponse):
    """查询商户号详情的返回字段。"""

    bind_status: JSONValue = Field(None, description="商户号绑定状态")
    mch_id: JSONValue = Field(None, description="微信支付商户号,不超过32字节")
    merchant_name: JSONValue = Field(
        None, description="微信支付商户号全称，不超过50字节"
    )
    allow_use_scope: JSONValue = Field(
        None, description="该商户号使用范围，仅当商户号已绑定时才返回"
    )


class SetMchUseScopeBody(TypedDict, total=False):
    """设置商户号使用范围的 JSON 业务字段。"""

    mch_id: Required[JSONValue]
    allow_use_scope: Required[JSONObject]


GetmerchantBody = GetMerchantBody
GetmerchantResponse = GetMerchantResponse
