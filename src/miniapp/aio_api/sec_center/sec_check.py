# Generated from src/miniapp/api/sec_center/sec_check.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.sec_center.sec_check import (
    MediaCheckAsyncRequest,
    MediaCheckAsyncResponse,
    MsgSecCheckRequest,
    MsgSecCheckResponse,
)


class SecCheckAPI(MiniAppAPI):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def media_check_async(
        self, media_url: str, media_type: int, version: int, scene: int, open_id: str
    ) -> MediaCheckAsyncResponse:
        """接口英文名：mediaCheckAsync

        该接口用于异步检查音频或图片的内容安全。

        :param media_url: 要检测的图片或音频的url。
        :type media_url: str
        :param media_type: 1:音频;2:图片。
        :type media_type: int
        :param version: 接口版本号，2.0版本为固定值2。
        :type version: int
        :param scene: 内容发布场景：1 资料，2 评论，3 论坛，4 社交日志。
        :type scene: int
        :param open_id: 用户的openid（用户需在近两小时访问过小程序）。
        :type open_id: str
        :returns: MediaCheckAsyncResponse 对象中的 trace_id 表示唯一请求标识，标记单次请求，用于匹配异步推送结果。
        :rtype: MediaCheckAsyncResponse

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
        """接口英文名：msgSecCheck

        该接口用于检查用户发布的文本是否含有违规内容。

        :param content: 需检测的文本内容，文本字数的上限为2500字，需使用UTF-8编码。
        :type content: str
        :param version: 接口版本号，2.0版本为固定值2。
        :type version: int
        :param scene: 内容发布场景：1 资料，2 评论，3 论坛，4 社交日志。
        :type scene: int
        :param open_id: 用户的openid（用户需在近两小时访问过小程序）。
        :type open_id: str
        :param title: 文本标题，需使用UTF-8编码。
        :type title: Optional[str]
        :param nickname: 用户昵称，需使用UTF-8编码。
        :type nickname: Optional[str]
        :param signature: 个性签名，该参数仅在资料类场景有效(scene=1)，需使用UTF-8编码。
        :type signature: Optional[str]
        :returns: MsgSecCheckResponse 对象，包含 detail、trace_id、result。
        :rtype: MsgSecCheckResponse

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
