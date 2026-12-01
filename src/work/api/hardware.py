from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.hardware import (
    GetDeviceFeatureBody,
    GetDeviceFeatureResponse,
    GetHardwareCheckinDataBody,
    GetHardwareCheckinDataResponse,
)


class HardwareAPI(WorkAPI):
    def get_device_feature(
        self, **fields: Unpack[GetDeviceFeatureBody]
    ) -> GetDeviceFeatureResponse:
        """接口英文名：get_device_feature

        该接口用于获取设备自定义参数。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetDeviceFeatureBody]
        :returns: GetDeviceFeatureResponse 对象，保留微信返回的业务字段。
        :rtype: GetDeviceFeatureResponse

        https://developer.work.weixin.qq.com/document/path/92739
        """
        return self._request(
            "POST",
            "/cgi-bin/hardware/get_device_feature",
            json=wire_body(GetDeviceFeatureBody, fields),
            credential="provider",
            result_processor=response_parser(GetDeviceFeatureResponse),
        )

    def get_hardware_check_in_data(
        self, **fields: Unpack[GetHardwareCheckinDataBody]
    ) -> GetHardwareCheckinDataResponse:
        """接口英文名：get_hardware_checkin_data

        该接口用于获取设备打卡数据。

        代开发应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetHardwareCheckinDataBody]
        :returns: GetHardwareCheckinDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetHardwareCheckinDataResponse

        https://developer.work.weixin.qq.com/document/path/94126
        """
        return self._request(
            "POST",
            "/cgi-bin/hardware/get_hardware_checkin_data",
            json=self._checked_body(GetHardwareCheckinDataBody, fields),
            unsupported=("customized",),
            result_processor=response_parser(GetHardwareCheckinDataResponse),
        )

    get_hardware_checkin_data = get_hardware_check_in_data
