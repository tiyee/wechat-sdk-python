# Generated from src/work/api/kf/knowledge.py by tools/generate_aio_api.py.
"""企业微信客服知识库接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.kf.knowledge import (
    AddGroupBody,
    AddIntentBody,
    AddIntentResponse,
    DelGroupBody,
    DelIntentBody,
    ListGroupBody,
    ListGroupResponse,
    ListIntentBody,
    ListIntentResponse,
    ModGroupBody,
    ModIntentBody,
)
from .. import WorkAPI


class KnowledgeAPI(WorkAPI):
    """企业微信客服知识库接口."""

    async def add_group(self, **fields: Unpack[AddGroupBody]) -> StatusResponse:
        """接口英文名：add_group.

        该接口用于添加分组。

        Args:
            **fields (Unpack[AddGroupBody]): 必填参数为 name。按 AddGroupBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95971
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/add_group",
            json=self._checked_body(AddGroupBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def add_intent(self, **fields: Unpack[AddIntentBody]) -> AddIntentResponse:
        """接口英文名：add_intent.

        该接口用于添加问答。

        Args:
            **fields (Unpack[AddIntentBody]): 必填参数为 group_id、question、answers。按 AddIntentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddIntentResponse: 包含 intent_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95972
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/add_intent",
            json=self._checked_body(AddIntentBody, fields),
            result_processor=response_parser(AddIntentResponse),
        )

    async def del_group(self, **fields: Unpack[DelGroupBody]) -> StatusResponse:
        """接口英文名：del_group.

        该接口用于删除分组。

        Args:
            **fields (Unpack[DelGroupBody]): 必填参数为 group_id。按 DelGroupBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95971
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/del_group",
            json=self._checked_body(DelGroupBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_intent(self, **fields: Unpack[DelIntentBody]) -> StatusResponse:
        """接口英文名：del_intent.

        该接口用于删除问答。

        Args:
            **fields (Unpack[DelIntentBody]): 必填参数为 intent_id。按 DelIntentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95972
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/del_intent",
            json=self._checked_body(DelIntentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def list_group(self, **fields: Unpack[ListGroupBody]) -> ListGroupResponse:
        """接口英文名：list_group.

        该接口用于获取分组列表。

        Args:
            **fields (Unpack[ListGroupBody]): 按 ListGroupBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListGroupResponse: 包含 next_cursor、group_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95971
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/list_group",
            json=wire_body(ListGroupBody, fields),
            result_processor=response_parser(ListGroupResponse),
        )

    async def list_intent(self, **fields: Unpack[ListIntentBody]) -> ListIntentResponse:
        """接口英文名：list_intent.

        该接口用于获取问答列表。

        Args:
            **fields (Unpack[ListIntentBody]): 按 ListIntentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListIntentResponse: 包含 next_cursor、has_more、intent_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95972
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/list_intent",
            json=wire_body(ListIntentBody, fields),
            result_processor=response_parser(ListIntentResponse),
        )

    async def mod_group(self, **fields: Unpack[ModGroupBody]) -> StatusResponse:
        """接口英文名：mod_group.

        该接口用于修改分组。

        Args:
            **fields (Unpack[ModGroupBody]): 必填参数为 group_id、name。按 ModGroupBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95971
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/mod_group",
            json=self._checked_body(ModGroupBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def mod_intent(self, **fields: Unpack[ModIntentBody]) -> StatusResponse:
        """接口英文名：mod_intent.

        该接口用于修改问答。

        Args:
            **fields (Unpack[ModIntentBody]): 必填参数为 intent_id。按 ModIntentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95972
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/mod_intent",
            json=self._checked_body(ModIntentBody, fields),
            result_processor=response_parser(StatusResponse),
        )
