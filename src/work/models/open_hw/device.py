"""企业微信硬件开放平台设备的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class GenIdDynamicQrCodeBody(TypedDict, total=False):
    """获取设备身份识别二维码的 JSON 业务字段.

    Attributes:
        device_sn: 设备序列号。
        state: 状态码。
    """

    device_sn: str
    state: str


class GenIdDynamicQrCodeResponse(StatusResponse):
    """获取设备身份识别二维码的返回字段.

    Attributes:
        qr_code_content: 设备动态身份识别二维码url。协议字段为 qrcode_content。
        expires_in: 二维码有效时间，这里固定5min 300s ，5min后动态二维码过期。
    """

    qr_code_content: Optional[str] = Field(
        None, alias="qrcode_content", description="设备动态身份识别二维码url"
    )
    expires_in: Optional[int] = Field(
        None, description="二维码有效时间，这里固定5min 300s ，5min后动态二维码过期"
    )


class GenLoginQrCodeBody(TypedDict, total=False):
    """获取设备管理二维码的 JSON 业务字段.

    Attributes:
        state: 状态码。
        type: 类型。
    """

    state: str
    type: int


class GenLoginQrCodeResponse(StatusResponse):
    """获取设备管理二维码的返回字段.

    Attributes:
        qr_code_content: 静态设备管理二维码url。协议字段为 qrcode_content。
        expires_in: 动态设备管理二维码的有效期，单位为秒。
    """

    qr_code_content: Optional[str] = Field(
        None, alias="qrcode_content", description="静态设备管理二维码url"
    )
    expires_in: Optional[int] = Field(
        None, description="动态设备管理二维码的有效期，单位为秒"
    )


class GetDeviceDetailBody(TypedDict, total=False):
    """获取设备详情的 JSON 业务字段.

    Attributes:
        device_sn: 设备序列号。
    """

    device_sn: Required[str]


class GetDeviceDetailResponse(StatusResponse):
    """获取设备详情的返回字段.

    Attributes:
        device_detail: 设备详情。
    """

    device_detail: JSONValue = Field(None, description="device_detail")


class GetPrinterJobDownloadUrlBody(TypedDict, total=False):
    """获取打印文件的 JSON 业务字段.

    Attributes:
        job_id: 任务 ID。协议字段为 jobid。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class GetPrinterJobDownloadUrlResponse(StatusResponse):
    """获取打印文件的返回字段.

    Attributes:
        download_url: 下载链接。
        encoding_aes_key: Base64编码后的加密密钥。协议字段为 encoding_aeskey。
    """

    download_url: JSONValue = Field(None, description="下载链接")
    encoding_aes_key: JSONValue = Field(
        None, alias="encoding_aeskey", description="Base64编码后的加密密钥"
    )


class GetPrinterJobListBody(TypedDict, total=False):
    """获取打印任务列表的 JSON 业务字段.

    Attributes:
        open_user_id: 用户的开放标识。协议字段为 open_userid。
        status: 状态。
        cursor: 分页游标。
        limit: 每页返回数量上限。
        begin_time: 开始时间。
        end_time: 结束时间。
        job_id_list: 任务 ID 列表。协议字段为 jobid_list。
    """

    open_user_id: Required[Annotated[str, Field(alias="open_userid")]]
    status: int
    cursor: str
    limit: int
    begin_time: int
    end_time: int
    job_id_list: Annotated[list[str], Field(alias="jobid_list")]


class GetPrinterJobListResponse(StatusResponse):
    """获取打印任务列表的返回字段.

    Attributes:
        printer_job_list: 打印任务列表。
        next_cursor: 请求偏移量，当没有next_cursor时表示列表已拉完。
    """

    printer_job_list: JSONValue = Field(None, description="打印任务列表")
    next_cursor: JSONValue = Field(
        None, description="请求偏移量，当没有next_cursor时表示列表已拉完"
    )


class GetUserInfoByIdsBody(TypedDict, total=False):
    """获取设备中指定成员的信息的 JSON 业务字段.

    Attributes:
        user_item: 用户条目。
    """

    user_item: Required[list[JSONObject]]


class GetUserInfoByIdsResponse(StatusResponse):
    """获取设备中指定成员的信息的返回字段.

    Attributes:
        user_info: 用户信息。协议字段为 userinfo。
    """

    user_info: JSONValue = Field(None, alias="userinfo", description="userinfo")


class GetUserInfoByPageBody(TypedDict, total=False):
    """全量获取设备成员列表的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
        only_perm_version: 是否仅使用正式版本。
    """

    cursor: str
    limit: int
    only_perm_version: bool


class GetUserInfoByPageResponse(StatusResponse):
    """全量获取设备成员列表的返回字段.

    Attributes:
        next_cursor: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页。
        perm_version: 当前云端通讯录版本号。
        user_info: 用户信息。协议字段为 userinfo。
    """

    next_cursor: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页",
    )
    perm_version: JSONValue = Field(None, description="当前云端通讯录版本号")
    user_info: JSONValue = Field(None, alias="userinfo", description="userinfo")


