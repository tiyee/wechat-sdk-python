"""企业微信对外收款的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class GetBillListBody(TypedDict, total=False):
    """获取对外收款记录的 JSON 业务字段.

    Attributes:
        begin_time: 开始时间。
        end_time: 结束时间。
        payee_user_id: 收款人用户 ID。协议字段为 payee_userid。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    begin_time: Required[int]
    end_time: Required[int]
    payee_user_id: Annotated[str, Field(alias="payee_userid")]
    cursor: str
    limit: int


class GetBillListResponse(StatusResponse):
    """获取对外收款记录的返回字段.

    Attributes:
        next_cursor: 分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段。
        bill_list: 交易单详情列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段",
    )
    bill_list: JSONValue = Field(None, description="交易单详情列表")


class GetFundFlowBody(TypedDict, total=False):
    """获取资金流水的 JSON 业务字段.

    Attributes:
        begin_time: 开始时间。
        end_time: 结束时间。
        mch_id: 商户号。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    begin_time: Required[int]
    end_time: Required[int]
    mch_id: str
    cursor: str
    limit: int


class GetFundFlowResponse(StatusResponse):
    """获取资金流水的返回字段.

    Attributes:
        next_cursor: 分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段。
        fund_flow_list: 资金流水记录列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段",
    )
    fund_flow_list: JSONValue = Field(None, description="资金流水记录列表")


class GetPaymentInfoBody(TypedDict, total=False):
    """获取收款项目的商户单号的 JSON 业务字段.

    Attributes:
        payment_id: 支付 ID。
    """

    payment_id: Required[str]


class GetPaymentInfoResponse(StatusResponse):
    """获取收款项目的商户单号的返回字段.

    Attributes:
        bill_list: 账单列表。
    """

    bill_list: JSONValue = Field(None, description="bill_list")


class GetMerchantBody(TypedDict, total=False):
    """查询商户号详情的 JSON 业务字段.

    Attributes:
        mch_id: 商户号。
    """

    mch_id: Required[str]


class GetMerchantResponse(StatusResponse):
    """查询商户号详情的返回字段.

    Attributes:
        bind_status: 商户号绑定状态。
        mch_id: 微信支付商户号,不超过32字节。
        merchant_name: 微信支付商户号全称，不超过50字节。
        allow_use_scope: 该商户号使用范围，仅当商户号已绑定时才返回。
    """

    bind_status: JSONValue = Field(None, description="商户号绑定状态")
    mch_id: JSONValue = Field(None, description="微信支付商户号,不超过32字节")
    merchant_name: JSONValue = Field(
        None, description="微信支付商户号全称，不超过50字节"
    )
    allow_use_scope: JSONValue = Field(
        None, description="该商户号使用范围，仅当商户号已绑定时才返回"
    )


class SetMchUseScopeBody(TypedDict, total=False):
    """设置商户号使用范围的 JSON 业务字段.

    Attributes:
        mch_id: 商户号。
        allow_use_scope: 允许使用的范围。
    """

    mch_id: Required[str]
    allow_use_scope: Required[JSONObject]


GetmerchantBody = GetMerchantBody
GetmerchantResponse = GetMerchantResponse
