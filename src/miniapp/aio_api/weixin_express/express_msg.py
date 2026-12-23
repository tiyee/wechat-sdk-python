# Generated from src/miniapp/api/weixin_express/express_msg.py by tools/generate_aio_api.py.
"""小程序微信物流运单接口."""

from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.weixin_express.express_msg import (
    FollowWaybillRequest,
    FollowWaybillResponse,
    GetDeliveryListResponse,
    QueryFollowTraceRequest,
    QueryFollowTraceResponse,
    StatusResponse,
    UpdateFollowWaybillGoodsRequest,
)
from .._base import MiniAppAPI


class ExpressMsgAPI(MiniAppAPI):
    """小程序微信物流运单接口."""

    @renamed_keywords(openid="open_id")
    @validate_request
    async def follow_waybill(
        self,
        open_id: str,
        receiver_phone: str,
        waybill_id: str,
        goods_info: JSON,
        trans_id: str,
        *,
        order_detail_path: Optional[str] = None,
        sender_phone: Optional[str] = None,
        delivery_id: Optional[str] = None,
    ) -> FollowWaybillResponse:
        """接口英文名：follow_waybill.

        该接口用于向微信物流服务上传运单信息。

        Args:
            open_id (str): 用户openid。
            receiver_phone (str): 收件人手机号，部分运力需要用户手机号作为查单依据。
            waybill_id (str): 运单号。
            goods_info (JSON): 商品信息。

                - detail_list（对象列表，商品信息）
            trans_id (str): 交易单号（微信支付生成的交易单号，一般以420开头）。
            order_detail_path (Optional[str]): 点击落地页商品卡片跳转路径（建议为订单详情页path），不传默认跳转小程序首页。
            sender_phone (Optional[str]): 寄件人手机号。
            delivery_id (Optional[str]): 运力id（运单号所属运力公司id），该字段从 get_delivery_list 获取。

        Returns:
            FollowWaybillResponse: waybill_token 表示查询id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-msg/api_follow_waybill.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-msg/api_follow_waybill.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/open_msg/follow_waybill",
            json=FollowWaybillRequest(
                openid=open_id,
                sender_phone=sender_phone,
                receiver_phone=receiver_phone,
                waybill_id=waybill_id,
                goods_info=goods_info,
                trans_id=trans_id,
                order_detail_path=order_detail_path,
                delivery_id=delivery_id,
            ).to_payload(),
            result_processor=response_parser(FollowWaybillResponse),
        )

    @validate_request
    async def get_delivery_list(self) -> GetDeliveryListResponse:
        """接口英文名：get_delivery_list.

        该接口用于获取运力id列表。

        Returns:
            GetDeliveryListResponse: 包含 delivery_list、count。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-msg/api_get_delivery_list.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-msg/api_get_delivery_list.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/open_msg/get_delivery_list",
            result_processor=response_parser(GetDeliveryListResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def query_follow_trace(
        self,
        waybill_token: str,
        *,
        open_id: Optional[str] = None,
    ) -> QueryFollowTraceResponse:
        """接口英文名：query_follow_trace.

        该接口用于查询微信物流服务中的运单。

        Args:
            waybill_token (str): 查询id。
            open_id (Optional[str]): 用户openid。

        Returns:
            QueryFollowTraceResponse: 包含 waybill_info、shop_info、delivery_info。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-msg/api_query_follow_trace.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-msg/api_query_follow_trace.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/open_msg/query_follow_trace",
            json=QueryFollowTraceRequest(
                waybill_token=waybill_token, openid=open_id
            ).to_payload(),
            result_processor=response_parser(QueryFollowTraceResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def update_follow_waybill_goods(
        self,
        waybill_token: str,
        goods_info: JSON,
        *,
        open_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：update_follow_waybill_goods.

        该接口用于更新物品信息接口。

        Args:
            waybill_token (str): 查询id。
            goods_info (JSON): 商品信息。

                - detail_list（对象列表，商品信息）
            open_id (Optional[str]): 当前用户的 OpenID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-msg/api_update_follow_waybill_goods.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-msg/api_update_follow_waybill_goods.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/open_msg/update_follow_waybill_goods",
            json=UpdateFollowWaybillGoodsRequest(
                waybill_token=waybill_token, goods_info=goods_info, openid=open_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
