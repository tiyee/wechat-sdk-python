# Generated from src/work/api/kf/knowledge.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.kf.knowledge import (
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


class KnowledgeAPI(WorkAPI):
    async def add_group(self, **fields: Unpack[AddGroupBody]) -> StatusResponse:
        """接口英文名：add_group

        该接口用于添加分组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddGroupBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95971
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/add_group",
            json=self._checked_body(AddGroupBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def add_intent(self, **fields: Unpack[AddIntentBody]) -> AddIntentResponse:
        """接口英文名：add_intent

        该接口用于添加问答。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddIntentBody]
        :returns: AddIntentResponse 对象，保留微信返回的业务字段。
        :rtype: AddIntentResponse

        https://developer.work.weixin.qq.com/document/path/95972
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/add_intent",
            json=self._checked_body(AddIntentBody, fields),
            result_processor=response_parser(AddIntentResponse),
        )

    async def del_group(self, **fields: Unpack[DelGroupBody]) -> StatusResponse:
        """接口英文名：del_group

        该接口用于删除分组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelGroupBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95971
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/del_group",
            json=self._checked_body(DelGroupBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_intent(self, **fields: Unpack[DelIntentBody]) -> StatusResponse:
        """接口英文名：del_intent

        该接口用于删除问答。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelIntentBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95972
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/del_intent",
            json=self._checked_body(DelIntentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def list_group(self, **fields: Unpack[ListGroupBody]) -> ListGroupResponse:
        """接口英文名：list_group

        该接口用于获取分组列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListGroupBody]
        :returns: ListGroupResponse 对象，保留微信返回的业务字段。
        :rtype: ListGroupResponse

        https://developer.work.weixin.qq.com/document/path/95971
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/list_group",
            json=wire_body(ListGroupBody, fields),
            result_processor=response_parser(ListGroupResponse),
        )

    async def list_intent(self, **fields: Unpack[ListIntentBody]) -> ListIntentResponse:
        """接口英文名：list_intent

        该接口用于获取问答列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListIntentBody]
        :returns: ListIntentResponse 对象，保留微信返回的业务字段。
        :rtype: ListIntentResponse

        https://developer.work.weixin.qq.com/document/path/95972
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/list_intent",
            json=wire_body(ListIntentBody, fields),
            result_processor=response_parser(ListIntentResponse),
        )

    async def mod_group(self, **fields: Unpack[ModGroupBody]) -> StatusResponse:
        """接口英文名：mod_group

        该接口用于修改分组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModGroupBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95971
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/mod_group",
            json=self._checked_body(ModGroupBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def mod_intent(self, **fields: Unpack[ModIntentBody]) -> StatusResponse:
        """接口英文名：mod_intent

        该接口用于修改问答。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModIntentBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95972
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/knowledge/mod_intent",
            json=self._checked_body(ModIntentBody, fields),
            result_processor=response_parser(StatusResponse),
        )
