# Generated from src/pay/api/pay_score/service_order.py by tools/generate_aio_api.py.
from typing import Optional

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ..._resource import JSON, PayResource, one_id, segment
from ...models.pay_score.service_order import (
    CancelRequest,
    CancelResponse,
    CompleteRequest,
    CompleteResponse,
    CreateOrderRequest,
    CreateOrderResponse,
    GetOrderParams,
    GetOrderResponse,
    SyncRequest,
    SyncResponse,
    UpdateAmountRequest,
    UpdateAmountResponse,
)


class ServiceOrderAPI(PayResource):
    @validate_request
    async def create_order(
        self,
        *,
        out_order_no: str,
        service_id: str,
        service_introduction: str,
        post_payments: Optional[list] = None,
        post_discounts: Optional[list] = None,
        time_range: JSON,
        location: Optional[JSON] = None,
        risk_fund: JSON,
        attach: Optional[str] = None,
        notify_url: str,
        need_user_confirm: Optional[bool] = None,
        device: Optional[JSON] = None,
    ) -> CreateOrderResponse:
        """接口英文名：POST /v3/payscore/serviceorder

        该接口用于创建支付分订单。

        :param out_order_no: 商户服务订单号。
        :type out_order_no: str
        :param service_id: 服务ID。
        :type service_id: str
        :param service_introduction: 服务信息。
        :type service_introduction: str
        :param post_payments: 后付费项目。
            每个元素使用以下字段。

            - name（str，付费名称）
            - amount（int，付费金额）
            - description（str，付费说明）
            - count（int，付费数量）

        :type post_payments: Optional[list]
        :param post_discounts: 商户优惠。
            每个元素使用以下字段。

            - name（str，优惠名称）
            - description（str，优惠说明）
            - count（int，优惠数量）

        :type post_discounts: Optional[list]
        :param time_range: 服务时间段。

            - start_time（str，服务开始时间）
            - end_time（str，服务结束时间）
            - start_time_remark（str，服务开始时间备注）
            - end_time_remark（str，服务结束时间备注）

        :type time_range: JSON
        :param location: 服务位置。

            - start_location（str，服务开始地点）
            - end_location（str，服务结束地点）

        :type location: Optional[JSON]
        :param risk_fund: 服务风险金。

            - name（str，风险名称）
            - amount（int，风险金额）
            - description（str，风险说明）

        :type risk_fund: JSON
        :param attach: 商户数据包。
        :type attach: Optional[str]
        :param notify_url: 商户回调地址。
        :type notify_url: str
        :param need_user_confirm: 是否需要用户确认。
        :type need_user_confirm: Optional[bool]
        :param device: 设备信息。

            - start_device_id（str，服务开始的设备ID）
            - end_device_id（str，服务结束的设备ID）
            - materiel_no（str，物料URL）

        :type device: Optional[JSON]
        :returns: CreateOrderResponse 对象，包含 mch_id、out_order_no、service_id、service_introduction 等字段。
        :rtype: CreateOrderResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012587900.md
        """
        return await self._arequest(
            "POST",
            "/v3/payscore/serviceorder",
            json=CreateOrderRequest(
                out_order_no=out_order_no,
                appid=self.client._require_credential("app_id"),
                service_id=service_id,
                service_introduction=service_introduction,
                post_payments=post_payments,
                post_discounts=post_discounts,
                time_range=time_range,
                location=location,
                risk_fund=risk_fund,
                attach=attach,
                notify_url=notify_url,
                need_user_confirm=need_user_confirm,
                device=device,
            ).to_payload(),
            result_processor=response_parser(CreateOrderResponse),
        )

    @validate_request
    async def get_order(
        self,
        *,
        out_order_no: Optional[str] = None,
        service_id: str,
        query_id: Optional[str] = None,
    ) -> GetOrderResponse:
        """接口英文名：GET /v3/payscore/serviceorder

        该接口用于查询支付分订单。

        :param out_order_no: 商户服务订单号。
        :type out_order_no: Optional[str]
        :param service_id: 服务ID。
        :type service_id: str
        :param query_id: 查单ID。
        :type query_id: Optional[str]
        :returns: GetOrderResponse 对象，包含 out_order_no、service_id、mch_id、service_introduction 等字段。
        :rtype: GetOrderResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012587902.md
        """
        one_id(out_order_no=out_order_no, query_id=query_id)
        return await self._arequest(
            "GET",
            "/v3/payscore/serviceorder",
            params=parse_query(
                GetOrderParams,
                {
                    "out_order_no": out_order_no,
                    "service_id": service_id,
                    "appid": self.client._require_credential("app_id"),
                    "query_id": query_id,
                },
            ),
            result_processor=response_parser(GetOrderResponse),
        )

    @validate_request
    async def cancel(
        self,
        *,
        out_order_no: str,
        service_id: Optional[str] = None,
        reason: str,
    ) -> CancelResponse:
        """接口英文名：POST /v3/payscore/serviceorder/{out_order_no}/cancel

        该接口用于取消支付分订单。

        :param out_order_no: 商户服务订单号。
        :type out_order_no: str
        :param service_id: 服务ID。
        :type service_id: Optional[str]
        :param reason: 撤销原因。
        :type reason: str
        :returns: CancelResponse 对象，包含 mch_id、out_order_no、service_id、order_id。
        :rtype: CancelResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012587905.md
        """
        return await self._arequest(
            "POST",
            f"/v3/payscore/serviceorder/{segment(out_order_no)}/cancel",
            json=CancelRequest(
                appid=self.client._require_credential("app_id"),
                service_id=service_id,
                reason=reason,
            ).to_payload(),
            result_processor=response_parser(CancelResponse),
        )

    @validate_request
    async def complete(
        self,
        *,
        out_order_no: str,
        service_id: str,
        post_payments: list,
        post_discounts: Optional[list] = None,
        total_amount: int,
        time_range: Optional[JSON] = None,
        location: Optional[JSON] = None,
        profit_sharing: Optional[bool] = None,
        goods_tag: Optional[str] = None,
        device: Optional[JSON] = None,
    ) -> CompleteResponse:
        """接口英文名：POST /v3/payscore/serviceorder/{out_order_no}/complete

        该接口用于完结支付分订单。

        :param out_order_no: 商户服务订单号。
        :type out_order_no: str
        :param service_id: 服务ID。
        :type service_id: str
        :param post_payments: 后付费项目。
            每个元素使用以下字段。

            - name（str，付费名称）
            - amount（int，付费金额）
            - description（str，付费说明）
            - count（int，付费数量）

        :type post_payments: list
        :param post_discounts: 商户优惠。
            每个元素使用以下字段。

            - name（str，优惠名称）
            - description（str，优惠说明）
            - amount（int，优惠金额）
            - count（int，优惠数量）

        :type post_discounts: Optional[list]
        :param total_amount: 总金额，单位为分。
        :type total_amount: int
        :param time_range: 实际服务时间段。

            - start_time（str，服务开始时间）
            - end_time（str，服务结束时间）
            - start_time_remark（str，服务开始时间备注）
            - end_time_remark（str，服务结束时间备注）

        :type time_range: Optional[JSON]
        :param location: 实际服务位置。

            - end_location（str，服务结束地点）

        :type location: Optional[JSON]
        :param profit_sharing: 微信支付服务分账标记。
        :type profit_sharing: Optional[bool]
        :param goods_tag: 订单优惠标记。
        :type goods_tag: Optional[str]
        :param device: 设备信息。

            - start_device_id（str，服务开始的设备ID）
            - end_device_id（str，服务结束的设备ID）
            - materiel_no（str，物料URL）

        :type device: Optional[JSON]
        :returns: CompleteResponse 对象，包含 mch_id、out_order_no、service_id、service_introduction 等字段。
        :rtype: CompleteResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012587955.md
        """
        return await self._arequest(
            "POST",
            f"/v3/payscore/serviceorder/{segment(out_order_no)}/complete",
            json=CompleteRequest(
                appid=self.client._require_credential("app_id"),
                service_id=service_id,
                post_payments=post_payments,
                post_discounts=post_discounts,
                total_amount=total_amount,
                time_range=time_range,
                location=location,
                profit_sharing=profit_sharing,
                goods_tag=goods_tag,
                device=device,
            ).to_payload(),
            result_processor=response_parser(CompleteResponse),
        )

    @validate_request
    async def update_amount(
        self,
        *,
        out_order_no: str,
        service_id: str,
        post_payments: list,
        post_discounts: Optional[list] = None,
        total_amount: int,
        reason: str,
        device: Optional[JSON] = None,
    ) -> UpdateAmountResponse:
        """接口英文名：POST /v3/payscore/serviceorder/{out_order_no}/modify

        该接口用于修改订单金额。

        :param out_order_no: 商户服务订单号。
        :type out_order_no: str
        :param service_id: 服务ID。
        :type service_id: str
        :param post_payments: 后付费项目。
            每个元素使用以下字段。

            - name（str，付费名称）
            - amount（int，付费金额）
            - description（str，付费说明）
            - count（int，付费数量）

        :type post_payments: list
        :param post_discounts: 后付费商户优惠。
            每个元素使用以下字段。

            - name（str，优惠名称）
            - description（str，优惠说明）
            - amount（int，优惠金额）
            - count（int，优惠数量）

        :type post_discounts: Optional[list]
        :param total_amount: 总金额，单位为分。
        :type total_amount: int
        :param reason: 修改原因。
        :type reason: str
        :param device: 设备信息。

            - start_device_id（str，服务开始的设备ID）
            - end_device_id（str，服务结束的设备ID）
            - materiel_no（str，物料URL）

        :type device: Optional[JSON]
        :returns: UpdateAmountResponse 对象，包含 out_order_no、service_id、mch_id、service_introduction 等字段。
        :rtype: UpdateAmountResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012587957.md
        """
        return await self._arequest(
            "POST",
            f"/v3/payscore/serviceorder/{segment(out_order_no)}/modify",
            json=UpdateAmountRequest(
                appid=self.client._require_credential("app_id"),
                service_id=service_id,
                post_payments=post_payments,
                post_discounts=post_discounts,
                total_amount=total_amount,
                reason=reason,
                device=device,
            ).to_payload(),
            result_processor=response_parser(UpdateAmountResponse),
        )

    @renamed_keywords(type="scene_type")
    @validate_request
    async def sync(
        self, *, out_order_no: str, service_id: str, scene_type: str, detail: JSON
    ) -> SyncResponse:
        """接口英文名：POST /v3/payscore/serviceorder/{out_order_no}/sync

        该接口用于同步订单状态。

        :param out_order_no: 商户服务订单号。
        :type out_order_no: str
        :param service_id: 服务ID。
        :type service_id: str
        :param scene_type: 场景类型。
        :type scene_type: str
        :param detail: 内容信息详情。

            - paid_time（str，收款成功时间）

        :type detail: JSON
        :returns: SyncResponse 对象，包含 out_order_no、service_id、mch_id、service_introduction 等字段。
        :rtype: SyncResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012587962.md
        """
        return await self._arequest(
            "POST",
            f"/v3/payscore/serviceorder/{segment(out_order_no)}/sync",
            json=SyncRequest(
                appid=self.client._require_credential("app_id"),
                service_id=service_id,
                type=scene_type,
                detail=detail,
            ).to_payload(),
            result_processor=response_parser(SyncResponse),
        )
