# Generated from src/miniapp/api/immediate_delivery/deliver_by_provider.py by tools/generate_aio_api.py.
"""小程序即时配送服务商接口."""

from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.immediate_delivery.deliver_by_provider import (
    UpdateOrderRequest,
    UpdateOrderResponse,
)
from .._base import MiniAppAPI


class DeliverByProviderAPI(MiniAppAPI):
    """小程序即时配送服务商接口."""

    @renamed_keywords(shopid="shop_id")
    @validate_request
    async def update_order(
        self,
        wx_token: str,
        order_status: int,
        waybill_id: str,
        action_time: int,
        shop_id: str,
        shop_order_id: str,
        wxa_path: str,
        *,
        action_msg: Optional[str] = None,
        agent: Optional[JSON] = None,
        shop_no: Optional[str] = None,
        expected_delivery_time: Optional[int] = None,
    ) -> UpdateOrderResponse:
        """接口英文名：updateOrder.

        该接口用于更新配送单状态。

        Args:
            wx_token (str): 下单事件中推送的token字段。
            order_status (int): 订单状态。
            waybill_id (str): 配送单id。
            action_time (int): 状态变更时间点，Unix秒级时间戳。
            shop_id (str): 商家id， 由配送公司分配，可以是dev_id或者appkey。
            shop_order_id (str): 唯一标识订单的 ID，由商户生成。
            wxa_path (str): 配送公司小程序跳转路径，用于用户收到消息会间接跳转到这个页面。
            action_msg (Optional[str]): 附加信息。
            agent (Optional[JSON]): 骑手信息, 骑手接单时需返回。

                - name（str，骑手姓名）
                - phone（str，骑手电话）
                - is_phone_encrypted（数值，电话是否加密）
            shop_no (Optional[str]): 商家门店编号， 在配送公司侧登记。
            expected_delivery_time (Optional[int]): 预计送达时间戳， 骑手接单时需返回。

        Returns:
            UpdateOrderResponse: 包含 result_code、result_msg。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-provider/api_updateorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-provider/api_updateorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/delivery/update_order",
            json=UpdateOrderRequest(
                wx_token=wx_token,
                order_status=order_status,
                waybill_id=waybill_id,
                action_msg=action_msg,
                action_time=action_time,
                agent=agent,
                shopid=shop_id,
                shop_order_id=shop_order_id,
                shop_no=shop_no,
                wxa_path=wxa_path,
                expected_delivery_time=expected_delivery_time,
            ).to_payload(),
            result_processor=response_parser(UpdateOrderResponse),
        )
