# Generated from src/miniapp/api/weixin_express/msg_push.py by tools/generate_aio_api.py.
"""小程序微信物流运单推送接口."""

from ....core.request import JSON, validate_request
from ....core.responses import response_parser
from ...models.weixin_express.msg_push import (
    DeliveryPathNotifyRequest,
    DeliveryPathNotifyResponse,
    DeliveryUserQueryRequest,
    DeliveryUserQueryResponse,
)
from .._base import MiniAppAPI


class MsgPushAPI(MiniAppAPI):
    """小程序微信物流运单推送接口."""

    @validate_request
    async def delivery_path_notify(
        self,
        sender: JSON,
        receiver: JSON,
        waybill_id: str,
        path: JSON,
        create_time: int,
    ) -> DeliveryPathNotifyResponse:
        """接口英文名：deliveryPathNotify.

        该接口用于推送已绑定物流轨迹信息。

        Args:
            sender (JSON): 寄件人。

                - name（str，姓名（收件人必传，寄件人非必传））
                - phone（str，电话（收件人必传，寄件人非必传））
                - province（str，省）
                - city（str，市）
                - area（str，区/县）
                - street（str，街道）
                - address（str，地址）
                - id（str，地址id）
            receiver (JSON): 收件人。

                - name（str，姓名（收件人必传，寄件人非必传））
                - phone（str，电话（收件人必传，寄件人非必传））
                - province（str，省）
                - city（str，市）
                - area（str，区/县）
                - street（str，街道）
                - address（str，地址）
                - id（str，地址id）
            waybill_id (str): 运单号。
            path (JSON): 当前需要推送消息的轨迹。

                - action_time（数值，轨迹变化Unix时间戳）
                - action_type（数值）
                - action_msg（str，轨迹变化具体信息说明，展示在快递轨迹详情页中）
                - pickup_courier_name（str，取件员姓名,当分配取件员成功时返回）
                - pickup_courier_phone（str，取件员电话,当分配取件员成功时返回）
                - delivery_courier_name（str，派件员姓名,当分配派件员成功时返回）
                - delivery_courier_phone（str，派件员电话,当分配派件员成功时返回）
            create_time (int): 运单创建时间，unix时间戳（秒）。

        Returns:
            DeliveryPathNotifyResponse: exist 表示用户是否绑定 0-未绑定 1-已绑定。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/msgpush/api_deliverypathnotify.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/msgpush/api_deliverypathnotify.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/pathnotify",
            json=DeliveryPathNotifyRequest(
                sender=sender,
                receiver=receiver,
                waybill_id=waybill_id,
                path=path,
                create_time=create_time,
            ).to_payload(),
            result_processor=response_parser(DeliveryPathNotifyResponse),
        )

    @validate_request
    async def delivery_user_query(self, phone: str) -> DeliveryUserQueryResponse:
        """接口英文名：deliveryUserQuery.

        该接口用于查询用户手机号状态。

        Args:
            phone (str): 手机号。

        Returns:
            DeliveryUserQueryResponse: exist 表示用户是否绑定 0-未绑定 1-已绑定。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/msgpush/api_deliveryuserquery.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/msgpush/api_deliveryuserquery.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/userquery",
            json=DeliveryUserQueryRequest(phone=phone).to_payload(),
            result_processor=response_parser(DeliveryUserQueryResponse),
        )
