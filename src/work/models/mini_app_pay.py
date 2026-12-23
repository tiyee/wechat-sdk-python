"""企业微信小程序支付的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import ISODateString, JSONObject, JSONValue, RequestFields
from ...core.models import StatusResponse as StatusResponse


class ApplyMchBody(TypedDict, total=False):
    """提交创建对外收款账户的申请单的 JSON 业务字段.

    Attributes:
        out_request_no: 商户请求单号。
        organization_type: 组织类型。
        business_license_info: 营业执照信息。
        finance_institution_info: 金融机构信息。
        merchant_short_name: 商户简称。
        id_card_info: 身份证信息。
        owner: 是否为实际控制人。
        ubo_info: 受益所有人信息。
        contact_info: 联系信息。
        account_info: 账号信息。
        sales_scene_info: 销售场景信息。
        business_id: 业务 ID。
        qualifications: 资质材料。
        business_addition_pics: 补充经营材料图片。
        user_id: 用户 ID。协议字段为 userid。
    """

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
    """提交创建对外收款账户的申请单的返回字段.

    Attributes:
        error_description: 返回的具体错误信息。
    """

    error_description: JSONValue = Field(None, description="返回的具体错误信息")


class CloseOrderBody(TypedDict, total=False):
    """关闭订单的 JSON 业务字段.

    Attributes:
        mch_id: 商户号。协议字段为 mchid。
        out_trade_no: 商户订单号。
    """

    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    out_trade_no: Required[str]


class OrderAmount(RequestFields):
    """支付订单的金额与币种.

    Attributes:
        total: 合计。
        currency: 币种。
    """

    total: int
    currency: Literal["CNY"]


class RefundAmount(OrderAmount):
    """退款金额明细.

    Attributes:
        refund: 退款信息。
    """

    refund: int


class OrderPayer(RequestFields):
    """下单用户的身份信息.

    Attributes:
        openid: 用户 OpenID，最小长度为 1，最大长度为 128。
    """

    openid: Annotated[str, Field(min_length=1, max_length=128)]


class StoreInfo(RequestFields, total=False):
    """门店信息.

    Attributes:
        id: 标识符，最小长度为 1，最大长度为 32。
        name: 名称。
        area_code: 区域编码。
        address: 地址。
    """

    id: Required[Annotated[str, Field(min_length=1, max_length=32)]]
    name: str
    area_code: str
    address: str


class SceneInfo(RequestFields, total=False):
    """交易场景信息.

    Attributes:
        payer_client_ip: 付款方客户端 IP 地址，最小长度为 1，最大长度为 45。
        device_id: 设备 ID。
        store_info: 门店信息。
    """

    payer_client_ip: Required[Annotated[str, Field(min_length=1, max_length=45)]]
    device_id: str
    store_info: StoreInfo


class GoodsDetail(RequestFields, total=False):
    """商品明细.

    Attributes:
        merchant_goods_id: 商户侧商品 ID。
        wechatpay_goods_id: 微信支付商品 ID。
        goods_name: 商品名称。
        quantity: 数量。
        unit_price: 单价。
    """

    merchant_goods_id: Required[str]
    wechatpay_goods_id: str
    goods_name: str
    quantity: Required[int]
    unit_price: Required[int]


class OrderDetail(RequestFields, total=False):
    """申请支付时提交的订单明细.

    Attributes:
        cost_price: 成本价。
        invoice_id: 发票 ID。
        goods_detail: 商品详情。
    """

    cost_price: int
    invoice_id: str
    goods_detail: list[GoodsDetail]


class CreateOrderBody(TypedDict, total=False):
    """小程序下单的 JSON 业务字段.

    Attributes:
        app_id: 应用 AppID。协议字段为 appid。
        mch_id: 商户号。协议字段为 mchid。
        out_trade_no: 商户订单号。
        description: 描述。
        scene_key: 场景键。协议字段为 scenekey。
        amount: 金额。
        payer: 付款方。
        time_expire: 过期时间。
        attach: 附加数据。
        goods_tag: 商品标记。
        scene_info: 场景信息。
        detail: 详情。
    """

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
    """小程序下单的返回字段.

    Attributes:
        prepay_id: 预支付交易会话标识。
    """

    prepay_id: JSONValue = Field(None, description="预支付交易会话标识")


class GetApplymentStatusBody(TypedDict, total=False):
    """查询申请单状态的 JSON 业务字段.

    Attributes:
        out_request_no: 商户请求单号。
    """

    out_request_no: Required[str]


class GetApplymentStatusResponse(StatusResponse):
    """查询申请单状态的返回字段.

    Attributes:
        status: 申请单的具体状态，参考申请单状态参数说明。
        apply_state: 申请单当前所处阶段，对应关系参考申请阶段对应关系。
        real_sign_state: 当前签约阶段，对应关系参考签约阶段对应关系。
        reject_reason: 驳回理由。
    """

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
    """交易账单申请的 JSON 业务字段.

    Attributes:
        bill_date: 账单日期。
        mch_id: 商户号。协议字段为 mchid。
        bill_type: 账单类型。
        tar_type: 目标类型。
    """

    bill_date: Required[ISODateString]
    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    bill_type: Literal["ALL", "SUCCESS", "REFUND"]
    tar_type: Literal["GZIP"]


class GetBillResponse(StatusResponse):
    """交易账单申请的返回字段.

    Attributes:
        download_url: 供下一步请求账单文件的下载地址，该地址30s内有效。
        hash_type: 枚举值。
        hash_value: 原始账单（gzip需要解压缩）的摘要值，用于校验文件的完整性。
        auth: https请求校验头，用于作为https校验的Authorization。
    """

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
    """查询订单的 JSON 业务字段.

    Attributes:
        mch_id: 商户号。协议字段为 mchid。
        out_trade_no: 商户订单号。
    """

    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    out_trade_no: Required[str]


class GetOrderResponse(StatusResponse):
    """查询订单的返回字段.

    Attributes:
        mch_id: 二级商户号，由企业微信生成并下发。协议字段为 mchid。
        out_trade_no: 商户系统内部订单号，只能是数字、大小 写字母_-*且在同一个商户号下唯一。
        trade_state: 交易状态，枚举值。
        trade_state_desc: 示例值：支付失败，请重新下单支付。
        payer: 付款方。
        transaction_id: 微信支付系统生成的订单号。
    """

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
    """查询退款的 JSON 业务字段.

    Attributes:
        mch_id: 商户号。协议字段为 mchid。
        out_refund_no: 商户退款单号，最小长度为 1，最大长度为 64。
    """

    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    out_refund_no: Required[Annotated[str, Field(min_length=1, max_length=64)]]


class GetRefundDetailResponse(StatusResponse):
    """查询退款的返回字段.

    Attributes:
        out_refund_no: 商户系统内部的退款单号，商户系统内部唯一，同一退款单号多次请求只退一笔。
        out_trade_no: 返回的原交易订单号。
        channel: ORIGINAL：原路退款。
        user_received_account: 取当前退款单的退款入账方。
        success_time: 退款成功时间，退款状态status为SUCCESS（退款成功）时，返回该字段。
        create_time: 创建时间。
        status: 退款状态，枚举值。
        amount: 订单退款金额信息，详见Amount。
    """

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
    """获取支付签名的 JSON 业务字段.

    Attributes:
        app_id: 应用 AppID。协议字段为 appid。
        prepay_id: 预支付会话标识，最小长度为 1，最大长度为 128。
        sign_type: 签名类型。
        nonce: 随机串。
        timestamp: 时间戳。
    """

    app_id: Required[Annotated[str, Field(alias="appid")]]
    prepay_id: Required[Annotated[str, Field(min_length=1, max_length=128)]]
    sign_type: Literal["RSA"]
    nonce: Required[Annotated[str, Field(pattern="^[0-9A-Za-z]{1,32}$")]]
    timestamp: Required[int]


class GetSignResponse(StatusResponse):
    """获取支付签名的返回字段.

    Attributes:
        pay_sign: 签名，使用字段appid、timestamp、nonce、prepay_id计算得出的签名值。
    """

    pay_sign: JSONValue = Field(
        None,
        description="签名，使用字段appid、timestamp、nonce、prepay_id计算得出的签名值",
    )


class RefundBody(TypedDict, total=False):
    """申请退款的 JSON 业务字段.

    Attributes:
        mch_id: 商户号。协议字段为 mchid。
        app_id: 应用 AppID。协议字段为 appid。
        out_trade_no: 商户订单号。
        out_refund_no: 商户退款单号，最小长度为 1，最大长度为 64。
        reason: 原因。
        funds_account: 资金账户。
        amount: 金额。
    """

    mch_id: Required[Annotated[str, Field(alias="mchid")]]
    app_id: Required[Annotated[str, Field(alias="appid")]]
    out_trade_no: Required[str]
    out_refund_no: Required[Annotated[str, Field(min_length=1, max_length=64)]]
    reason: str
    funds_account: Literal["AVAILABLE"]
    amount: Required[RefundAmount]


class RefundResponse(StatusResponse):
    """申请退款的返回字段.

    Attributes:
        out_refund_no: 商户系统内部的退款单号，商户系统内部唯一，同一退款单号多次请求只退一笔。
        amount: 订单金额信息，详见Amount。
    """

    out_refund_no: JSONValue = Field(
        None,
        description="商户系统内部的退款单号，商户系统内部唯一，同一退款单号多次请求只退一笔",
    )
    amount: Optional[JSONObject] = Field(None, description="订单金额信息，详见Amount")


class UploadImageResponse(StatusResponse):
    """提交图片的返回字段.

    Attributes:
        open_wx_pay_media_id: 上传后得到的图片id，30天后过期。
    """

    open_wx_pay_media_id: JSONValue = Field(
        None, description="上传后得到的图片id，30天后过期"
    )
