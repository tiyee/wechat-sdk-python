# Generated from src/work/api/we_doc/smart_sheet/group_chat.py by tools/generate_aio_api.py.
"""企业微信智能表格群聊接口."""

from typing_extensions import Unpack

from .....core.models import StatusResponse
from .....core.responses import response_parser
from ....models.we_doc.smart_sheet.group_chat import (
    GetBody,
    GetResponse,
    ListBody,
    ListResponse,
    UpdateBody,
)
from ... import WorkAPI


class GroupChatAPI(WorkAPI):
    """企业微信智能表格群聊接口."""

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取群聊会话。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 doc_id、chat_id。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 name、owner、user_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101028
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/groupchat/get",
            json=self._checked_body(GetBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取群聊列表。

        Args:
            **fields (Unpack[ListBody]): 必填参数为 doc_id。按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 has_more、next_cursor、chat_id_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/100989
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/groupchat/list",
            json=self._checked_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改群聊会话。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 doc_id、chat_id。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101029
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/groupchat/update",
            json=self._checked_body(UpdateBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )


GroupchatAPI = GroupChatAPI
