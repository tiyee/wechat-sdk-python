# Generated from src/official_account/api/notify/subscribe.py by tools/generate_aio_api.py.
"""公众号通知订阅接口."""

from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.notify.subscribe import (
    StatusResponse,
    TemplateSubscribeRequest,
)
from .._base import OfficialAccountAPI


class SubscribeAPI(OfficialAccountAPI):
    """公众号通知订阅接口."""

    @renamed_keywords(touser="to_user", miniprogram="mini_program")
    @validate_request
    async def template_subscribe(
        self,
        to_user: str,
        template_id: str,
        scene: str,
        title: str,
        data: JSON,
        *,
        url: Optional[str] = None,
        mini_program: Optional[JSON] = None,
    ) -> StatusResponse:
        """接口英文名：templateSubscribe.

        该接口用于向已授权的用户发送一次性订阅消息。

        Args:
            to_user (str): 接收消息的用户openid。
            template_id (str): 订阅消息模板ID。
            scene (str): 订阅场景值。
            title (str): 消息标题(15字以内)。
            data (JSON): 消息内容。

                - content（对象，内容信息）
            url (Optional[str]): 点击消息跳转链接(需ICP备案)。
            mini_program (Optional[JSON]): 跳小程序配置。

                - appid（str，小程序appid）
                - pagepath（str，小程序页面路径）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/subscribe/api_templatesubscribe.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/subscribe/api_templatesubscribe.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/subscribe/api_templatesubscribe.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/subscribe/api_templatesubscribe.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/template/subscribe",
            json=TemplateSubscribeRequest(
                to_user=to_user,
                template_id=template_id,
                url=url,
                mini_program=mini_program,
                scene=scene,
                title=title,
                data=data,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
