from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.weixin_express.msgpush import (
    DeliveryPathNotifyRequest,
    DeliveryPathNotifyResponse,
    DeliveryUserQueryRequest,
    DeliveryUserQueryResponse,
)


class MsgpushAPI(MiniAppAPI):
    @validate_request
    def deliverypathnotify(
        self,
        sender: JSON,
        receiver: JSON,
        waybill_id: str,
        path: JSON,
        create_time: int,
    ) -> AccountResponse[DeliveryPathNotifyResponse]:
        """接口英文名：deliveryPathNotify

        该接口用于推送已绑定物流轨迹信息。

        :param sender: 寄件人。

            - name（str，姓名（收件人必传，寄件人非必传））
            - phone（str，电话（收件人必传，寄件人非必传））
            - province（str，省）
            - city（str，市）
            - area（str，区/县）
            - street（str，街道）
            - address（str，地址）
            - id（str，地址id）

        :type sender: JSON
        :param receiver: 收件人。

            - name（str，姓名（收件人必传，寄件人非必传））
            - phone（str，电话（收件人必传，寄件人非必传））
            - province（str，省）
            - city（str，市）
            - area（str，区/县）
            - street（str，街道）
            - address（str，地址）
            - id（str，地址id）

        :type receiver: JSON
        :param waybill_id: 运单号。
        :type waybill_id: str
        :param path: 当前需要推送消息的轨迹。

            - action_time（数值，轨迹变化Unix时间戳）
            - action_type（数值）
            - action_msg（str，轨迹变化具体信息说明，展示在快递轨迹详情页中）
            - pickup_courier_name（str，取件员姓名,当分配取件员成功时返回）
            - pickup_courier_phone（str，取件员电话,当分配取件员成功时返回）
            - delivery_courier_name（str，派件员姓名,当分配派件员成功时返回）
            - delivery_courier_phone（str，派件员电话,当分配派件员成功时返回）

        :type path: JSON
        :param create_time: 运单创建时间，unix时间戳（秒）。
        :type create_time: int
        :returns: DeliveryPathNotifyResponse 对象中的 exist 表示用户是否绑定 0-未绑定 1-已绑定。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DeliveryPathNotifyResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/msgpush/api_deliverypathnotify.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/msgpush/api_deliverypathnotify.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/delivery/pathnotify",
            json=DeliveryPathNotifyRequest(
                sender=sender,
                receiver=receiver,
                waybill_id=waybill_id,
                path=path,
                create_time=create_time,
            ).to_payload(),
            result_processor=account_response_parser(DeliveryPathNotifyResponse),
        )

    @validate_request
    def deliveryuserquery(
        self, phone: str
    ) -> AccountResponse[DeliveryUserQueryResponse]:
        """接口英文名：deliveryUserQuery

        该接口用于查询用户手机号状态。

        :param phone: 手机号。
        :type phone: str
        :returns: DeliveryUserQueryResponse 对象中的 exist 表示用户是否绑定 0-未绑定 1-已绑定。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DeliveryUserQueryResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/msgpush/api_deliveryuserquery.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/msgpush/api_deliveryuserquery.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/delivery/userquery",
            json=DeliveryUserQueryRequest(phone=phone).to_payload(),
            result_processor=account_response_parser(DeliveryUserQueryResponse),
        )
