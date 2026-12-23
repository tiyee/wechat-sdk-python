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
            **fields (Unpack[GetBody]): 必填参数为 room_id。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 room_name、creator、room_create_time、notice 等业务字段。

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
