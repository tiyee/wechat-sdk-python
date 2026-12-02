# Generated from src/work/api/we_doc/smart_sheet/smart_sheet.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.we_doc.smart_sheet.content_priv import ContentPrivAPI
from wechat_sdk.work.aio_api.we_doc.smart_sheet.group_chat import GroupChatAPI
from wechat_sdk.work.models.we_doc.smart_sheet.smart_sheet import (
    AddFieldGroupBody,
    AddFieldGroupResponse,
    AddFieldsBody,
    AddFieldsResponse,
    AddRecordsBody,
    AddRecordsResponse,
    AddSheetBody,
    AddSheetResponse,
    AddViewBody,
    AddViewResponse,
    DeleteFieldGroupsBody,
    DeleteFieldsBody,
    DeleteRecordsBody,
    DeleteSheetBody,
    DeleteViewsBody,
    GetFieldGroupsBody,
    GetFieldGroupsResponse,
    GetFieldsBody,
    GetFieldsResponse,
    GetRecordsBody,
    GetRecordsResponse,
    GetSheetBody,
    GetSheetResponse,
    GetViewsBody,
    GetViewsResponse,
    UpdateFieldGroupBody,
    UpdateFieldGroupResponse,
    UpdateFieldsBody,
    UpdateFieldsResponse,
    UpdateRecordsBody,
    UpdateRecordsResponse,
    UpdateSheetBody,
    UpdateViewBody,
    UpdateViewResponse,
    WebhookResponse,
)


class SmartSheetAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.content_priv = ContentPrivAPI(client)
        self.group_chat = self.groupchat = GroupChatAPI(client)

    async def add_field_group(
        self, **fields: Unpack[AddFieldGroupBody]
    ) -> AddFieldGroupResponse:
        """接口英文名：add_field_group

        该接口用于添加编组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddFieldGroupBody]
        :returns: AddFieldGroupResponse 对象，保留微信返回的业务字段。
        :rtype: AddFieldGroupResponse

        https://developer.work.weixin.qq.com/document/path/101100
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_field_group",
            json=self._checked_body(AddFieldGroupBody, fields),
            result_processor=response_parser(AddFieldGroupResponse),
        )

    async def add_fields(self, **fields: Unpack[AddFieldsBody]) -> AddFieldsResponse:
        """接口英文名：add_fields

        该接口用于添加字段。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddFieldsBody]
        :returns: AddFieldsResponse 对象，保留微信返回的业务字段。
        :rtype: AddFieldsResponse

        https://developer.work.weixin.qq.com/document/path/99904
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_fields",
            json=self._checked_body(AddFieldsBody, fields),
            result_processor=response_parser(AddFieldsResponse),
        )

    async def add_records(self, **fields: Unpack[AddRecordsBody]) -> AddRecordsResponse:
        """接口英文名：add_records

        该接口用于添加记录。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddRecordsBody]
        :returns: AddRecordsResponse 对象，保留微信返回的业务字段。
        :rtype: AddRecordsResponse

        https://developer.work.weixin.qq.com/document/path/99907
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_records",
            json=self._checked_body(AddRecordsBody, fields),
            result_processor=response_parser(AddRecordsResponse),
        )

    async def add_sheet(self, **fields: Unpack[AddSheetBody]) -> AddSheetResponse:
        """接口英文名：add_sheet

        该接口用于添加子表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddSheetBody]
        :returns: AddSheetResponse 对象，保留微信返回的业务字段。
        :rtype: AddSheetResponse

        https://developer.work.weixin.qq.com/document/path/99896
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_sheet",
            json=self._checked_body(AddSheetBody, fields),
            result_processor=response_parser(AddSheetResponse),
        )

    async def add_view(self, **fields: Unpack[AddViewBody]) -> AddViewResponse:
        """接口英文名：add_view

        该接口用于添加视图。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddViewBody]
        :returns: AddViewResponse 对象，保留微信返回的业务字段。
        :rtype: AddViewResponse

        https://developer.work.weixin.qq.com/document/path/99900
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_view",
            json=self._checked_body(AddViewBody, fields),
            result_processor=response_parser(AddViewResponse),
        )

    async def delete_field_groups(
        self, **fields: Unpack[DeleteFieldGroupsBody]
    ) -> StatusResponse:
        """接口英文名：delete_field_groups

        该接口用于删除编组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteFieldGroupsBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/101102
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_field_groups",
            json=self._checked_body(DeleteFieldGroupsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_fields(self, **fields: Unpack[DeleteFieldsBody]) -> StatusResponse:
        """接口英文名：delete_fields

        该接口用于删除字段。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteFieldsBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99905
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_fields",
            json=self._checked_body(DeleteFieldsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_records(
        self, **fields: Unpack[DeleteRecordsBody]
    ) -> StatusResponse:
        """接口英文名：delete_records

        该接口用于删除记录。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteRecordsBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99908
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_records",
            json=self._checked_body(DeleteRecordsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_sheet(self, **fields: Unpack[DeleteSheetBody]) -> StatusResponse:
        """接口英文名：delete_sheet

        该接口用于删除子表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteSheetBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99899
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_sheet",
            json=self._checked_body(DeleteSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_views(self, **fields: Unpack[DeleteViewsBody]) -> StatusResponse:
        """接口英文名：delete_views

        该接口用于删除视图。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteViewsBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99901
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_views",
            json=self._checked_body(DeleteViewsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_field_groups(
        self, **fields: Unpack[GetFieldGroupsBody]
    ) -> GetFieldGroupsResponse:
        """接口英文名：get_field_groups

        该接口用于获取编组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetFieldGroupsBody]
        :returns: GetFieldGroupsResponse 对象，保留微信返回的业务字段。
        :rtype: GetFieldGroupsResponse

        https://developer.work.weixin.qq.com/document/path/101103
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_field_groups",
            json=self._checked_body(GetFieldGroupsBody, fields),
            result_processor=response_parser(GetFieldGroupsResponse),
        )

    async def get_fields(self, **fields: Unpack[GetFieldsBody]) -> GetFieldsResponse:
        """接口英文名：get_fields

        该接口用于查询字段。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetFieldsBody]
        :returns: GetFieldsResponse 对象，保留微信返回的业务字段。
        :rtype: GetFieldsResponse

        https://developer.work.weixin.qq.com/document/path/101157
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_fields",
            json=self._checked_body(GetFieldsBody, fields),
            result_processor=response_parser(GetFieldsResponse),
        )

    async def get_records(self, **fields: Unpack[GetRecordsBody]) -> GetRecordsResponse:
        """接口英文名：get_records

        该接口用于查询记录。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetRecordsBody]
        :returns: GetRecordsResponse 对象，保留微信返回的业务字段。
        :rtype: GetRecordsResponse

        https://developer.work.weixin.qq.com/document/path/101158
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_records",
            json=self._checked_body(GetRecordsBody, fields),
            result_processor=response_parser(GetRecordsResponse),
        )

    async def get_sheet(self, **fields: Unpack[GetSheetBody]) -> GetSheetResponse:
        """接口英文名：get_sheet

        该接口用于查询子表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetSheetBody]
        :returns: GetSheetResponse 对象，保留微信返回的业务字段。
        :rtype: GetSheetResponse

        https://developer.work.weixin.qq.com/document/path/101154
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_sheet",
            json=self._checked_body(GetSheetBody, fields),
            result_processor=response_parser(GetSheetResponse),
        )

    async def get_views(self, **fields: Unpack[GetViewsBody]) -> GetViewsResponse:
        """接口英文名：get_views

        该接口用于查询视图。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetViewsBody]
        :returns: GetViewsResponse 对象，保留微信返回的业务字段。
        :rtype: GetViewsResponse

        https://developer.work.weixin.qq.com/document/path/101155
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_views",
            json=self._checked_body(GetViewsBody, fields),
            result_processor=response_parser(GetViewsResponse),
        )

    async def update_field_group(
        self, **fields: Unpack[UpdateFieldGroupBody]
    ) -> UpdateFieldGroupResponse:
        """接口英文名：update_field_group

        该接口用于更新编组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateFieldGroupBody]
        :returns: UpdateFieldGroupResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateFieldGroupResponse

        https://developer.work.weixin.qq.com/document/path/101101
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_field_group",
            json=self._checked_body(UpdateFieldGroupBody, fields),
            result_processor=response_parser(UpdateFieldGroupResponse),
        )

    async def update_fields(
        self, **fields: Unpack[UpdateFieldsBody]
    ) -> UpdateFieldsResponse:
        """接口英文名：update_fields

        该接口用于更新字段。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateFieldsBody]
        :returns: UpdateFieldsResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateFieldsResponse

        https://developer.work.weixin.qq.com/document/path/99906
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_fields",
            json=self._checked_body(UpdateFieldsBody, fields),
            result_processor=response_parser(UpdateFieldsResponse),
        )

    async def update_records(
        self, **fields: Unpack[UpdateRecordsBody]
    ) -> UpdateRecordsResponse:
        """接口英文名：update_records

        该接口用于更新记录。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateRecordsBody]
        :returns: UpdateRecordsResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateRecordsResponse

        https://developer.work.weixin.qq.com/document/path/99909
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_records",
            json=self._checked_body(UpdateRecordsBody, fields),
            result_processor=response_parser(UpdateRecordsResponse),
        )

    async def update_sheet(self, **fields: Unpack[UpdateSheetBody]) -> StatusResponse:
        """接口英文名：update_sheet

        该接口用于更新子表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateSheetBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99898
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_sheet",
            json=self._checked_body(UpdateSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_view(self, **fields: Unpack[UpdateViewBody]) -> UpdateViewResponse:
        """接口英文名：update_view

        该接口用于更新视图。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateViewBody]
        :returns: UpdateViewResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateViewResponse

        https://developer.work.weixin.qq.com/document/path/99902
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_view",
            json=self._checked_body(UpdateViewBody, fields),
            result_processor=response_parser(UpdateViewResponse),
        )

    async def webhook(self, *, key: str, **fields: JSONValue) -> WebhookResponse:
        """接口英文名：webhook

        该接口用于通过 Webhook 添加或更新智能表格记录。

        :type key: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: WebhookResponse 对象，保留微信返回的业务字段。
        :rtype: WebhookResponse

        https://developer.work.weixin.qq.com/document/path/101240
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/webhook",
            params={"key": key},
            json=fields,
            credential=None,
            result_processor=response_parser(WebhookResponse),
        )


SmartsheetAPI = SmartSheetAPI
