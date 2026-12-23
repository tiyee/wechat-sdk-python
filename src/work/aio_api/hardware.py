# Generated from src/work/api/hardware.py by tools/generate_aio_api.py.
"""企业微信硬件接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.hardware import (
    GetDeviceFeatureBody,
    GetDeviceFeatureResponse,
    GetHardwareCheckInDataBody,
    GetHardwareCheckInDataResponse,
)
from . import WorkAPI


class HardwareAPI(WorkAPI):
    """企业微信硬件接口."""

    async def get_device_feature(
        self, **fields: Unpack[GetDeviceFeatureBody]
    ) -> GetDeviceFeatureResponse:
        """接口英文名：get_device_feature.

        该接口用于获取设备自定义参数。

        Args:
            **fields (Unpack[GetDeviceFeatureBody]): GetDeviceFeatureBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                device_sn: 设备序列号。

        Returns:
            GetDeviceFeatureResponse: 包含 device_feature。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92739
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/hardware/get_device_feature",
            json=wire_body(GetDeviceFeatureBody, fields),
            credential="provider",
            result_processor=response_parser(GetDeviceFeatureResponse),
        )

    async def get_hardware_check_in_data(
        self, **fields: Unpack[GetHardwareCheckInDataBody]
    ) -> GetHardwareCheckInDataResponse:
        """接口英文名：get_hardware_checkin_data.

        该接口用于获取设备打卡数据。

        代开发应用暂不支持此接口。

        Args:
            **fields (Unpack[GetHardwareCheckInDataBody]): GetHardwareCheckInDataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。Unix时间戳，当filter_type为1时，表示打卡的开始时间；当filter_type为2时，
                    表示设备上传记录的开始时间，协议字段 starttime。
                end_time: 必填。Unix时间戳，当filter_type为1时，表示打卡的结束时间；当filter_type为2时，
                    表示设备上传记录的结束时间，协议字段 endtime。
                user_id_list: 必填。需要获取打卡记录的用户列表，协议字段 useridlist。
                filter_type: 过滤类型，1表示按打卡时间过滤，2表示按设备上传打卡记录的时间过滤，默认值是1。

        Returns:
            GetHardwareCheckInDataResponse: 包含 check_in_data。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94126
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/hardware/get_hardware_checkin_data",
            json=self._checked_body(GetHardwareCheckInDataBody, fields),
            unsupported=("customized",),
            result_processor=response_parser(GetHardwareCheckInDataResponse),
        )

    get_hardware_checkin_data = get_hardware_check_in_data
