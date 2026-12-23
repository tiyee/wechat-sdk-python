# Generated from src/miniapp/api/sec_center/sec_check.py by tools/generate_aio_api.py.
"""小程序安全中心内容安全接口."""

from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.sec_center.sec_check import (
    MediaCheckAsyncRequest,
    MediaCheckAsyncResponse,
    MsgSecCheckRequest,
    MsgSecCheckResponse,
)
from .._base import MiniAppAPI


class SecCheckAPI(MiniAppAPI):
    """小程序安全中心内容安全接口."""

    @renamed_keywords(openid="open_id")
    @validate_request
    async def media_check_async(
        self, media_url: str, media_type: int, version: int, scene: int, open_id: str
    ) -> MediaCheckAsyncResponse:
        """接口英文名：mediaCheckAsync.

        该接口用于异步检查音频或图片的内容安全。

        Args:
            media_url (str): 要检测的图片或音频的url。
            media_type (int): 1:音频;2:图片。
            version (int): 接口版本号，2.0版本为固定值2。
            scene (int): 内容发布场景：1 资料，2 评论，3 论坛，4 社交日志。
            open_id (str): 用户的openid（用户需在近两小时访问过小程序）。

        Returns:
            MediaCheckAsyncResponse: trace_id 表示唯一请求标识，标记单次请求，用于匹配异步推送结果。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/sec-center/sec-check/api_mediacheckasync.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/sec-center/sec-check/api_mediacheckasync.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxa/media_check_async",
            json=MediaCheckAsyncRequest(
                media_url=media_url,
                media_type=media_type,
                version=version,
                scene=scene,
                openid=open_id,
            ).to_payload(),
            result_processor=response_parser(MediaCheckAsyncResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def msg_sec_check(
        self,
        content: str,
        version: int,
        scene: int,
        open_id: str,
        *,
        title: Optional[str] = None,
        nickname: Optional[str] = None,
        signature: Optional[str] = None,
    ) -> MsgSecCheckResponse:
        """接口英文名：msgSecCheck.

        该接口用于检查用户发布的文本是否含有违规内容。

        Args:
            content (str): 需检测的文本内容，文本字数的上限为2500字，需使用UTF-8编码。
            version (int): 接口版本号，2.0版本为固定值2。
            scene (int): 内容发布场景：1 资料，2 评论，3 论坛，4 社交日志。
            open_id (str): 用户的openid（用户需在近两小时访问过小程序）。
            title (Optional[str]): 文本标题，需使用UTF-8编码。
            nickname (Optional[str]): 用户昵称，需使用UTF-8编码。
            signature (Optional[str]): 个性签名，该参数仅在资料类场景有效(scene=1)，需使用UTF-8编码。

        Returns:
            MsgSecCheckResponse: 包含 detail、trace_id、result。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/sec-center/sec-check/api_msgseccheck.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/sec-center/sec-check/api_msgseccheck.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxa/msg_sec_check",
            json=MsgSecCheckRequest(
                content=content,
                version=version,
                scene=scene,
                openid=open_id,
                title=title,
                nickname=nickname,
                signature=signature,
            ).to_payload(),
            result_processor=response_parser(MsgSecCheckResponse),
        )
