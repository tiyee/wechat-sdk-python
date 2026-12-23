# Generated from src/miniapp/api/mp_message_management/updatable_message.py by tools/generate_aio_api.py.
"""小程序消息管理动态消息接口."""

from typing import List, Optional

from ....core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.mp_message_management.updatable_message import (
    CreateActivityIdParams,
    CreateActivityIdResponse,
    SetChatToolMsgRequest,
    SetUpdatableMsgRequest,
    StatusResponse,
)
from .._base import MiniAppAPI


class UpdatableMessageAPI(MiniAppAPI):
    """小程序消息管理动态消息接口."""

    @renamed_keywords(unionid="union_id", openid="open_id")
    @validate_request
    async def create_activity_id(
        self,
        *,
        union_id: Optional[str] = None,
        open_id: Optional[str] = None,
    ) -> CreateActivityIdResponse:
        """接口英文名：createActivityId.

        该接口用于创建activity_id。

        Args:
            union_id (Optional[str]): 为私密消息创建activity_id时，指定分享者为unionid用户。
            open_id (Optional[str]): 为私密消息创建activity_id时，指定分享者为openid用户。

        Returns:
            CreateActivityIdResponse: 包含 activity_id、expiration_time。

        Notes:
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
        """接口英文名：setChatToolMsg.

        该接口用于修改小程序聊天工具的动态卡片消息。

        Args:
            activity_id (str): 动态消息的 ID，通过 createActivityId 接口获取。
            target_state (int): 动态消息修改后的状态。
            template_id (str): 模板id。
            version_type (int): 0 正式版。
            participator_info_list (Optional[List[JSON]]): 更新后的聊天室成员状态。
                每个元素使用以下字段。

                - group_openid（str）
                - state（数值，用户对卡片事件的完成状态）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：setUpdatableMsg.

        该接口用于修改动态消息。

        Args:
            activity_id (str): 动态消息的 ID，通过 createActivityId 接口获取。
            target_state (int): 动态消息修改后的状态。
            template_info (JSON): 动态消息对应的模板信息。

                - parameter_list（对象列表，模板中需要修改的参数）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
