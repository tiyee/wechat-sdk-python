# Generated from src/work/api/msg_audit/group_chat.py by tools/generate_aio_api.py.
"""企业微信会话存档内部群接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.msg_audit.group_chat import GetBody, GetResponse
from .. import WorkAPI


class GroupChatAPI(WorkAPI):
    """企业微信会话存档内部群接口."""

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取会话内容存档内部群信息。

        Args:
            **fields (Unpack[GetBody]): GetBody 定义的关键字参数。
                room_id: 必填。待查询的群id，协议字段 roomid。

        Returns:
            GetResponse: 包含 room_name、creator、room_create_time、notice 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92951
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/msgaudit/groupchat/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )


GroupchatAPI = GroupChatAPI
