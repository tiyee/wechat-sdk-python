"""微信支付医保支付订单的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)


class PayerFields(RequestFields, total=False):
    """支付人身份信息.

    Attributes:
        name: 真实姓名。
        id_digest: 个人身份 ID 摘要。
        card_type: 证件类型。
    """

    name: Optional[str]
    id_digest: Optional[str]
    card_type: Optional[str]


class RelativeFields(RequestFields, total=False):
    """亲属身份信息.

    Attributes:
        name: 真实姓名。
        id_digest: 个人身份 ID 摘要。
        card_type: 证件类型。
    """

    name: Optional[str]
    id_digest: Optional[str]
    card_type: Optional[str]


class CashAddDetailFields(RequestFields, total=False):
    """现金补充条目.

    Attributes:
        cash_add_fee: 现金补充金额。
        cash_add_type: 现金补充类型。
    """

    cash_add_fee: Optional[int]
    cash_add_type: Optional[str]


class CashReduceDetailFields(RequestFields, total=False):
    """现金减免条目.

    Attributes:
        cash_reduce_fee: 现金减免金额。
        cash_reduce_type: 现金减免类型。
    """

    cash_reduce_fee: Optional[int]
    cash_reduce_type: Optional[str]


class CreateOrderCashAddDetail(BaseResponse):
    """现金补充条目.

    Attributes:
        cash_add_fee: 现金补充金额，单位为分。
        cash_add_type: 现金补充类型。
    """

    cash_add_fee: int = Field(description="现金补充金额，单位为分")
    cash_add_type: str = Field(description="现金补充类型")


class CreateOrderCashReduceDetail(BaseResponse):
    """现金减免条目.

    Attributes:
        cash_reduce_fee: 现金减免金额。
        cash_reduce_type: 现金减免类型。
    """

    cash_reduce_fee: int = Field(description="现金减免金额")
    cash_reduce_type: str = Field(description="现金减免类型")


class CreateOrderResponse(BaseResponse):
    """创建医保混合收款订单并取得混合订单号的响应数据.

    Attributes:
        mix_trade_no: 医保自费混合订单号。
        mix_pay_status: 医保自费混合订单支付状态。
        self_pay_status: 混合订单中自费部分的支付状态。
        med_ins_pay_status: 混合订单中医保部分的支付状态。
        paid_time: 订单支付时间。
        passthrough_response_content: 支付完成后医保局返回内容。
        mix_pay_type: 混合支付类型。
        order_type: 订单类型。
        app_id: 医疗机构的公众号ID。协议字段为 appid。
        open_id: 用户在appid下的唯一标识。协议字段为 openid。
        pay_for_relatives: 是否代亲属支付。
        out_trade_no: 商户订单号。
        serial_no: 医疗机构订单号。
        pay_order_id: 医保局返回的支付单ID。
        pay_auth_no: 医保局返回的支付授权码。
        geo_location: 用户定位信息。
        city_id: 城市ID。
        med_inst_name: 医疗机构名称。
        med_inst_no: 医疗机构编码。
        med_ins_order_create_time: 医保下单时间。
        total_fee: 使用该接口下单的总金额，单位为分。
        med_ins_gov_fee: 医保局结算后，医保统筹支付金额，单位为分。
        med_ins_self_fee: 医保局结算后，医保个账支付金额，单位为分。
        med_ins_other_fee: 医保局结算后，医保其他支付金额，单位为分。
        med_ins_cash_fee: 医保局结算后，需要自费的金额，单位为分。
        wechat_pay_cash_fee: 实际需要用户微信支付的金额，单位为分。
        cash_add_detail: 现金补充列表。
        cash_reduce_detail: 现金减免列表。
        callback_url: 回调通知URL。
        prepay_id: 自费预下单ID。
        passthrough_request_content: 医疗机构透传给医保的数据。
        extends: 扩展字段。
        attach: 附加数据。
        channel_no: 渠道号。
        med_ins_test_env: 是否到医保局测试环境下单。
        med_ins_fail_reason: 医保支付失败原因。
    """

    mix_trade_no: str = Field(max_length=32, description="医保自费混合订单号")
    mix_pay_status: str = Field(description="医保自费混合订单支付状态")
    self_pay_status: str = Field(description="混合订单中自费部分的支付状态")
    med_ins_pay_status: str = Field(description="混合订单中医保部分的支付状态")
    paid_time: Optional[str] = Field(None, max_length=64, description="订单支付时间")
    passthrough_response_content: Optional[str] = Field(
        None, max_length=2048, description="支付完成后医保局返回内容"
    )
    mix_pay_type: str = Field(description="混合支付类型")
    order_type: str = Field(description="订单类型")
    app_id: str = Field(alias="appid", max_length=32, description="医疗机构的公众号ID")
    open_id: str = Field(
        alias="openid", max_length=128, description="用户在appid下的唯一标识"
    )
    pay_for_relatives: Optional[bool] = Field(None, description="是否代亲属支付")
    out_trade_no: str = Field(max_length=64, description="商户订单号")
    serial_no: str = Field(max_length=40, description="医疗机构订单号")
    pay_order_id: Optional[str] = Field(
        None, max_length=64, description="医保局返回的支付单ID"
    )
    pay_auth_no: Optional[str] = Field(
        None, max_length=40, description="医保局返回的支付授权码"
    )
    geo_location: Optional[str] = Field(None, max_length=40, description="用户定位信息")
    city_id: str = Field(max_length=8, description="城市ID")
    med_inst_name: str = Field(max_length=128, description="医疗机构名称")
    med_inst_no: str = Field(max_length=32, description="医疗机构编码")
    med_ins_order_create_time: Optional[str] = Field(
        None, max_length=64, description="医保下单时间"
    )
    total_fee: int = Field(description="使用该接口下单的总金额，单位为分")
    med_ins_gov_fee: Optional[int] = Field(
        None, description="医保局结算后，医保统筹支付金额，单位为分"
    )
    med_ins_self_fee: Optional[int] = Field(
        None, description="医保局结算后，医保个账支付金额，单位为分"
    )
    med_ins_other_fee: Optional[int] = Field(
        None, description="医保局结算后，医保其他支付金额，单位为分"
    )
    med_ins_cash_fee: Optional[int] = Field(
        None, description="医保局结算后，需要自费的金额，单位为分"
    )
    wechat_pay_cash_fee: Optional[int] = Field(
        None, description="实际需要用户微信支付的金额，单位为分"
    )
    cash_add_detail: Optional[list[CreateOrderCashAddDetail]] = Field(
        None, description="现金补充列表"
    )
    cash_reduce_detail: Optional[list[CreateOrderCashReduceDetail]] = Field(
        None, description="现金减免列表"
    )
    callback_url: str = Field(max_length=256, description="回调通知URL")
    prepay_id: Optional[str] = Field(None, max_length=64, description="自费预下单ID")
    passthrough_request_content: Optional[str] = Field(
        None, max_length=2048, description="医疗机构透传给医保的数据"
    )
    extends: Optional[str] = Field(None, max_length=512, description="扩展字段")
    attach: Optional[str] = Field(None, max_length=128, description="附加数据")
    channel_no: Optional[str] = Field(None, max_length=32, description="渠道号")
    med_ins_test_env: Optional[bool] = Field(
        None, description="是否到医保局测试环境下单"
    )
    med_ins_fail_reason: Optional[str] = Field(
        None, max_length=2048, description="医保支付失败原因"
    )


class GetOrderResponse(BaseResponse):
    """按商户订单号或医保混合订单号查询医保混合收款结果的响应数据.

    Attributes:
        mix_trade_no: 医保自费混合订单号。
        mix_pay_status: 医保自费混合订单支付状态。
        self_pay_status: 混合订单中自费部分的支付状态。
        med_ins_pay_status: 混合订单中医保部分的支付状态。
        paid_time: 订单支付时间。
        passthrough_response_content: 支付完成后医保局返回内容。
        mix_pay_type: 混合支付类型。
        order_type: 订单类型。
        app_id: 医疗机构的公众号ID。协议字段为 appid。
        open_id: 用户在appid下的唯一标识。协议字段为 openid。
        pay_for_relatives: 是否代亲属支付。
        out_trade_no: 商户订单号。
        serial_no: 医疗机构订单号。
        pay_order_id: 医保局返回的支付单ID。
        pay_auth_no: 医保局返回的支付授权码。
        geo_location: 用户定位信息。
        city_id: 城市ID。
        med_inst_name: 医疗机构名称。
        med_inst_no: 医疗机构编码。
        med_ins_order_create_time: 医保下单时间。
        total_fee: 使用该接口下单的总金额，单位为分。
        med_ins_gov_fee: 医保局结算后，医保统筹支付金额，单位为分。
        med_ins_self_fee: 医保局结算后，医保个账支付金额，单位为分。
        med_ins_other_fee: 医保局结算后，医保其他支付金额，单位为分。
        med_ins_cash_fee: 医保局结算后，需要自费的金额，单位为分。
        wechat_pay_cash_fee: 实际需要用户微信支付的金额，单位为分。
        cash_add_detail: 现金补充列表。
        cash_reduce_detail: 现金减免列表。
        callback_url: 回调通知URL。
        prepay_id: 自费预下单ID。
        passthrough_request_content: 医疗机构透传给医保的数据。
        extends: 扩展字段。
        attach: 附加数据。
        channel_no: 渠道号。
        med_ins_test_env: 是否到医保局测试环境下单。
        med_ins_fail_reason: 医保支付失败原因。
    """

    mix_trade_no: str = Field(max_length=32, description="医保自费混合订单号")
    mix_pay_status: str = Field(description="医保自费混合订单支付状态")
    self_pay_status: str = Field(description="混合订单中自费部分的支付状态")
    med_ins_pay_status: str = Field(description="混合订单中医保部分的支付状态")
    paid_time: Optional[str] = Field(None, max_length=64, description="订单支付时间")
    passthrough_response_content: Optional[str] = Field(
        None, max_length=2048, description="支付完成后医保局返回内容"
    )
    mix_pay_type: str = Field(description="混合支付类型")
    order_type: str = Field(description="订单类型")
    app_id: str = Field(alias="appid", max_length=32, description="医疗机构的公众号ID")
    open_id: str = Field(
        alias="openid", max_length=128, description="用户在appid下的唯一标识"
    )
    pay_for_relatives: Optional[bool] = Field(None, description="是否代亲属支付")
    out_trade_no: str = Field(max_length=64, description="商户订单号")
    serial_no: str = Field(max_length=40, description="医疗机构订单号")
    pay_order_id: Optional[str] = Field(
        None, max_length=64, description="医保局返回的支付单ID"
    )
    pay_auth_no: Optional[str] = Field(
        None, max_length=40, description="医保局返回的支付授权码"
    )
    geo_location: Optional[str] = Field(None, max_length=40, description="用户定位信息")
    city_id: str = Field(max_length=8, description="城市ID")
    med_inst_name: str = Field(max_length=128, description="医疗机构名称")
    med_inst_no: str = Field(max_length=32, description="医疗机构编码")
    med_ins_order_create_time: Optional[str] = Field(
        None, max_length=64, description="医保下单时间"
    )
    total_fee: int = Field(description="使用该接口下单的总金额，单位为分")
    med_ins_gov_fee: Optional[int] = Field(
        None, description="医保局结算后，医保统筹支付金额，单位为分"
    )
    med_ins_self_fee: Optional[int] = Field(
        None, description="医保局结算后，医保个账支付金额，单位为分"
    )
    med_ins_other_fee: Optional[int] = Field(
        None, description="医保局结算后，医保其他支付金额，单位为分"
    )
    med_ins_cash_fee: Optional[int] = Field(
        None, description="医保局结算后，需要自费的金额，单位为分"
    )
    wechat_pay_cash_fee: Optional[int] = Field(
        None, description="实际需要用户微信支付的金额，单位为分"
    )
    cash_add_detail: Optional[list[CreateOrderCashAddDetail]] = Field(
        None, description="现金补充列表"
    )
    cash_reduce_detail: Optional[list[CreateOrderCashReduceDetail]] = Field(
        None, description="现金减免列表"
    )
    callback_url: str = Field(max_length=256, description="回调通知URL")
    prepay_id: Optional[str] = Field(None, max_length=64, description="自费预下单ID")
    passthrough_request_content: Optional[str] = Field(
        None, max_length=2048, description="医疗机构透传给医保的数据"
    )
    extends: Optional[str] = Field(None, max_length=512, description="扩展字段")
    attach: Optional[str] = Field(None, max_length=128, description="附加数据")
    channel_no: Optional[str] = Field(None, max_length=32, description="渠道号")
    med_ins_test_env: Optional[bool] = Field(
        None, description="是否到医保局测试环境下单"
    )
    med_ins_fail_reason: Optional[str] = Field(
        None, max_length=2048, description="医保支付失败原因"
    )


class CreateOrderRequest(BaseRequest):
    """创建医保混合收款订单并取得混合订单号的请求参数.

    Attributes:
        mix_pay_type: 混合支付类型。
        order_type: 订单类型。
        app_id: 调用账号的 AppID。协议字段为 appid。
        open_id: 用户在appid下的唯一标识。协议字段为 openid。
        payer: 支付人身份信息。
        pay_for_relatives: 是否代亲属支付。
        relative: 亲属身份信息。
        out_trade_no: 商户订单号。
        serial_no: 医疗机构订单号。
        pay_order_id: 医保局返回的支付单ID。
        pay_auth_no: 医保局返回的支付授权码。
        geo_location: 用户定位信息。
        city_id: 城市ID。
        med_inst_name: 医疗机构名称。
        med_inst_no: 医疗机构编码。
        med_ins_order_create_time: 医保下单时间。
        total_fee: 使用该接口下单的总金额，单位为分。
        med_ins_gov_fee: 医保局结算后，医保统筹支付金额，单位为分。
        med_ins_self_fee: 医保局结算后，医保个账支付金额，单位为分。
        med_ins_other_fee: 医保局结算后，医保其他支付金额，单位为分。
        med_ins_cash_fee: 医保局结算后，需要自费的金额，单位为分。
        wechat_pay_cash_fee: 实际需要用户微信支付的金额，单位为分。
        cash_add_detail: 现金补充列表。
        cash_reduce_detail: 现金减免列表。
        callback_url: 回调通知URL。
        prepay_id: 自费预下单ID。
        passthrough_request_content: 医疗机构透传给医保的数据。
        extends: 扩展字段。
        attach: 附加数据。
        channel_no: 渠道号。
        med_ins_test_env: 是否到医保局测试环境下单。
    """

    mix_pay_type: str = Field(description="混合支付类型。")
    order_type: str = Field(description="订单类型。")
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    open_id: str = Field(alias="openid", description="用户在appid下的唯一标识。")
    payer: RequestObject[PayerFields] = Field(description="支付人身份信息。")
    pay_for_relatives: Optional[bool] = Field(None, description="是否代亲属支付。")
    relative: Optional[RequestObject[RelativeFields]] = Field(
        None, description="亲属身份信息。"
    )
    out_trade_no: str = Field(description="商户订单号。")
    serial_no: str = Field(description="医疗机构订单号。")
    pay_order_id: Optional[str] = Field(None, description="医保局返回的支付单ID。")
    pay_auth_no: Optional[str] = Field(None, description="医保局返回的支付授权码。")
    geo_location: Optional[str] = Field(None, description="用户定位信息。")
    city_id: str = Field(description="城市ID。")
    med_inst_name: str = Field(description="医疗机构名称。")
    med_inst_no: str = Field(description="医疗机构编码。")
    med_ins_order_create_time: Optional[str] = Field(None, description="医保下单时间。")
    total_fee: int = Field(description="使用该接口下单的总金额，单位为分。")
    med_ins_gov_fee: Optional[int] = Field(
        None, description="医保局结算后，医保统筹支付金额，单位为分。"
    )
    med_ins_self_fee: Optional[int] = Field(
        None, description="医保局结算后，医保个账支付金额，单位为分。"
    )
    med_ins_other_fee: Optional[int] = Field(
        None, description="医保局结算后，医保其他支付金额，单位为分。"
    )
    med_ins_cash_fee: Optional[int] = Field(
        None, description="医保局结算后，需要自费的金额，单位为分。"
    )
    wechat_pay_cash_fee: Optional[int] = Field(
        None, description="实际需要用户微信支付的金额，单位为分。"
    )
    cash_add_detail: Optional[list[RequestObject[CashAddDetailFields]]] = Field(
        None, description="现金补充列表。"
    )
    cash_reduce_detail: Optional[list[RequestObject[CashReduceDetailFields]]] = Field(
        None, description="现金减免列表。"
    )
    callback_url: str = Field(description="回调通知URL。")
    prepay_id: Optional[str] = Field(None, description="自费预下单ID。")
    passthrough_request_content: Optional[str] = Field(
        None, description="医疗机构透传给医保的数据。"
    )
    extends: Optional[str] = Field(None, description="扩展字段。")
    attach: Optional[str] = Field(None, description="附加数据。")
    channel_no: Optional[str] = Field(None, description="渠道号。")
    med_ins_test_env: Optional[bool] = Field(
        None, description="是否到医保局测试环境下单。"
    )
