# Generated from src/miniapp/api/express/express_by_provider.py by tools/generate_aio_api.py.
from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.express.express_by_provider import (
    GetContactRequest,
    GetContactResponse,
    PreviewTemplateRequest,
    PreviewTemplateResponse,
    ScatterDeliveryCancelRequest,
    ScatterDeliveryRefundRequest,
    ScatterGetBillRequest,
    ScatterUpdateComplainResultRequest,
    ScatterUpdateOrderFeeRequest,
    ScatterUpdateOrderStatusRequest,
    StatusResponse,
    UpdateBusinessRequest,
    UpdatePathRequest,
)
from .._base import MiniAppAPI


class ExpressByProviderAPI(MiniAppAPI):
    @validate_request
    async def get_contact(self, token: str, waybill_id: str) -> GetContactResponse:
        """接口英文名：getContact

        该接口用于获取面单联系人信息。

        :param token: 商户侧下单事件中推送的 Token 字段。
        :type token: str
        :param waybill_id: 运单 ID。
        :type waybill_id: str
        :returns: GetContactResponse 对象，包含 waybill_id、sender、receiver。
        :rtype: GetContactResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_getcontact.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_getcontact.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/contact/get",
            json=GetContactRequest(token=token, waybill_id=waybill_id).to_payload(),
            result_processor=response_parser(GetContactResponse),
        )

    @validate_request
    async def preview_template(
        self, waybill_id: str, waybill_template: str, waybill_data: str, custom: JSON
    ) -> PreviewTemplateResponse:
        """接口英文名：previewTemplate

        该接口用于预览面单模板。

        :param waybill_id: 运单 ID。
        :type waybill_id: str
        :param waybill_template: 面单 HTML 模板内容（需经 Base64 编码）。
        :type waybill_template: str
        :param waybill_data: 面单数据。
        :type waybill_data: str
        :param custom: 商户下单数据，格式是商户侧下单addOrder 接口中的请求体。

            - order_id（str，订单ID，须保证全局唯一，不超过512字节）
            - openid（str，用户openid，当add_source=2时无需填写（不发送物流服务通知））
            - delivery_id（str）
            - biz_id（str，快递客户编码或者现付编码）
            - custom_remark（str，快递备注信息，比如"易碎物品"，不超过1024字节）
            - tagid（数值）
            - add_source（数值，订单来源，0为小程序订单，2为App或H5订单，填2则不发送物流服务通知）
            - wx_appid（str）
            - sender（对象，发件人信息）
            - receiver（对象，收件人信息）
            - cargo（对象，包裹信息，将传递给快递公司）
            - shop（对象，商品信息，会展示到物流服务通知和电子面单中）
            - insured（对象，保价信息）
            - service（对象，服务类型）
            - expect_time（数值，Unix 时间戳, 单位秒，顺丰必须传）
            - take_mode（数值）

        :type custom: JSON
        :returns: PreviewTemplateResponse 对象，包含 waybill_id、rendered_waybill_template。
        :rtype: PreviewTemplateResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_previewtemplate.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_previewtemplate.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/template/preview",
            json=PreviewTemplateRequest(
                waybill_id=waybill_id,
                waybill_template=waybill_template,
                waybill_data=waybill_data,
                custom=custom,
            ).to_payload(),
            result_processor=response_parser(PreviewTemplateResponse),
        )

    @renamed_keywords(type="bill_type")
    @validate_request
    async def scatter_get_bill(self, date: str, bill_type: str) -> StatusResponse:
        """接口英文名：scatter_get_bill

        该接口用于对账单下载。

        :param date: 下载对账单的时间，格式为YYYYMMDD。
        :type date: str
        :param bill_type: 下载对账单的类型 ALL-所以账单 SUCCESS-成功支付账单 REFUND-退款账单。
        :type bill_type: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatter_get_bill.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatter_get_bill.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/single_waybill/get_bill",
            json=ScatterGetBillRequest(date=date, type=bill_type).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def scatter_delivery_cancel(self, token: str, reason: str) -> StatusResponse:
        """接口英文名：scatterdeliverycancel

        该接口用于运力取消订单。

        :param token: 商户侧下单事件中推送的 Token 字段。
        :type token: str
        :param reason: 取消的原因。
        :type reason: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatterdeliverycancel.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatterdeliverycancel.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/single_waybill/cancel_order",
            json=ScatterDeliveryCancelRequest(token=token, reason=reason).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def scatter_delivery_refund(self, token: str, fee: int) -> StatusResponse:
        """接口英文名：scatterdeliveryrefund

        该接口用于运力公司退款。

        :param token: 下单时的Token字段。
        :type token: str
        :param fee: 退款金额，单位分。
        :type fee: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatterdeliveryrefund.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatterdeliveryrefund.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/single_waybill/refund_order",
            json=ScatterDeliveryRefundRequest(token=token, fee=fee).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def scatter_update_complain_result(
        self, token: str, waybill_id: str, result: str, desc: str
    ) -> StatusResponse:
        """接口英文名：scatterupdatecomplainresult

        该接口用于运力返回用户投诉处理结果。

        :param token: 商户侧下单事件中推送的 Token 字段。
        :type token: str
        :param waybill_id: 运单 ID。
        :type waybill_id: str
        :param result: 处理结果。
        :type result: str
        :param desc: 处理结果说明。
        :type desc: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatterupdatecomplainresult.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatterupdatecomplainresult.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/scatter/update_complaint_result",
            json=ScatterUpdateComplainResultRequest(
                token=token, waybill_id=waybill_id, result=result, desc=desc
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def scatter_update_order_fee(
        self,
        token: str,
        waybill_id: str,
        need_pay: int,
        fee: int,
        original_fee: int,
        base_fee: int,
        *,
        insured_fee: Optional[int] = None,
        other_fee: Optional[int] = None,
        remark: Optional[int] = None,
        pay_goods_name: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：scatterupdateorderfee

        该接口用于运力更新需支付的运费。

        :param token: 商户侧下单事件中推送的 Token 字段。
        :type token: str
        :param waybill_id: 运单 ID。
        :type waybill_id: str
        :param need_pay: 是否需要用户在线支付， 0不需要，1需要，2需要(支付分)。
        :type need_pay: int
        :param fee: 需要支付的金额（一般等于original_fee，如有优惠则填最终需要支付的金额），单位分。
        :type fee: int
        :param original_fee: 原价（base_fee+insured_fee+other_fee），单位分。
        :type original_fee: int
        :param base_fee: 运费，单位分。
        :type base_fee: int
        :param insured_fee: 保价费，单位分。
        :type insured_fee: Optional[int]
        :param other_fee: 其他费用，单位分。
        :type other_fee: Optional[int]
        :param remark: 其他费用备注。
        :type remark: Optional[int]
        :param pay_goods_name: 商品名称（对应微信支付商品详情页上的商品名称）。
        :type pay_goods_name: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatterupdateorderfee.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatterupdateorderfee.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/single_waybill/fee",
            json=ScatterUpdateOrderFeeRequest(
                token=token,
                waybill_id=waybill_id,
                need_pay=need_pay,
                fee=fee,
                original_fee=original_fee,
                base_fee=base_fee,
                insured_fee=insured_fee,
                other_fee=other_fee,
                remark=remark,
                pay_goods_name=pay_goods_name,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def scatter_update_order_status(
        self,
        token: str,
        action_time: int,
        action_type: int,
        action_msg: str,
        pickup_courier_name: str,
        pickup_courier_phone: str,
        delivery_courier_name: str,
        delivery_courier_phone: str,
        *,
        waybill_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：scatterupdateorderstatus

        该接口用于运力更新订单状态。

        :param token: 商户侧下单事件中推送的Token字段。
        :type token: str
        :param action_time: 轨迹变化Unix时间戳。
        :type action_time: int
        :param action_type: 轨迹变化类型，例如 100001 表示揽件成功。完整枚举见本接口官方页面的 Body.action_type 表。
        :type action_type: int
        :param action_msg: 轨迹变化具体信息说明，展示在快递轨迹详情页中。
        :type action_msg: str
        :param pickup_courier_name: 取件员姓名。
        :type pickup_courier_name: str
        :param pickup_courier_phone: 取件员电话。
        :type pickup_courier_phone: str
        :param delivery_courier_name: 派件员姓名。
        :type delivery_courier_name: str
        :param delivery_courier_phone: 派件员电话。
        :type delivery_courier_phone: str
        :param waybill_id: 运单ID。
        :type waybill_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatterupdateorderstatus.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_scatterupdateorderstatus.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/single_waybill/update",
            json=ScatterUpdateOrderStatusRequest(
                token=token,
                waybill_id=waybill_id,
                action_time=action_time,
                action_type=action_type,
                action_msg=action_msg,
                pickup_courier_name=pickup_courier_name,
                pickup_courier_phone=pickup_courier_phone,
                delivery_courier_name=delivery_courier_name,
                delivery_courier_phone=delivery_courier_phone,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def update_business(
        self,
        shop_app_id: str,
        biz_id: str,
        result_code: int,
        *,
        result_msg: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：updateBusiness

        该接口用于更新商户审核结果。

        :param shop_app_id: 商户的小程序AppID，即审核商户事件中的 ShopAppID。
        :type shop_app_id: str
        :param biz_id: 商户账户。
        :type biz_id: str
        :param result_code: 审核结果，0 表示审核通过，其他表示审核失败。
        :type result_code: int
        :param result_msg: 审核错误原因，仅 result_code 不等于 0 时需要设置。
        :type result_msg: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_updatebusiness.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_updatebusiness.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/service/business/update",
            json=UpdateBusinessRequest(
                shop_app_id=shop_app_id,
                biz_id=biz_id,
                result_code=result_code,
                result_msg=result_msg,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def update_path(
        self,
        token: str,
        waybill_id: str,
        action_time: int,
        action_type: int,
        action_msg: str,
    ) -> StatusResponse:
        """接口英文名：updatePath

        该接口用于更新运单轨迹。

        :param token: 商户侧下单事件中推送的 Token 字段。
        :type token: str
        :param waybill_id: 运单 ID。
        :type waybill_id: str
        :param action_time: 轨迹变化 Unix 时间戳。
        :type action_time: int
        :param action_type: 轨迹变化类型，例如 200001 表示更新运输轨迹。完整枚举见本接口官方页面的“action_type 轨迹变化类型的合法值”。
        :type action_type: int
        :param action_msg: 轨迹变化具体信息说明，展示在快递轨迹详情页中。
        :type action_msg: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_updatepath.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-provider/api_updatepath.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/path/update",
            json=UpdatePathRequest(
                token=token,
                waybill_id=waybill_id,
                action_time=action_time,
                action_type=action_type,
                action_msg=action_msg,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
