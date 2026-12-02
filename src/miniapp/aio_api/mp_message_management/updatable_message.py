# Generated from src/miniapp/api/mp_message_management/updatable_message.py by tools/generate_aio_api.py.
from typing import List, Optional

from wechat_sdk.core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.mp_message_management.updatable_message import (
    CreateActivityIdParams,
    CreateActivityIdResponse,
    SetChatToolMsgRequest,
    SetUpdatableMsgRequest,
    StatusResponse,
)


class UpdatableMessageAPI(MiniAppAPI):
    @renamed_keywords(unionid="union_id", openid="open_id")
    @validate_request
    async def create_activity_id(
        self,
        *,
        union_id: Optional[str] = None,
        open_id: Optional[str] = None,
    ) -> CreateActivityIdResponse:
        """接口英文名：createActivityId

        该接口用于创建activity_id。

        :param union_id: 为私密消息创建activity_id时，指定分享者为unionid用户。
        :type union_id: Optional[str]
        :param open_id: 为私密消息创建activity_id时，指定分享者为openid用户。
        :type open_id: Optional[str]
        :returns: CreateActivityIdResponse 对象，包含 activity_id、expiration_time。
        :rtype: CreateActivityIdResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/updatable-message/api_createactivityid.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/updatable-message/api_createactivityid.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/message/wxopen/activityid/create",
            params=parse_query(
                CreateActivityIdParams, {"unionid": union_id, "openid": open_id}
            ),
            allow_retry=False,
            result_processor=response_parser(CreateActivityIdResponse),
        )

    @validate_request
    async def set_chat_tool_msg(
        self,
        activity_id: str,
        target_state: int,
        template_id: str,
        version_type: int,
        *,
        participator_info_list: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：setChatToolMsg

        该接口用于修改小程序聊天工具的动态卡片消息。

        :param activity_id: 动态消息的 ID，通过 createActivityId 接口获取。
        :type activity_id: str
        :param target_state: 动态消息修改后的状态。
        :type target_state: int
        :param template_id: 模板id。
        :type template_id: str
        :param version_type: 0 正式版。
        :type version_type: int
        :param participator_info_list: 更新后的聊天室成员状态。
            每个元素使用以下字段。

            - group_openid（str）
            - state（数值，用户对卡片事件的完成状态）

        :type participator_info_list: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/updatable-message/api_setchattoolmsg.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/updatable-message/api_setchattoolmsg.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/wxopen/chattoolmsg/send",
            json=SetChatToolMsgRequest(
                activity_id=activity_id,
                target_state=target_state,
                template_id=template_id,
                participator_info_list=participator_info_list,
                version_type=version_type,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def set_updatable_msg(
        self, activity_id: str, target_state: int, template_info: JSON
    ) -> StatusResponse:
        """接口英文名：setUpdatableMsg

        该接口用于修改动态消息。

        :param activity_id: 动态消息的 ID，通过 createActivityId 接口获取。
        :type activity_id: str
        :param target_state: 动态消息修改后的状态。
        :type target_state: int
        :param template_info: 动态消息对应的模板信息。

            - parameter_list（对象列表，模板中需要修改的参数）

        :type template_info: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/updatable-message/api_setupdatablemsg.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/updatable-message/api_setupdatablemsg.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/wxopen/updatablemsg/send",
            json=SetUpdatableMsgRequest(
                activity_id=activity_id,
                target_state=target_state,
                template_info=template_info,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
