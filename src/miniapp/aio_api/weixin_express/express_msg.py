# Generated from src/miniapp/api/weixin_express/express_msg.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import JSON, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.weixin_express.express_msg import (
    FollowWaybillRequest,
    FollowWaybillResponse,
    GetDeliveryListResponse,
    QueryFollowTraceRequest,
    QueryFollowTraceResponse,
    StatusResponse,
    UpdateFollowWaybillGoodsRequest,
)


class ExpressMsgAPI(MiniAppAPI):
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
        """接口英文名：follow_waybill

        该接口用于向微信物流服务上传运单信息。

        :param open_id: 用户openid。
        :type open_id: str
        :param receiver_phone: 收件人手机号，部分运力需要用户手机号作为查单依据。
        :type receiver_phone: str
        :param waybill_id: 运单号。
        :type waybill_id: str
        :param goods_info: 商品信息。

            - detail_list（对象列表，商品信息）

        :type goods_info: JSON
        :param trans_id: 交易单号（微信支付生成的交易单号，一般以420开头）。
        :type trans_id: str
        :param order_detail_path: 点击落地页商品卡片跳转路径（建议为订单详情页path），不传默认跳转小程序首页。
        :type order_detail_path: Optional[str]
        :param sender_phone: 寄件人手机号。
        :type sender_phone: Optional[str]
        :param delivery_id: 运力id（运单号所属运力公司id），该字段从 get_delivery_list 获取。
        :type delivery_id: Optional[str]
        :returns: FollowWaybillResponse 对象中的 waybill_token 表示查询id。
        :rtype: FollowWaybillResponse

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
        """接口英文名：get_delivery_list

        该接口用于获取运力id列表。

        :returns: GetDeliveryListResponse 对象，包含 delivery_list、count。
        :rtype: GetDeliveryListResponse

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
        """接口英文名：query_follow_trace

        该接口用于查询微信物流服务中的运单。

        :param waybill_token: 查询id。
        :type waybill_token: str
        :param open_id: 用户openid。
        :type open_id: Optional[str]
        :returns: QueryFollowTraceResponse 对象，包含 waybill_info、shop_info、delivery_info。
        :rtype: QueryFollowTraceResponse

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
        """接口英文名：update_follow_waybill_goods

        该接口用于更新物品信息接口。

        :param waybill_token: 查询id。
        :type waybill_token: str
        :param goods_info: 商品信息。

            - detail_list（对象列表，商品信息）

        :type goods_info: JSON
        :param open_id: 当前用户的 OpenID。
        :type open_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
