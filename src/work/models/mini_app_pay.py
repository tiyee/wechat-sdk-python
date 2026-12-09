from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import ISODateString, JSONObject, JSONValue, RequestFields
from ...core.models import StatusResponse as StatusResponse


class ApplyMchBody(TypedDict, total=False):
    """提交创建对外收款账户的申请单的 JSON 业务字段。"""

    out_request_no: Required[str]
    organization_type: Required[int]
    business_license_info: Required[JSONObject]
    finance_institution_info: JSONObject
    merchant_short_name: Required[str]
    id_card_info: Required[JSONObject]
    owner: bool
    ubo_info: JSONObject
    contact_info: Required[JSONObject]
    account_info: Required[JSONObject]
    sales_scene_info: Required[JSONObject]
    business_id: Required[int]
    qualifications: JSONObject
    business_addition_pics: JSONObject
    user_id: Required[Annotated[str, Field(alias="userid")]]


class ApplyMchResponse(StatusResponse):
    """提交创建对外收款账户的申请单的返回字段。"""

    error_description: JSONValue = Field(None, description="返回的具体错误信息")


class CloseOrderBody(TypedDict, total=False):
    """关闭订单的 JSON 业务字段。"""

    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    out_trade_no: Required[str]


class OrderAmount(RequestFields):
    total: int
    currency: Literal["CNY"]


class RefundAmount(OrderAmount):
    refund: int


class OrderPayer(RequestFields):
    openid: Annotated[str, Field(min_length=1, max_length=128)]


class StoreInfo(RequestFields, total=False):
    id: Required[Annotated[str, Field(min_length=1, max_length=32)]]
    name: str
    area_code: str
    address: str


class SceneInfo(RequestFields, total=False):
    payer_client_ip: Required[Annotated[str, Field(min_length=1, max_length=45)]]
    device_id: str
    store_info: StoreInfo


class GoodsDetail(RequestFields, total=False):
    merchant_goods_id: Required[str]
    wechatpay_goods_id: str
    goods_name: str
    quantity: Required[int]
    unit_price: Required[int]


class OrderDetail(RequestFields, total=False):
    cost_price: int
    invoice_id: str
    goods_detail: list[GoodsDetail]


class CreateOrderBody(TypedDict, total=False):
    """小程序下单的 JSON 业务字段。"""

    app_id: Required[Annotated[str, Field(alias="appid")]]
    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    out_trade_no: Required[str]
    description: Required[str]
    scene_key: Annotated[str, Field(alias="scenekey")]
    amount: Required[OrderAmount]
    payer: Required[OrderPayer]
    time_expire: str
    attach: str
    goods_tag: str
    scene_info: SceneInfo
    detail: OrderDetail


class CreateOrderResponse(StatusResponse):
    """小程序下单的返回字段。"""

    prepay_id: JSONValue = Field(None, description="预支付交易会话标识")


class GetApplymentStatusBody(TypedDict, total=False):
    """查询申请单状态的 JSON 业务字段。"""

    out_request_no: Required[str]


class GetApplymentStatusResponse(StatusResponse):
    """查询申请单状态的返回字段。"""

    status: JSONValue = Field(
        None, description="申请单的具体状态，参考申请单状态参数说明"
    )
    apply_state: JSONValue = Field(
        None, description="申请单当前所处阶段，对应关系参考申请阶段对应关系"
    )
    real_sign_state: JSONValue = Field(
        None, description="当前签约阶段，对应关系参考签约阶段对应关系"
    )
    reject_reason: JSONValue = Field(None, description="驳回理由")


class GetBillBody(TypedDict, total=False):
    """交易账单申请的 JSON 业务字段。"""

    bill_date: Required[ISODateString]
    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    bill_type: Literal["ALL", "SUCCESS", "REFUND"]
    tar_type: Literal["GZIP"]


