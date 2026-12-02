# Generated from src/work/api/meeting/rooms.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.rooms import (
    BookBody,
    BookResponse,
    CallBody,
    CallResponse,
    CancelCallBody,
    GetConfigBody,
    GetConfigResponse,
    GetInfoBody,
    GetInfoResponse,
    GetInventoryResponse,
    GetResponseStatusBody,
    GetResponseStatusResponse,
    ListBody,
    ListControllersBody,
    ListControllersResponse,
    ListDevicesBody,
    ListDevicesResponse,
    ListMeetingsBody,
    ListMeetingsResponse,
    ListResponse,
    ReleaseBody,
)


class RoomsAPI(WorkAPI):
    async def book(self, **fields: Unpack[BookBody]) -> BookResponse:
        """接口英文名：book

        该接口用于预定Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BookBody]
        :returns: BookResponse 对象，保留微信返回的业务字段。
        :rtype: BookResponse

        https://developer.work.weixin.qq.com/document/path/98791
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/book",
            json=self._checked_body(BookBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BookResponse),
        )

    async def call(self, **fields: Unpack[CallBody]) -> CallResponse:
        """接口英文名：call

        该接口用于呼叫Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CallBody]
        :returns: CallResponse 对象，保留微信返回的业务字段。
        :rtype: CallResponse

        https://developer.work.weixin.qq.com/document/path/98804
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/call",
            json=self._checked_body(CallBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CallResponse),
        )

    async def cancel_call(self, **fields: Unpack[CancelCallBody]) -> StatusResponse:
        """接口英文名：cancel_call

        该接口用于取消呼叫Rooms会议室。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelCallBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98805
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/cancel_call",
            json=self._checked_body(CancelCallBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_config(self, **fields: Unpack[GetConfigBody]) -> GetConfigResponse:
        """接口英文名：get_config

        该接口用于获取Rooms会议室配置项。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetConfigBody]
        :returns: GetConfigResponse 对象，保留微信返回的业务字段。
        :rtype: GetConfigResponse

        https://developer.work.weixin.qq.com/document/path/98802
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/get_config",
            json=self._checked_body(GetConfigBody, fields),
            result_processor=response_parser(GetConfigResponse),
        )

    async def get_info(self, **fields: Unpack[GetInfoBody]) -> GetInfoResponse:
        """接口英文名：get_info

        该接口用于获取Rooms会议室详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetInfoBody]
        :returns: GetInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetInfoResponse

        https://developer.work.weixin.qq.com/document/path/98793
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/get_info",
            json=self._checked_body(GetInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetInfoResponse),
        )

    async def get_inventory(self, **fields: JSONValue) -> GetInventoryResponse:
        """接口英文名：get_inventory

        该接口用于获取Rooms会议室资源。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: GetInventoryResponse 对象，保留微信返回的业务字段。
        :rtype: GetInventoryResponse

        https://developer.work.weixin.qq.com/document/path/98809
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/get_inventory",
            json=fields,
            result_processor=response_parser(GetInventoryResponse),
        )

    async def get_response_status(
        self, **fields: Unpack[GetResponseStatusBody]
    ) -> GetResponseStatusResponse:
        """接口英文名：get_response_status

        该接口用于获取Rooms会议室应答状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetResponseStatusBody]
        :returns: GetResponseStatusResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponseStatusResponse

        https://developer.work.weixin.qq.com/document/path/98806
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/get_response_status",
            json=self._checked_body(GetResponseStatusBody, fields),
            result_processor=response_parser(GetResponseStatusResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取Rooms会议室列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/98795
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/list",
            json=wire_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    async def list_controllers(
        self, **fields: Unpack[ListControllersBody]
    ) -> ListControllersResponse:
        """接口英文名：list_controllers

        该接口用于获取控制器列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListControllersBody]
        :returns: ListControllersResponse 对象，保留微信返回的业务字段。
        :rtype: ListControllersResponse

        https://developer.work.weixin.qq.com/document/path/98799
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/list_controllers",
            json=wire_body(ListControllersBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListControllersResponse),
        )

    async def list_devices(
        self, **fields: Unpack[ListDevicesBody]
    ) -> ListDevicesResponse:
        """接口英文名：list_devices

        该接口用于获取设备列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListDevicesBody]
        :returns: ListDevicesResponse 对象，保留微信返回的业务字段。
        :rtype: ListDevicesResponse

        https://developer.work.weixin.qq.com/document/path/98798
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/list_devices",
            json=wire_body(ListDevicesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListDevicesResponse),
        )

    async def list_meetings(
        self, **fields: Unpack[ListMeetingsBody]
    ) -> ListMeetingsResponse:
        """接口英文名：list_meetings

        该接口用于获取Rooms会议室下的会议列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListMeetingsBody]
        :returns: ListMeetingsResponse 对象，保留微信返回的业务字段。
        :rtype: ListMeetingsResponse

        https://developer.work.weixin.qq.com/document/path/98796
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/list_meetings",
            json=wire_body(ListMeetingsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListMeetingsResponse),
        )

    async def release(self, **fields: Unpack[ReleaseBody]) -> StatusResponse:
        """接口英文名：release

        该接口用于释放Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ReleaseBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98792
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/release",
            json=self._checked_body(ReleaseBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
