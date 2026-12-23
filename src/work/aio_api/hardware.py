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
            **fields (Unpack[GetDeviceFeatureBody]): 按 GetDeviceFeatureBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetDeviceFeatureResponse: 包含 device_feature。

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
            **fields (Unpack[GetHardwareCheckInDataBody]): 必填参数为 start_time、end_time、user_id_list。按 GetHardwareCheckInDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetHardwareCheckInDataResponse: 包含 check_in_data。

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
