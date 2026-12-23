# Generated from src/miniapp/api/red_packet_cover.py by tools/generate_aio_api.py.
"""小程序红包封面接口."""

from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.red_packet_cover import (
    GetRedPacketCoverUrlRequest,
    GetRedPacketCoverUrlResponse,
)
from ._base import MiniAppAPI


class RedPacketCoverAPI(MiniAppAPI):
    """小程序红包封面接口."""

    @renamed_keywords(openid="open_id", ctoken="c_token")
    @validate_request
    async def get_red_packet_cover_url(
        self, open_id: str, c_token: str
    ) -> GetRedPacketCoverUrlResponse:
        """接口英文名：getRedPacketCoverUrl.

        该接口用于获取微信红包封面。

        Args:
            open_id (str): 可领取用户的openid。
            c_token (str): 在红包封面平台获取发放ctoken（需要指定可以发放的appid）。

        Returns:
            GetRedPacketCoverUrlResponse: 业务结果位于 data，其中的字段有 url。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/red-packet-cover/api_getredpacketcoverurl.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/red-packet-cover/api_getredpacketcoverurl.md
        """
        return await self._arequest(
            "POST",
            "/redpacketcover/wxapp/cover_url/get_by_token",
            json=GetRedPacketCoverUrlRequest(
                openid=open_id, ctoken=c_token
            ).to_payload(),
            result_processor=response_parser(GetRedPacketCoverUrlResponse),
        )
