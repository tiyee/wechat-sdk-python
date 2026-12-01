from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GenIdDynamicQrCodeBody(TypedDict, total=False):
    """获取设备身份识别二维码的 JSON 业务字段。"""

    device_sn: str
    state: str


class GenIdDynamicQrCodeResponse(StatusResponse):
    """获取设备身份识别二维码的返回字段。"""

    qr_code_content: Optional[str] = Field(
        None, alias="qrcode_content", description="设备动态身份识别二维码url"
    )
    expires_in: Optional[int] = Field(
        None, description="二维码有效时间，这里固定5min 300s ，5min后动态二维码过期"
    )


class GenLoginQrCodeBody(TypedDict, total=False):
    """获取设备管理二维码的 JSON 业务字段。"""

    state: str
    type: int


class GenLoginQrCodeResponse(StatusResponse):
    """获取设备管理二维码的返回字段。"""

    qr_code_content: Optional[str] = Field(
        None, alias="qrcode_content", description="静态设备管理二维码url"
    )
    expires_in: Optional[int] = Field(
        None, description="动态设备管理二维码的有效期，单位为秒"
    )


class GetDeviceDetailBody(TypedDict, total=False):
    """获取设备详情的 JSON 业务字段。"""

    device_sn: Required[str]


class GetDeviceDetailResponse(StatusResponse):
    """获取设备详情的返回字段。"""

    device_detail: JSONValue = Field(None, description="device_detail")


class GetPrinterJobDownloadUrlBody(TypedDict, total=False):
    """获取打印文件的 JSON 业务字段。"""

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class GetPrinterJobDownloadUrlResponse(StatusResponse):
    """获取打印文件的返回字段。"""

    download_url: JSONValue = Field(None, description="下载链接")
    encoding_aes_key: JSONValue = Field(
        None, alias="encoding_aeskey", description="Base64编码后的加密密钥"
    )


class GetPrinterJobListBody(TypedDict, total=False):
    """获取打印任务列表的 JSON 业务字段。"""

    open_user_id: Required[Annotated[JSONValue, Field(alias="open_userid")]]
    status: int
    cursor: JSONValue
    limit: int
    begin_time: int
    end_time: int
    job_id_list: Annotated[list[JSONValue], Field(alias="jobid_list")]


class GetPrinterJobListResponse(StatusResponse):
    """获取打印任务列表的返回字段。"""

    printer_job_list: JSONValue = Field(None, description="打印任务列表")
    next_cursor: JSONValue = Field(
        None, description="请求偏移量，当没有next_cursor时表示列表已拉完"
    )


class GetUserInfoByIdsBody(TypedDict, total=False):
    """获取设备中指定成员的信息的 JSON 业务字段。"""

    user_item: Required[list[JSONValue]]


class GetUserInfoByIdsResponse(StatusResponse):
    """获取设备中指定成员的信息的返回字段。"""

    user_info: JSONValue = Field(None, alias="userinfo", description="userinfo")


class GetUserInfoByPageBody(TypedDict, total=False):
    """全量获取设备成员列表的 JSON 业务字段。"""

    cursor: str
    limit: int
    only_perm_version: bool


class GetUserInfoByPageResponse(StatusResponse):
    """全量获取设备成员列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页",
    )
    perm_version: JSONValue = Field(None, description="当前云端通讯录版本号")
    user_info: JSONValue = Field(None, alias="userinfo", description="userinfo")


class PushScanFileBody(TypedDict, total=False):
    """上传扫描文件的 JSON 业务字段。"""

    open_user_id: Required[Annotated[str, Field(alias="open_userid")]]
    file_name: Required[Annotated[str, Field(alias="filename")]]
    media_id: str
    download_url: str
    auth_code: Required[str]


class ReportAccessDataBody(TypedDict, total=False):
    """上报门禁通行记录的 JSON 业务字段。"""

    access_data: Required[list[JSONValue]]


class ReportAccessDataResponse(StatusResponse):
    """上报门禁通行记录的返回字段。"""

    fail_list: JSONValue = Field(None, description="上报失败列表")


class ReportBioInfoResultBody(TypedDict, total=False):
    """上报成员识别信息变化结果的 JSON 业务字段。"""

    oper_id: str
    open_user_id: Annotated[str, Field(alias="open_userid")]
    user_type: int
    bio_info_type: int
    err_msg: Annotated[str, Field(alias="errmsg")]
    err_code: Required[Annotated[int, Field(alias="errcode")]]


class ReportCheckInDataBody(TypedDict, total=False):
    """上报考勤打卡记录的 JSON 业务字段。"""

    check_in_data: Required[Annotated[list[JSONValue], Field(alias="checkin_data")]]


class ReportCheckInDataResponse(StatusResponse):
    """上报考勤打卡记录的返回字段。"""

    fail_list: JSONValue = Field(None, description="上报失败列表")


class ReportDeviceStatusBody(TypedDict, total=False):
    """更新设备状态的 JSON 业务字段。"""

    online_status: Required[int]
    cur_version: Required[str]
    upgradable_version: str
    upgradable_version_desc: str


class ReportFirmwareUpgradeResultBody(TypedDict, total=False):
    """上报设备固件升级结果的 JSON 业务字段。"""

    oper_id: Required[str]
    cur_version: Required[str]
    err_msg: Annotated[str, Field(alias="errmsg")]
    err_code: Required[Annotated[int, Field(alias="errcode")]]


class ReportPrinterJobStatusBody(TypedDict, total=False):
    """上报打印任务状态的 JSON 业务字段。"""

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    status: Required[int]
    err_code: Annotated[int, Field(alias="errcode")]
    err_msg: Annotated[str, Field(alias="errmsg")]


class ReportPrinterStatusBody(TypedDict, total=False):
    """上报打印机状态变更的 JSON 业务字段。"""

    status: Required[int]
    exception: str


class ReportRemoteOpenResultBody(TypedDict, total=False):
    """上报远程开门结果的 JSON 业务字段。"""

    oper_id: Required[str]
    type: Required[str]
    err_msg: Annotated[str, Field(alias="errmsg")]
    err_code: Required[Annotated[int, Field(alias="errcode")]]


class ReportTemperatureDataBody(TypedDict, total=False):
    """上报体温检测记录的 JSON 业务字段。"""

    temperature_data: Required[list[JSONValue]]


class ReportTemperatureDataResponse(StatusResponse):
    """上报体温检测记录的返回字段。"""

    fail_list: JSONValue = Field(None, description="上报失败列表")


class SetPrinterJobTransResultBody(TypedDict, total=False):
    """返回转码后的打印文件的 JSON 业务字段。"""

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    setting_version: Required[int]
    type: int
    page: int
    page_size: Required[int]
    media_id: str
    download_url: str
    err_code: Annotated[int, Field(alias="errcode")]
    err_msg: Annotated[str, Field(alias="errmsg")]


GenIdDynamicQrcodeBody = GenIdDynamicQrCodeBody
GenIdDynamicQrcodeResponse = GenIdDynamicQrCodeResponse
GenLoginQrcodeBody = GenLoginQrCodeBody
GenLoginQrcodeResponse = GenLoginQrCodeResponse
GetUserinfoByIdsBody = GetUserInfoByIdsBody
GetUserinfoByIdsResponse = GetUserInfoByIdsResponse
GetUserinfoByPageBody = GetUserInfoByPageBody
GetUserinfoByPageResponse = GetUserInfoByPageResponse
ReportCheckinDataBody = ReportCheckInDataBody
ReportCheckinDataResponse = ReportCheckInDataResponse
