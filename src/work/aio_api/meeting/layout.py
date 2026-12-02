# Generated from src/work/api/meeting/layout.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.layout import (
    AddBackgroundBody,
    AddBackgroundResponse,
    AddBody,
    AddResponse,
    BatchDeleteBackgroundBody,
    DeleteBackgroundBody,
    ListBackgroundBody,
    ListBackgroundResponse,
    ListTemplateResponse,
    SetDefaultBackgroundBody,
    SetDefaultBody,
    UpdateBody,
)


class LayoutAPI(WorkAPI):
    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add

        该接口用于添加会议基础布局。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddBody]
        :returns: AddResponse 对象，保留微信返回的业务字段。
        :rtype: AddResponse

        https://developer.work.weixin.qq.com/document/path/98845
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def add_background(
        self, **fields: Unpack[AddBackgroundBody]
    ) -> AddBackgroundResponse:
        """接口英文名：add_background

        该接口用于添加会议背景。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddBackgroundBody]
        :returns: AddBackgroundResponse 对象，保留微信返回的业务字段。
        :rtype: AddBackgroundResponse

        https://developer.work.weixin.qq.com/document/path/98851
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/add_background",
            json=self._checked_body(AddBackgroundBody, fields),
            result_processor=response_parser(AddBackgroundResponse),
        )

    async def batch_delete_background(
        self, **fields: Unpack[BatchDeleteBackgroundBody]
    ) -> StatusResponse:
        """接口英文名：batch_delete_background

        该接口用于批量删除会议背景。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchDeleteBackgroundBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98854
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/batch_delete_background",
            json=self._checked_body(BatchDeleteBackgroundBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_background(
        self, **fields: Unpack[DeleteBackgroundBody]
    ) -> StatusResponse:
        """接口英文名：delete_background

        该接口用于删除会议背景。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteBackgroundBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98853
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/delete_background",
            json=self._checked_body(DeleteBackgroundBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def list_background(
        self, **fields: Unpack[ListBackgroundBody]
    ) -> ListBackgroundResponse:
        """接口英文名：list_background

        该接口用于获取会议背景列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBackgroundBody]
        :returns: ListBackgroundResponse 对象，保留微信返回的业务字段。
        :rtype: ListBackgroundResponse

        https://developer.work.weixin.qq.com/document/path/98856
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/list_background",
            json=self._checked_body(ListBackgroundBody, fields),
            result_processor=response_parser(ListBackgroundResponse),
        )

    async def list_template(self) -> ListTemplateResponse:
        """接口英文名：list_template

        该接口用于获取布局模板列表。

        :returns: ListTemplateResponse 对象，保留微信返回的业务字段。
        :rtype: ListTemplateResponse

        https://developer.work.weixin.qq.com/document/path/98844
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/meeting/layout/list_template",
            result_processor=response_parser(ListTemplateResponse),
        )

    async def set_default(self, **fields: Unpack[SetDefaultBody]) -> StatusResponse:
        """接口英文名：set_default

        该接口用于设置会议默认布局。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetDefaultBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98847
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/set_default",
            json=self._checked_body(SetDefaultBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_default_background(
        self, **fields: Unpack[SetDefaultBackgroundBody]
    ) -> StatusResponse:
        """接口英文名：set_default_background

        该接口用于设置会议默认背景。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetDefaultBackgroundBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98852
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/set_default_background",
            json=self._checked_body(SetDefaultBackgroundBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于修改会议基础布局。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98846
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
