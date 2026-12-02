# Generated from src/work/api/meeting/advanced_layout.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.advanced_layout import (
    AddBody,
    AddResponse,
    ApplyBody,
    BatchDeleteBody,
    GetUserLayoutBody,
    GetUserLayoutResponse,
    ListBody,
    ListResponse,
    UpdateBody,
)


class AdvancedLayoutAPI(WorkAPI):
    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add

        该接口用于添加会议高级布局。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddBody]
        :returns: AddResponse 对象，保留微信返回的业务字段。
        :rtype: AddResponse

        https://developer.work.weixin.qq.com/document/path/98861
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def apply(self, **fields: Unpack[ApplyBody]) -> StatusResponse:
        """接口英文名：apply

        该接口用于设置高级布局。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ApplyBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98869
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/apply",
            json=self._checked_body(ApplyBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def batch_delete(self, **fields: Unpack[BatchDeleteBody]) -> StatusResponse:
        """接口英文名：batch_delete

        该接口用于批量删除布局。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchDeleteBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98866
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/batch_delete",
            json=self._checked_body(BatchDeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_user_layout(
        self, **fields: Unpack[GetUserLayoutBody]
    ) -> GetUserLayoutResponse:
        """接口英文名：get_user_layout

        该接口用于获取用户布局。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserLayoutBody]
        :returns: GetUserLayoutResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserLayoutResponse

        https://developer.work.weixin.qq.com/document/path/98865
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/get_user_layout",
            json=self._checked_body(GetUserLayoutBody, fields),
            result_processor=response_parser(GetUserLayoutResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取会议布局列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/98862
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于修改会议高级布局。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98868
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
