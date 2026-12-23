# Generated from src/work/api/open_hw/device.py by tools/generate_aio_api.py.
"""企业微信硬件开放平台设备接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.open_hw.device import (
    GenIdDynamicQrCodeBody,
    GenIdDynamicQrCodeResponse,
    GenLoginQrCodeBody,
    GenLoginQrCodeResponse,
    GetDeviceDetailBody,
    GetDeviceDetailResponse,
    GetPrinterJobDownloadUrlBody,
    GetPrinterJobDownloadUrlResponse,
    GetPrinterJobListBody,
    GetPrinterJobListResponse,
    GetUserInfoByIdsBody,
    GetUserInfoByIdsResponse,
    GetUserInfoByPageBody,
    GetUserInfoByPageResponse,
    PushScanFileBody,
    ReportAccessDataBody,
    ReportAccessDataResponse,
    ReportBioInfoResultBody,
    ReportCheckInDataBody,
    ReportCheckInDataResponse,
    ReportDeviceStatusBody,
    ReportFirmwareUpgradeResultBody,
    ReportPrinterJobStatusBody,
    ReportPrinterStatusBody,
    ReportRemoteOpenResultBody,
    ReportTemperatureDataBody,
    ReportTemperatureDataResponse,
    SetPrinterJobTransResultBody,
)
from .. import WorkAPI


class DeviceAPI(WorkAPI):
    """企业微信硬件开放平台设备接口."""

    async def gen_id_dynamic_qr_code(
        self, **fields: Unpack[GenIdDynamicQrCodeBody]
    ) -> GenIdDynamicQrCodeResponse:
        """接口英文名：gen_id_dynamic_qrcode.

        该接口用于获取设备身份识别二维码。

        Args:
            **fields (Unpack[GenIdDynamicQrCodeBody]): 按 GenIdDynamicQrCodeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GenIdDynamicQrCodeResponse: 包含 qr_code_content、expires_in。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98024
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/gen_id_dynamic_qrcode",
            json=wire_body(GenIdDynamicQrCodeBody, fields),
            credential="model",
            result_processor=response_parser(GenIdDynamicQrCodeResponse),
        )

    async def gen_login_qr_code(
        self, **fields: Unpack[GenLoginQrCodeBody]
    ) -> GenLoginQrCodeResponse:
        """接口英文名：gen_login_qrcode.

        该接口用于获取设备管理二维码。

        Args:
            **fields (Unpack[GenLoginQrCodeBody]): 按 GenLoginQrCodeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GenLoginQrCodeResponse: 包含 qr_code_content、expires_in。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98023
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/gen_login_qrcode",
            json=wire_body(GenLoginQrCodeBody, fields),
            credential="device",
            result_processor=response_parser(GenLoginQrCodeResponse),
        )

    async def get_device_detail(
        self, **fields: Unpack[GetDeviceDetailBody]
    ) -> GetDeviceDetailResponse:
        """接口英文名：get_device_detail.

        该接口用于获取设备详情。

        Args:
            **fields (Unpack[GetDeviceDetailBody]): 必填参数为 device_sn。按 GetDeviceDetailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetDeviceDetailResponse: 包含 device_detail。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95982
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/get_device_detail",
            json=self._checked_body(GetDeviceDetailBody, fields),
            credential="model",
            result_processor=response_parser(GetDeviceDetailResponse),
        )

    async def get_printer_job_download_url(
        self, **fields: Unpack[GetPrinterJobDownloadUrlBody]
    ) -> GetPrinterJobDownloadUrlResponse:
        """接口英文名：get_printer_job_download_url.

        该接口用于获取打印文件。

        Args:
            **fields (Unpack[GetPrinterJobDownloadUrlBody]): 必填参数为 job_id。按 GetPrinterJobDownloadUrlBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetPrinterJobDownloadUrlResponse: 包含 download_url、encoding_aes_key。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96408
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/get_printer_job_download_url",
            json=self._checked_body(GetPrinterJobDownloadUrlBody, fields),
            credential="device",
            result_processor=self._downloads(
                response_parser(GetPrinterJobDownloadUrlResponse), "download_url"
            ),
        )

    async def get_printer_job_list(
        self, **fields: Unpack[GetPrinterJobListBody]
    ) -> GetPrinterJobListResponse:
        """接口英文名：get_printer_job_list.

        该接口用于获取打印任务列表。

        Args:
            **fields (Unpack[GetPrinterJobListBody]): 必填参数为 open_user_id。按 GetPrinterJobListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetPrinterJobListResponse: 包含 printer_job_list、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96407
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/get_printer_job_list",
            json=self._checked_body(GetPrinterJobListBody, fields),
            credential="device",
            result_processor=response_parser(GetPrinterJobListResponse),
        )

    async def get_user_info_by_ids(
        self, **fields: Unpack[GetUserInfoByIdsBody]
    ) -> GetUserInfoByIdsResponse:
        """接口英文名：get_userinfo_by_ids.

        该接口用于获取设备中指定成员的信息。

        Args:
            **fields (Unpack[GetUserInfoByIdsBody]): 必填参数为 user_item。按 GetUserInfoByIdsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserInfoByIdsResponse: 包含 user_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96037
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/get_userinfo_by_ids",
            json=self._checked_body(GetUserInfoByIdsBody, fields),
            credential="device",
            result_processor=response_parser(GetUserInfoByIdsResponse),
        )

    async def get_user_info_by_page(
        self, **fields: Unpack[GetUserInfoByPageBody]
    ) -> GetUserInfoByPageResponse:
        """接口英文名：get_userinfo_by_page.

        该接口用于全量获取设备成员列表。

        Args:
            **fields (Unpack[GetUserInfoByPageBody]): 按 GetUserInfoByPageBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserInfoByPageResponse: 包含 next_cursor、perm_version、user_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95984
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/get_userinfo_by_page",
            json=wire_body(GetUserInfoByPageBody, fields),
            credential="device",
            result_processor=response_parser(GetUserInfoByPageResponse),
        )

    async def push_scan_file(
        self, **fields: Unpack[PushScanFileBody]
    ) -> StatusResponse:
        """接口英文名：push_scan_file.

        该接口用于上传扫描文件。

        Args:
            **fields (Unpack[PushScanFileBody]): 必填参数为 open_user_id、file_name、auth_code。按 PushScanFileBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96410
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/push_scan_file",
            json=self._checked_body(PushScanFileBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    async def report_access_data(
        self, **fields: Unpack[ReportAccessDataBody]
    ) -> ReportAccessDataResponse:
        """接口英文名：report_access_data.

        该接口用于上报门禁通行记录。

        Args:
            **fields (Unpack[ReportAccessDataBody]): 必填参数为 access_data。按 ReportAccessDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ReportAccessDataResponse: 包含 fail_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95997
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/report_access_data",
            json=self._checked_body(ReportAccessDataBody, fields),
            credential="device",
            result_processor=response_parser(ReportAccessDataResponse),
        )

    async def report_bio_info_result(
        self, **fields: Unpack[ReportBioInfoResultBody]
    ) -> StatusResponse:
        """接口英文名：report_bio_info_result.

        该接口用于上报成员识别信息变化结果。

        Args:
            **fields (Unpack[ReportBioInfoResultBody]): 必填参数为 err_code。按 ReportBioInfoResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96000
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/report_bio_info_result",
            json=self._checked_body(ReportBioInfoResultBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    async def report_check_in_data(
        self, **fields: Unpack[ReportCheckInDataBody]
    ) -> ReportCheckInDataResponse:
        """接口英文名：report_checkin_data.

        该接口用于上报考勤打卡记录。

        Args:
            **fields (Unpack[ReportCheckInDataBody]): 必填参数为 check_in_data。按 ReportCheckInDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ReportCheckInDataResponse: 包含 fail_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95985
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/report_checkin_data",
            json=self._checked_body(ReportCheckInDataBody, fields),
            credential="device",
            result_processor=response_parser(ReportCheckInDataResponse),
        )

    async def report_device_status(
        self, **fields: Unpack[ReportDeviceStatusBody]
    ) -> StatusResponse:
        """接口英文名：report_device_status.

        该接口用于更新设备状态。

        Args:
            **fields (Unpack[ReportDeviceStatusBody]): 必填参数为 online_status、cur_version。按 ReportDeviceStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95983
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/report_device_status",
            json=self._checked_body(ReportDeviceStatusBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    async def report_firmware_upgrade_result(
        self, **fields: Unpack[ReportFirmwareUpgradeResultBody]
    ) -> StatusResponse:
        """接口英文名：report_firmware_upgrade_result.

        该接口用于上报设备固件升级结果。

        Args:
            **fields (Unpack[ReportFirmwareUpgradeResultBody]): 必填参数为 oper_id、cur_version、err_code。按 ReportFirmwareUpgradeResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95999
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/report_firmware_upgrade_result",
            json=self._checked_body(ReportFirmwareUpgradeResultBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    async def report_printer_job_status(
        self, **fields: Unpack[ReportPrinterJobStatusBody]
    ) -> StatusResponse:
        """接口英文名：report_printer_job_status.

        该接口用于上报打印任务状态。

        Args:
            **fields (Unpack[ReportPrinterJobStatusBody]): 必填参数为 job_id、status。按 ReportPrinterJobStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96409
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/report_printer_job_status",
            json=self._checked_body(
                ReportPrinterJobStatusBody,
                fields,
                required=("err_code", "err_msg") if fields.get("status") == 1 else (),
            ),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    async def report_printer_status(
        self, **fields: Unpack[ReportPrinterStatusBody]
    ) -> StatusResponse:
        """接口英文名：report_printer_status.

        该接口用于上报打印机状态变更。

        Args:
            **fields (Unpack[ReportPrinterStatusBody]): 必填参数为 status。按 ReportPrinterStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96411
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/report_printer_status",
            json=self._checked_body(ReportPrinterStatusBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    async def report_remote_open_result(
        self, **fields: Unpack[ReportRemoteOpenResultBody]
    ) -> StatusResponse:
        """接口英文名：report_remote_open_result.

        该接口用于上报远程开门结果。

        Args:
            **fields (Unpack[ReportRemoteOpenResultBody]): 必填参数为 oper_id、type、err_code。按 ReportRemoteOpenResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96048
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/report_remote_open_result",
            json=self._checked_body(ReportRemoteOpenResultBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    async def report_temperature_data(
        self, **fields: Unpack[ReportTemperatureDataBody]
    ) -> ReportTemperatureDataResponse:
        """接口英文名：report_temperature_data.

        该接口用于上报体温检测记录。

        Args:
            **fields (Unpack[ReportTemperatureDataBody]): 必填参数为 temperature_data。按 ReportTemperatureDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ReportTemperatureDataResponse: 包含 fail_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95986
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/report_temperature_data",
            json=self._checked_body(ReportTemperatureDataBody, fields),
            credential="device",
            result_processor=response_parser(ReportTemperatureDataResponse),
        )

    async def set_printer_job_trans_result(
        self, **fields: Unpack[SetPrinterJobTransResultBody]
    ) -> StatusResponse:
        """接口英文名：set_printer_job_trans_result.

        该接口用于返回转码后的打印文件。

        Args:
            **fields (Unpack[SetPrinterJobTransResultBody]): 必填参数为 job_id、setting_version、page_size。按 SetPrinterJobTransResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96412
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/device/set_printer_job_trans_result",
            json=self._checked_body(
                SetPrinterJobTransResultBody,
                fields,
                required=("page",) if fields.get("type") == 1 else (),
            ),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    gen_id_dynamic_qrcode = gen_id_dynamic_qr_code
    gen_login_qrcode = gen_login_qr_code
    get_userinfo_by_ids = get_user_info_by_ids
    get_userinfo_by_page = get_user_info_by_page
    report_checkin_data = report_check_in_data