class GetBillResponse(StatusResponse):
    """交易账单申请的返回字段。"""

    download_url: JSONValue = Field(
        None, description="供下一步请求账单文件的下载地址，该地址30s内有效"
    )
    hash_type: JSONValue = Field(None, description="枚举值：")
    hash_value: JSONValue = Field(
        None, description="原始账单（gzip需要解压缩）的摘要值，用于校验文件的完整性"
    )
    auth: JSONValue = Field(
        None, description="https请求校验头，用于作为https校验的Authorization"
    )


class GetOrderBody(TypedDict, total=False):
    """查询订单的 JSON 业务字段。"""

    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    out_trade_no: Required[str]


class GetOrderResponse(StatusResponse):
    """查询订单的返回字段。"""

    mch_id: JSONValue = Field(
        None, alias="mchid", description="二级商户号，由企业微信生成并下发"
    )
    out_trade_no: JSONValue = Field(
        None,
        description="商户系统内部订单号，只能是数字、大小 写字母_-*且在同一个商户号下唯一",
    )
    trade_state: JSONValue = Field(None, description="交易状态，枚举值：")
    trade_state_desc: JSONValue = Field(
        None, description="示例值：支付失败，请重新下单支付"
    )
    payer: JSONValue = Field(None, description="payer")
    transaction_id: JSONValue = Field(None, description="微信支付系统生成的订单号")


class GetRefundDetailBody(TypedDict, total=False):
    """查询退款的 JSON 业务字段。"""

    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    out_refund_no: Required[Annotated[str, Field(min_length=1, max_length=64)]]


class GetRefundDetailResponse(StatusResponse):
    """查询退款的返回字段。"""

    out_refund_no: JSONValue = Field(
        None,
        description="商户系统内部的退款单号，商户系统内部唯一，同一退款单号多次请求只退一笔",
    )
    out_trade_no: JSONValue = Field(None, description="返回的原交易订单号")
    channel: JSONValue = Field(None, description="ORIGINAL：原路退款")
    user_received_account: JSONValue = Field(
        None, description="取当前退款单的退款入账方"
    )
    success_time: JSONValue = Field(
        None,
        description="退款成功时间，退款状态status为SUCCESS（退款成功）时，返回该字段",
    )
    create_time: JSONValue = Field(None, description="create_time")
    status: JSONValue = Field(None, description="退款状态，枚举值：")
    amount: Optional[JSONObject] = Field(
        None, description="订单退款金额信息，详见Amount"
    )


class GetSignBody(TypedDict, total=False):
    """获取支付签名的 JSON 业务字段。"""

    app_id: Required[Annotated[str, Field(alias="appid")]]
    prepay_id: Required[Annotated[str, Field(min_length=1, max_length=128)]]
    sign_type: Literal["RSA"]
    nonce: Required[Annotated[str, Field(pattern="^[0-9A-Za-z]{1,32}$")]]
    timestamp: Required[int]


class GetSignResponse(StatusResponse):
    """获取支付签名的返回字段。"""

    pay_sign: JSONValue = Field(
        None,
        description="签名，使用字段appid、timestamp、nonce、prepay_id计算得出的签名值",
    )


class RefundBody(TypedDict, total=False):
    """申请退款的 JSON 业务字段。"""

    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    app_id: Required[Annotated[str, Field(alias="appid")]]
    out_trade_no: Required[str]
    out_refund_no: Required[Annotated[str, Field(min_length=1, max_length=64)]]
    reason: str
    funds_account: Literal["AVAILABLE"]
    amount: Required[RefundAmount]


class RefundResponse(StatusResponse):
    """申请退款的返回字段。"""

    out_refund_no: JSONValue = Field(
        None,
        description="商户系统内部的退款单号，商户系统内部唯一，同一退款单号多次请求只退一笔",
    )
    amount: Optional[JSONObject] = Field(None, description="订单金额信息，详见Amount")


class UploadImageResponse(StatusResponse):
    """提交图片的返回字段。"""

    open_wx_pay_media_id: JSONValue = Field(
        None, description="上传后得到的图片id，30天后过期"
    )
