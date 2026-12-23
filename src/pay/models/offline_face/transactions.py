"""微信支付线下刷脸支付交易的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONObject,
    JSONValue,
)


class GetOrderParams(BaseRequest):
    """查询校园刷脸交易的查询参数.

    Attributes:
        sp_mch_id: 服务商商户号。协议字段为 sp_mchid。
        sub_mch_id: 子商户商户号。协议字段为 sub_mchid。
        business_product_id: 平台产品ID。
    """

    sp_mch_id: str = Field(alias="sp_mchid", min_length=1, description="服务商商户号")
    sub_mch_id: str = Field(alias="sub_mchid", min_length=1, description="子商户商户号")
    business_product_id: int = Field(description="平台产品ID")


class PayPayer(BaseResponse):
    """支付用户信息.

    Attributes:
        sp_open_id: 公众下的openid。协议字段为 sp_openid。
        sub_open_id: 子公众下的openid。协议字段为 sub_openid。
    """

    sp_open_id: Optional[str] = Field(
        None, alias="sp_openid", description="公众下的openid"
    )
    sub_open_id: Optional[str] = Field(
        None, alias="sub_openid", description="子公众下的openid"
    )


class PayAmount(BaseResponse):
    """金额信息.

    Attributes:
        total: 订单金额。
        pay_total: 用户支付金额。
        currency: 货币类型。
        pay_currency: 用户支付货币类型。
    """

    total: int = Field(ge=0, description="订单金额")
    pay_total: int = Field(description="用户支付金额")
    currency: str = Field(description="货币类型")
    pay_currency: str = Field(description="用户支付货币类型")


class PayResponse(BaseResponse):
    """按校园刷脸凭据扣款的响应数据.

    Attributes:
        sp_app_id: 服务商公众号appid。协议字段为 sp_appid。
        sp_mch_id: 服务商商户号。协议字段为 sp_mchid。
        sub_app_id: 子商户公众号appid。协议字段为 sub_appid。
        sub_mch_id: 子商户商户号。协议字段为 sub_mchid。
        payer: 支付用户信息。
        amount: 金额信息。
        promotion_detail: 优惠信息。
        scene_info: 支付场景信息。
        bank_type: 付款银行。
        trade_type: 交易类型。
        trade_state: 交易状态。
        trade_state_description: 交易描述。
        debt_state: 欠款状态。
        description: 商品信息。
        attach: 商户附加信息。
        success_time: 支付成功时间。
        transaction_id: 微信订单号。
        repayment_transaction_id: 还款微信订单号。
        out_trade_no: 商户订单号。
        error_type: 错误分类。
    """

    sp_app_id: str = Field(alias="sp_appid", description="服务商公众号appid")
    sp_mch_id: str = Field(alias="sp_mchid", description="服务商商户号")
    sub_app_id: Optional[str] = Field(
        None, alias="sub_appid", description="子商户公众号appid"
    )
    sub_mch_id: str = Field(alias="sub_mchid", description="子商户商户号")
    payer: Optional[PayPayer] = Field(None, description="支付用户信息")
    amount: Optional[PayAmount] = Field(None, description="金额信息")
    promotion_detail: Optional[list[JSONValue]] = Field(None, description="优惠信息")
    scene_info: Optional[dict[str, JSONValue]] = Field(None, description="支付场景信息")
    bank_type: Optional[str] = Field(None, description="付款银行")
    trade_type: Optional[str] = Field(None, description="交易类型")
    trade_state: str = Field(description="交易状态")
    trade_state_description: str = Field(description="交易描述")
    debt_state: str = Field(description="欠款状态")
    description: Optional[str] = Field(None, description="商品信息")
    attach: Optional[str] = Field(None, description="商户附加信息")
    success_time: Optional[str] = Field(None, description="支付成功时间")
    transaction_id: Optional[str] = Field(None, description="微信订单号")
    repayment_transaction_id: Optional[str] = Field(None, description="还款微信订单号")
    out_trade_no: str = Field(description="商户订单号")
    error_type: Optional[str] = Field(None, description="错误分类")


class GetOrderResponse(BaseResponse):
    """查询校园刷脸交易的响应数据.

    Attributes:
        sp_app_id: 服务商公众号appid。协议字段为 sp_appid。
        sp_mch_id: 服务商商户号。协议字段为 sp_mchid。
        sub_app_id: 子商户公众号appid。协议字段为 sub_appid。
        sub_mch_id: 子商户商户号。协议字段为 sub_mchid。
        payer: 支付用户信息。
        amount: 金额信息。
        promotion_detail: 优惠信息。
        scene_info: 支付场景信息。
        bank_type: 付款银行。
        trade_type: 交易类型。
        trade_state: 交易状态。
        trade_state_description: 交易描述。
        debt_state: 欠款状态。
        description: 商品信息。
        attach: 商户附加信息。
        success_time: 支付成功时间。
        transaction_id: 微信订单号。
        repayment_transaction_id: 还款微信订单号。
        out_trade_no: 商户订单号。
        error_type: 错误分类。
    """

    sp_app_id: str = Field(alias="sp_appid", description="服务商公众号appid")
    sp_mch_id: str = Field(alias="sp_mchid", description="服务商商户号")
    sub_app_id: Optional[str] = Field(
        None, alias="sub_appid", description="子商户公众号appid"
    )
    sub_mch_id: str = Field(alias="sub_mchid", description="子商户商户号")
    payer: Optional[PayPayer] = Field(None, description="支付用户信息")
    amount: Optional[PayAmount] = Field(None, description="金额信息")
    promotion_detail: Optional[list[JSONValue]] = Field(None, description="优惠信息")
    scene_info: Optional[dict[str, JSONValue]] = Field(None, description="支付场景信息")
    bank_type: Optional[str] = Field(None, description="付款银行")
    trade_type: Optional[str] = Field(None, description="交易类型")
    trade_state: str = Field(description="交易状态")
    trade_state_description: str = Field(description="交易描述")
    debt_state: str = Field(description="欠款状态")
    description: Optional[str] = Field(None, description="商品信息")
    attach: Optional[str] = Field(None, description="商户附加信息")
    success_time: Optional[str] = Field(None, description="支付成功时间")
    transaction_id: Optional[str] = Field(None, description="微信订单号")
    repayment_transaction_id: Optional[str] = Field(None, description="还款微信订单号")
    out_trade_no: str = Field(description="商户订单号")
    error_type: Optional[str] = Field(None, description="错误分类")


class PayRequest(BaseRequest):
    """按校园刷脸凭据扣款的请求参数.

    Attributes:
        auth_code: 微信刷脸 SDK 返回的扣款凭证。
        sp_app_id: 服务商应用标识。协议字段为 sp_appid。
        sp_mch_id: 服务商商户标识。协议字段为 sp_mchid。
        sub_mch_id: 子商户商户号。协议字段为 sub_mchid。
        amount: 订单金额对象，total（int）为总金额，单位分；currency（str）填写 "CNY"。
        scene_info: 终端场景对象，device_ip（str）为发起交易的设备 IP。
        description: 商品信息。
        attach: 商品附加信息。
        out_trade_no: 商户订单号。
        business: business_product_id（int）为项目类型，2 表示 K12，11 表示企业团餐。
        sub_app_id: 子商户公众号appid。协议字段为 sub_appid。
        goods_tag: 优惠标记。
        settle_info: 结算配置对象，可用 profit_sharing（bool）指定是否分账。
    """

    auth_code: str = Field(description="微信刷脸 SDK 返回的扣款凭证。")
    sp_app_id: str = Field(alias="sp_appid", description="sp_appid")
    sp_mch_id: str = Field(alias="sp_mchid", description="sp_mchid")
    sub_mch_id: str = Field(alias="sub_mchid", description="子商户商户号。")
    amount: JSONObject = Field(
        description='订单金额对象，total（int）为总金额，单位分；currency（str）填写 "CNY"。'
    )
    scene_info: JSONObject = Field(
        description="终端场景对象，device_ip（str）为发起交易的设备 IP。"
    )
    description: str = Field(description="商品信息。")
    attach: str = Field(description="商品附加信息。")
    out_trade_no: str = Field(description="商户订单号。")
    business: JSONObject = Field(
        description="business_product_id（int）为项目类型，2 表示 K12，11 表示企业团餐。"
    )
    sub_app_id: Optional[str] = Field(
        None, alias="sub_appid", description="子商户公众号appid。"
    )
    goods_tag: Optional[str] = Field(None, description="优惠标记。")
    settle_info: Optional[JSONObject] = Field(
        None, description="结算配置对象，可用 profit_sharing（bool）指定是否分账。"
    )
