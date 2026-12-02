# Generated from src/official_account/api/notify/subscribe.py by tools/generate_aio_api.py.
"""微信公众号 notify/subscribe 接口。"""

from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.notify.subscribe import (
    StatusResponse,
    TemplateSubscribeRequest,
)

from ....core.request import JSON


class SubscribeAPI(OfficialAccountAPI):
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
        """接口英文名：templateSubscribe

        该接口用于向已授权的用户发送一次性订阅消息。

        :param to_user: 接收消息的用户openid。
        :type to_user: str
        :param template_id: 订阅消息模板ID。
        :type template_id: str
        :param scene: 订阅场景值。
        :type scene: str
        :param title: 消息标题(15字以内)。
        :type title: str
        :param data: 消息内容。

            - content（对象，内容信息）

        :type data: JSON
        :param url: 点击消息跳转链接(需ICP备案)。
        :type url: Optional[str]
        :param mini_program: 跳小程序配置。

            - appid（str，小程序appid）
            - pagepath（str，小程序页面路径）

        :type mini_program: Optional[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
