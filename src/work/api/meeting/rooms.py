"""企业微信会议室接口."""

from typing_extensions import Unpack

from ....core.models import JSONValue, StatusResponse, validate_json_object
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.meeting.rooms import (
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
from .. import WorkAPI


class RoomsAPI(WorkAPI):
    """企业微信会议室接口."""

    def book(self, **fields: Unpack[BookBody]) -> BookResponse:
        """接口英文名：book.

        该接口用于预定Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[BookBody]): 必填参数为 meeting_id、meeting_room_id_list。按 BookBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BookResponse: 包含 meeting_room_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98791
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/book",
            json=self._checked_body(BookBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BookResponse),
        )

    def call(self, **fields: Unpack[CallBody]) -> CallResponse:
        """接口英文名：call.

        该接口用于呼叫Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[CallBody]): 必填参数为 meeting_id。按 CallBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CallResponse: 包含 invite_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98804
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/call",
            json=self._checked_body(CallBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CallResponse),
        )

    def cancel_call(self, **fields: Unpack[CancelCallBody]) -> StatusResponse:
        """接口英文名：cancel_call.

        该接口用于取消呼叫Rooms会议室。

        Args:
            **fields (Unpack[CancelCallBody]): 必填参数为 meeting_id、invite_id。按 CancelCallBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98805
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/cancel_call",
            json=self._checked_body(CancelCallBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_config(self, **fields: Unpack[GetConfigBody]) -> GetConfigResponse:
        """接口英文名：get_config.

        该接口用于获取Rooms会议室配置项。

        Args:
            **fields (Unpack[GetConfigBody]): 必填参数为 meeting_room_id。按 GetConfigBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetConfigResponse: 包含 meeting_settings、record_settings。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98802
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/get_config",
            json=self._checked_body(GetConfigBody, fields),
            result_processor=response_parser(GetConfigResponse),
        )

    def get_info(self, **fields: Unpack[GetInfoBody]) -> GetInfoResponse:
        """接口英文名：get_info.

        该接口用于获取Rooms会议室详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetInfoBody]): 必填参数为 meeting_room_id。按 GetInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetInfoResponse: 包含 basic_info、account_info、hardware_info、pmi_info 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98793
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/get_info",
            json=self._checked_body(GetInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetInfoResponse),
        )

    def get_inventory(self, **fields: JSONValue) -> GetInventoryResponse:
        """接口英文名：get_inventory.

        该接口用于获取Rooms会议室资源。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            GetInventoryResponse: 包含 normal_count、special_count、normal_used_count、special_used_count 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98809
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/get_inventory",
            json=validate_json_object(fields),
            result_processor=response_parser(GetInventoryResponse),
        )

    def get_response_status(
        self, **fields: Unpack[GetResponseStatusBody]
    ) -> GetResponseStatusResponse:
        """接口英文名：get_response_status.

        该接口用于获取Rooms会议室应答状态。

        Args:
            **fields (Unpack[GetResponseStatusBody]): 必填参数为 meeting_id。按 GetResponseStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponseStatusResponse: 包含 status、response_time。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98806
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/get_response_status",
            json=self._checked_body(GetResponseStatusBody, fields),
            result_processor=response_parser(GetResponseStatusResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取Rooms会议室列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListBody]): 按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 has_more、next_cursor、meeting_room_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98795
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/list",
            json=wire_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    def list_controllers(
        self, **fields: Unpack[ListControllersBody]
    ) -> ListControllersResponse:
        """接口英文名：list_controllers.

        该接口用于获取控制器列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListControllersBody]): 按 ListControllersBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListControllersResponse: 包含 has_more、next_cursor、controller_info_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98799
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/list_controllers",
            json=wire_body(ListControllersBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListControllersResponse),
        )

    def list_devices(self, **fields: Unpack[ListDevicesBody]) -> ListDevicesResponse:
        """接口英文名：list_devices.

        该接口用于获取设备列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListDevicesBody]): 按 ListDevicesBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListDevicesResponse: 包含 has_more、next_cursor、device_info_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98798
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/list_devices",
            json=wire_body(ListDevicesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListDevicesResponse),
        )

    def list_meetings(self, **fields: Unpack[ListMeetingsBody]) -> ListMeetingsResponse:
        """接口英文名：list_meetings.

        该接口用于获取Rooms会议室下的会议列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListMeetingsBody]): 按 ListMeetingsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListMeetingsResponse: 包含 has_more、next_cursor、meeting_info_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98796
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/list_meetings",
            json=wire_body(ListMeetingsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListMeetingsResponse),
        )

    def release(self, **fields: Unpack[ReleaseBody]) -> StatusResponse:
        """接口英文名：release.

        该接口用于释放Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ReleaseBody]): 必填参数为 meeting_id、meeting_room_id_list。按 ReleaseBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98792
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/release",
            json=self._checked_body(ReleaseBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
