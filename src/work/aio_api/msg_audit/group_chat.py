# Generated from src/work/api/msg_audit/group_chat.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.msg_audit.group_chat import GetBody, GetResponse


class GroupChatAPI(WorkAPI):
    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取会话内容存档内部群信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/92951
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/msgaudit/groupchat/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )


GroupchatAPI = GroupChatAPI
