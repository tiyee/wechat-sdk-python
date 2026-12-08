# Generated from src/pay/api/med_ins/orders.py by tools/generate_aio_api.py.
from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ..._resource import JSON, PayResource, one_id, segment
from ...models.med_ins.orders import (
    CreateOrderRequest,
    CreateOrderResponse,
    GetOrderResponse,
)


class OrdersAPI(PayResource):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def create_order(
        self,
        *,
        mix_pay_type: str,
        order_type: str,
        open_id: str,
        payer: JSON,
        pay_for_relatives: Optional[bool] = None,
        relative: Optional[JSON] = None,
        out_trade_no: str,
        serial_no: str,
        pay_order_id: Optional[str] = None,
        pay_auth_no: Optional[str] = None,
        geo_location: Optional[str] = None,
        city_id: str,
        med_inst_name: str,
        med_inst_no: str,
        med_ins_order_create_time: Optional[str] = None,
        total_fee: int,
        med_ins_gov_fee: Optional[int] = None,
        med_ins_self_fee: Optional[int] = None,
        med_ins_other_fee: Optional[int] = None,
        med_ins_cash_fee: Optional[int] = None,
        wechat_pay_cash_fee: Optional[int] = None,
        cash_add_detail: Optional[list] = None,
        cash_reduce_detail: Optional[list] = None,
        callback_url: str,
        prepay_id: Optional[str] = None,
        passthrough_request_content: Optional[str] = None,
        extends: Optional[str] = None,
        attach: Optional[str] = None,
        channel_no: Optional[str] = None,
        med_ins_test_env: Optional[bool] = None,
    ) -> CreateOrderResponse:
        """接口英文名：POST /v3/med-ins/orders

        该接口用于创建医保混合收款订单并取得混合订单号。

        :param mix_pay_type: 混合支付类型。
        :type mix_pay_type: str
        :param order_type: 订单类型。
        :type order_type: str
        :param open_id: 用户在appid下的唯一标识。
        :type open_id: str
        :param payer: 支付人身份信息。其中 name、id_digest 填加密前的值，由 Client 加密后发送。

            - name（str，真实姓名）
            - id_digest（str，个人身份ID摘要）
            - card_type（str，证件类型）

        :type payer: JSON
        :param pay_for_relatives: 是否代亲属支付。
        :type pay_for_relatives: Optional[bool]
        :param relative: 亲属身份信息。其中 name、id_digest 填加密前的值，由 Client 加密后发送。

            - name（str，真实姓名）
            - id_digest（str，个人身份ID摘要）
            - card_type（str，证件类型）

        :type relative: Optional[JSON]
        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :param serial_no: 医疗机构订单号。
        :type serial_no: str
        :param pay_order_id: 医保局返回的支付单ID。
        :type pay_order_id: Optional[str]
        :param pay_auth_no: 医保局返回的支付授权码。
        :type pay_auth_no: Optional[str]
        :param geo_location: 用户定位信息。
        :type geo_location: Optional[str]
        :param city_id: 城市ID。
        :type city_id: str
        :param med_inst_name: 医疗机构名称。
        :type med_inst_name: str
        :param med_inst_no: 医疗机构编码。
        :type med_inst_no: str
        :param med_ins_order_create_time: 医保下单时间。
        :type med_ins_order_create_time: Optional[str]
        :param total_fee: 使用该接口下单的总金额，单位为分。
        :type total_fee: int
        :param med_ins_gov_fee: 医保局结算后，医保统筹支付金额，单位为分。
        :type med_ins_gov_fee: Optional[int]
        :param med_ins_self_fee: 医保局结算后，医保个账支付金额，单位为分。
        :type med_ins_self_fee: Optional[int]
        :param med_ins_other_fee: 医保局结算后，医保其他支付金额，单位为分。
        :type med_ins_other_fee: Optional[int]
        :param med_ins_cash_fee: 医保局结算后，需要自费的金额，单位为分。
        :type med_ins_cash_fee: Optional[int]
        :param wechat_pay_cash_fee: 实际需要用户微信支付的金额，单位为分。
        :type wechat_pay_cash_fee: Optional[int]
        :param cash_add_detail: 现金补充列表。
            每个元素使用以下字段。

            - cash_add_fee（int，现金补充金额）
            - cash_add_type（str，现金补充类型）

        :type cash_add_detail: Optional[list]
        :param cash_reduce_detail: 现金减免列表。
            每个元素使用以下字段。

            - cash_reduce_fee（int，现金减免金额）
            - cash_reduce_type（str，现金减免类型）

        :type cash_reduce_detail: Optional[list]
        :param callback_url: 回调通知URL。
        :type callback_url: str
        :param prepay_id: 自费预下单ID。
        :type prepay_id: Optional[str]
        :param passthrough_request_content: 医疗机构透传给医保的数据。
        :type passthrough_request_content: Optional[str]
        :param extends: 扩展字段。
        :type extends: Optional[str]
        :param attach: 附加数据。
        :type attach: Optional[str]
        :param channel_no: 渠道号。
        :type channel_no: Optional[str]
        :param med_ins_test_env: 是否到医保局测试环境下单。
        :type med_ins_test_env: Optional[bool]
        :returns: CreateOrderResponse 对象，包含 mix_trade_no、mix_pay_status、self_pay_status、med_ins_pay_status 等字段。
        :rtype: CreateOrderResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4016781466.md
        """
        if mix_pay_type == "INSURANCE_ONLY" and prepay_id is not None:
            raise ValueError("Omit prepay_id for an insurance-only order")
        if mix_pay_type in {"CASH_ONLY", "CASH_AND_INSURANCE"} and not prepay_id:
            raise ValueError("A cash payment requires prepay_id")
        return await self.client._sensitive_request(
            "POST",
            self._url("/v3/med-ins/orders"),
            CreateOrderRequest(
                mix_pay_type=mix_pay_type,
                order_type=order_type,
                appid=self.client._require_credential("app_id"),
                openid=open_id,
                payer=payer,
                pay_for_relatives=pay_for_relatives,
                relative=relative,
                out_trade_no=out_trade_no,
                serial_no=serial_no,
                pay_order_id=pay_order_id,
                pay_auth_no=pay_auth_no,
                geo_location=geo_location,
                city_id=city_id,
                med_inst_name=med_inst_name,
                med_inst_no=med_inst_no,
                med_ins_order_create_time=med_ins_order_create_time,
                total_fee=total_fee,
                med_ins_gov_fee=med_ins_gov_fee,
                med_ins_self_fee=med_ins_self_fee,
                med_ins_other_fee=med_ins_other_fee,
                med_ins_cash_fee=med_ins_cash_fee,
                wechat_pay_cash_fee=wechat_pay_cash_fee,
                cash_add_detail=cash_add_detail,
                cash_reduce_detail=cash_reduce_detail,
                callback_url=callback_url,
                prepay_id=prepay_id,
                passthrough_request_content=passthrough_request_content,
                extends=extends,
                attach=attach,
                channel_no=channel_no,
                med_ins_test_env=med_ins_test_env,
            ).to_payload(),
            (
                "payer.name",
                "payer.id_digest",
                "relative.name",
                "relative.id_digest",
            ),
            asynchronous=True,
            result_processor=response_parser(CreateOrderResponse),
        )

    @validate_request
    async def get_order(
        self, *, out_trade_no: Optional[str] = None, mix_trade_no: Optional[str] = None
    ) -> GetOrderResponse:
        """接口英文名：GET /v3/med-ins/orders/out-trade-no/{out_trade_no}

        该接口用于按商户订单号或医保混合订单号查询医保混合收款结果。

        :param out_trade_no: 从业机构订单号。
        :type out_trade_no: Optional[str]
        :param mix_trade_no: 医保自费混合订单号。
        :type mix_trade_no: Optional[str]
        :returns: GetOrderResponse 对象，包含 mix_trade_no、mix_pay_status、self_pay_status、med_ins_pay_status 等字段。
        :rtype: GetOrderResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4016781490.md
        传入 mix_trade_no 时使用 GET /v3/med-ins/orders/mix-trade-no/{mix_trade_no}。
        https://pay.weixin.qq.com/doc/v3/merchant/4016781479.md
        """
        selected = one_id(out_trade_no=out_trade_no, mix_trade_no=mix_trade_no)
        if "out_trade_no" in selected:
            path = f"/v3/med-ins/orders/out-trade-no/{segment(out_trade_no)}"
        else:
            path = f"/v3/med-ins/orders/mix-trade-no/{segment(mix_trade_no)}"
        return await self._arequest(
            "GET", path, result_processor=response_parser(GetOrderResponse)
        )