class PushScanFileBody(TypedDict, total=False):
    """上传扫描文件的 JSON 业务字段.

    Attributes:
        open_user_id: 用户的开放标识。协议字段为 open_userid。
        file_name: 文件名。协议字段为 filename。
        media_id: 素材 ID。
        download_url: 下载地址。
        auth_code: 授权码。
    """

    open_user_id: Required[Annotated[str, Field(alias="open_userid")]]
    file_name: Required[Annotated[str, Field(alias="filename")]]
    media_id: str
    download_url: str
    auth_code: Required[str]


class ReportAccessDataBody(TypedDict, total=False):
    """上报门禁通行记录的 JSON 业务字段.

    Attributes:
        access_data: 接入数据。
    """

    access_data: Required[list[JSONObject]]


class ReportAccessDataResponse(StatusResponse):
    """上报门禁通行记录的返回字段.

    Attributes:
        fail_list: 上报失败列表。
    """

    fail_list: JSONValue = Field(None, description="上报失败列表")


class ReportBioInfoResultBody(TypedDict, total=False):
    """上报成员识别信息变化结果的 JSON 业务字段.

    Attributes:
        oper_id: 操作 ID。
        open_user_id: 用户的开放标识。协议字段为 open_userid。
        user_type: 用户类型。
        bio_info_type: 生物识别信息类型。
        err_msg: 微信返回的错误消息。协议字段为 errmsg。
        err_code: 微信返回的错误码。协议字段为 errcode。
    """

    oper_id: str
    open_user_id: Annotated[str, Field(alias="open_userid")]
    user_type: int
    bio_info_type: int
    err_msg: Annotated[str, Field(alias="errmsg")]
    err_code: Required[Annotated[int, Field(alias="errcode")]]


class ReportCheckInDataBody(TypedDict, total=False):
    """上报考勤打卡记录的 JSON 业务字段.

    Attributes:
        check_in_data: 打卡数据。协议字段为 checkin_data。
    """

    check_in_data: Required[Annotated[list[JSONObject], Field(alias="checkin_data")]]


class ReportCheckInDataResponse(StatusResponse):
    """上报考勤打卡记录的返回字段.

    Attributes:
        fail_list: 上报失败列表。
    """

    fail_list: JSONValue = Field(None, description="上报失败列表")


class ReportDeviceStatusBody(TypedDict, total=False):
    """更新设备状态的 JSON 业务字段.

    Attributes:
        online_status: 在线状态。
        cur_version: 当前版本。
        upgradable_version: 可升级版本。
        upgradable_version_desc: 可升级版本说明。
    """

    online_status: Required[int]
    cur_version: Required[str]
    upgradable_version: str
    upgradable_version_desc: str


class ReportFirmwareUpgradeResultBody(TypedDict, total=False):
    """上报设备固件升级结果的 JSON 业务字段.

    Attributes:
        oper_id: 操作 ID。
        cur_version: 当前版本。
        err_msg: 微信返回的错误消息。协议字段为 errmsg。
        err_code: 微信返回的错误码。协议字段为 errcode。
    """

    oper_id: Required[str]
    cur_version: Required[str]
    err_msg: Annotated[str, Field(alias="errmsg")]
    err_code: Required[Annotated[int, Field(alias="errcode")]]


class ReportPrinterJobStatusBody(TypedDict, total=False):
    """上报打印任务状态的 JSON 业务字段.

    Attributes:
        job_id: 任务 ID。协议字段为 jobid。
        status: 状态。
        err_code: 微信返回的错误码。协议字段为 errcode。
        err_msg: 微信返回的错误消息。协议字段为 errmsg。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    status: Required[int]
    err_code: Annotated[int, Field(alias="errcode")]
    err_msg: Annotated[str, Field(alias="errmsg")]


class ReportPrinterStatusBody(TypedDict, total=False):
    """上报打印机状态变更的 JSON 业务字段.

    Attributes:
        status: 状态。
        exception: 异常信息。
    """

    status: Required[int]
    exception: str


class ReportRemoteOpenResultBody(TypedDict, total=False):
    """上报远程开门结果的 JSON 业务字段.

    Attributes:
        oper_id: 操作 ID。
        type: 类型。
        err_msg: 微信返回的错误消息。协议字段为 errmsg。
        err_code: 微信返回的错误码。协议字段为 errcode。
    """

    oper_id: Required[str]
    type: Required[str]
    err_msg: Annotated[str, Field(alias="errmsg")]
    err_code: Required[Annotated[int, Field(alias="errcode")]]


class ReportTemperatureDataBody(TypedDict, total=False):
    """上报体温检测记录的 JSON 业务字段.

    Attributes:
        temperature_data: 温度数据。
    """

    temperature_data: Required[list[JSONObject]]


class ReportTemperatureDataResponse(StatusResponse):
    """上报体温检测记录的返回字段.

    Attributes:
        fail_list: 上报失败列表。
    """

    fail_list: JSONValue = Field(None, description="上报失败列表")


class SetPrinterJobTransResultBody(TypedDict, total=False):
    """返回转码后的打印文件的 JSON 业务字段.

    Attributes:
        job_id: 任务 ID。协议字段为 jobid。
        setting_version: 设置版本。
        type: 类型。
        page: 页码。
        page_size: 每页记录数。
        media_id: 素材 ID。
        download_url: 下载地址。
        err_code: 微信返回的错误码。协议字段为 errcode。
        err_msg: 微信返回的错误消息。协议字段为 errmsg。
    """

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
