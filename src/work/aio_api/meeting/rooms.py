# Generated from src/work/api/meeting/rooms.py by tools/generate_aio_api.py.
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

    async def book(self, **fields: Unpack[BookBody]) -> BookResponse:
        """接口英文名：book.

        该接口用于预定Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[BookBody]): BookBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                meeting_room_id_list: 必填。Rooms会议室 ID 列表。
                subject_visible: 是否显示会议主题。

        Returns:
            BookResponse: 包含 meeting_room_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
        """接口英文名：call.

        该接口用于呼叫Rooms会议室。

        meeting_room_id 和 mra_address 必须且只能提供一项。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[CallBody]): CallBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                meeting_room_id: Rooms会议室 ID，与 mra_address 二选一。
                mra_address: 硬件会议终端地址，与 meeting_room_id 二选一。须含 protocol、dial_string。

        Returns:
            CallResponse: 包含 invite_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98804
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/call",
            json=self._checked_body(
                CallBody, fields, one_of=("meeting_room_id", "mra_address")
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CallResponse),
        )

    async def cancel_call(self, **fields: Unpack[CancelCallBody]) -> StatusResponse:
        """接口英文名：cancel_call.

        该接口用于取消呼叫Rooms会议室。

        meeting_room_id 和 mra_address 必须且只能提供一项。

        Args:
            **fields (Unpack[CancelCallBody]): CancelCallBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                invite_id: 必填。呼叫 ID。
                meeting_room_id: Rooms会议室 ID，与 mra_address 二选一。
                mra_address: 硬件会议终端地址，与 meeting_room_id 二选一。须含 protocol、dial_string。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98805
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/cancel_call",
            json=self._checked_body(
                CancelCallBody, fields, one_of=("meeting_room_id", "mra_address")
            ),
            result_processor=response_parser(StatusResponse),
        )

    async def get_config(self, **fields: Unpack[GetConfigBody]) -> GetConfigResponse:
        """接口英文名：get_config.

        该接口用于获取Rooms会议室配置项。

        Args:
            **fields (Unpack[GetConfigBody]): GetConfigBody 定义的关键字参数。
                meeting_room_id: 必填。Rooms会议室 ID。

        Returns:
            GetConfigResponse: 包含 meeting_settings、record_settings。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98802
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/get_config",
            json=self._checked_body(GetConfigBody, fields),
            result_processor=response_parser(GetConfigResponse),
        )

    async def get_info(self, **fields: Unpack[GetInfoBody]) -> GetInfoResponse:
        """接口英文名：get_info.

        该接口用于获取Rooms会议室详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetInfoBody]): GetInfoBody 定义的关键字参数。
                meeting_room_id: 必填。Rooms会议室 ID。

        Returns:
            GetInfoResponse: 包含 basic_info、account_info、hardware_info、pmi_info 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
        """接口英文名：get_inventory.

        该接口用于获取Rooms会议室资源。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            GetInventoryResponse: 包含 normal_count、special_count、normal_used_count、special_used_count 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98809
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/get_inventory",
            json=validate_json_object(fields),
            result_processor=response_parser(GetInventoryResponse),
        )

    async def get_response_status(
        self, **fields: Unpack[GetResponseStatusBody]
    ) -> GetResponseStatusResponse:
        """接口英文名：get_response_status.

        该接口用于获取Rooms会议室应答状态。

        meeting_room_id 和 mra_address 必须且只能提供一项。

        Args:
            **fields (Unpack[GetResponseStatusBody]): GetResponseStatusBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                meeting_room_id: Rooms会议室 ID，与 mra_address 二选一。
                mra_address: 硬件会议终端地址，与 meeting_room_id 二选一。须含 protocol、dial_string。

        Returns:
            GetResponseStatusResponse: 包含 status、response_time。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98806
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/get_response_status",
            json=self._checked_body(
                GetResponseStatusBody, fields, one_of=("meeting_room_id", "mra_address")
            ),
            result_processor=response_parser(GetResponseStatusResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取Rooms会议室列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListBody]): ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_name: Rooms会议室名称（支持模糊匹配查找）。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，从1开始，最大50，默认20。

        Returns:
            ListResponse: 包含 has_more、next_cursor、meeting_room_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
        """接口英文名：list_controllers.

        该接口用于获取控制器列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListControllersBody]): ListControllersBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                controller_name: 需要获取的控制器名称（支持模糊匹配查找）。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，从1开始，最大50，默认20。

        Returns:
            ListControllersResponse: 包含 has_more、next_cursor、controller_info_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
        """接口英文名：list_devices.

        该接口用于获取设备列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListDevicesBody]): ListDevicesBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_name: Rooms会议室名称（支持模糊匹配查找）。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，从1开始，最大50，默认20。

        Returns:
            ListDevicesResponse: 包含 has_more、next_cursor、device_info_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
        """接口英文名：list_meetings.

        该接口用于获取Rooms会议室下的会议列表。

        meeting_room_id 和 rooms_id 必须且只能提供一项。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListMeetingsBody]): ListMeetingsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_id: Rooms会议室 ID，与rooms_id二者填其一。
                rooms_id: rooms 设备 rooms_id。与meeting_room_id二者填其一。
                start_time: Unix 时间戳。查询起始时间，时间区间不超过90天。
                end_time: Unix 时间戳。查询结束时间，时间区间不超过90天。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，默认20条，最大20条。

        Returns:
            ListMeetingsResponse: 包含 has_more、next_cursor、meeting_info_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98796
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/list_meetings",
            json=wire_body(
                ListMeetingsBody, fields, one_of=("meeting_room_id", "rooms_id")
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListMeetingsResponse),
        )

    async def release(self, **fields: Unpack[ReleaseBody]) -> StatusResponse:
        """接口英文名：release.

        该接口用于释放Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ReleaseBody]): ReleaseBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                meeting_room_id_list: 必填。Rooms会议室 ID 列表。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98792
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/rooms/release",
            json=self._checked_body(ReleaseBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
