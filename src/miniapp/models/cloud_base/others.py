"""小程序云开发其他服务的数据模型."""

from typing import Annotated, List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class ExtensionFile(RequestFields, total=False):
    """待上传的文件条目.

    Attributes:
        FileName: 文件名，最大长度为 24。
    """

    FileName: Optional[Annotated[str, Field(max_length=24)]]


class GetOpenDataParams(BaseRequest):
    """获取cloudID对应的数据的查询参数.

    Attributes:
        open_id: 用户openid（敏感信息需要传入）。
    """

    open_id: Optional[str] = Field(
        None, alias="openid", description="用户openid（敏感信息需要传入）"
    )


class CreateSendSmsTaskResponse(BaseResponse):
    """创建发短信任务的响应数据.

    Attributes:
        query_id: 查询 ID。
    """

    query_id: Optional[str] = Field(None, description="查询 ID")


class DescribeExtensionUploadInfoFilesData(BaseResponse):
    """待上传文件信息数组条目.

    Attributes:
        code_uri: 模板里使用的地址。协议字段为 CodeUri。
        upload_url: 上传文件的临时地址，含签名。协议字段为 UploadUrl。
        custom_key: 自定义密钥。协议字段为 CustomKey。
        max_size: 文件大小限制，单位M，客户端上传前需要主动检查文件大小，超过限制的文件会被删除。协议字段为 MaxSize。
    """

    code_uri: Optional[str] = Field(
        None, alias="CodeUri", description="模板里使用的地址"
    )
    upload_url: Optional[str] = Field(
        None, alias="UploadUrl", description="上传文件的临时地址，含签名"
    )
    custom_key: Optional[str] = Field(None, alias="CustomKey", description="自定义密钥")
    max_size: Optional[JSONNumber] = Field(
        None,
        alias="MaxSize",
        description="文件大小限制，单位M，客户端上传前需要主动检查文件大小，超过限制的文件会被删除",
    )


class DescribeExtensionUploadInfoResponse(BaseResponse):
    """描述扩展上传文件信息的响应数据.

    Attributes:
        files_data: 待上传文件的信息数组。协议字段为 FilesData。
        request_id: 唯一请求 ID，每次请求都会返回。协议字段为 RequestId。
    """

    files_data: Optional[list[DescribeExtensionUploadInfoFilesData]] = Field(
        None, alias="FilesData", description="待上传文件的信息数组"
    )
    request_id: Optional[str] = Field(
        None, alias="RequestId", description="唯一请求 ID，每次请求都会返回"
    )


class DescribeSmsRecordsSmsRecords(BaseResponse):
    """发送记录条目.

    Attributes:
        mobile: 手机号码。协议字段为 Mobile。
        content: 短信内容。协议字段为 Content。
        content_size: 短信内容长度。协议字段为 ContentSize。
        fee: 计费条数。协议字段为 Fee。
        create_time: 发送时间。协议字段为 CreateTime。
        received_time: 用户接收时间。协议字段为 ReceivedTime。
        status: sent(成功), error(失败)。协议字段为 Status。
        remarks: 备注。协议字段为 Remarks。
    """

    mobile: Optional[str] = Field(None, alias="Mobile", description="手机号码")
    content: Optional[str] = Field(None, alias="Content", description="短信内容")
    content_size: Optional[JSONNumber] = Field(
        None, alias="ContentSize", description="短信内容长度"
    )
    fee: Optional[JSONNumber] = Field(None, alias="Fee", description="计费条数")
    create_time: Optional[str] = Field(None, alias="CreateTime", description="发送时间")
    received_time: Optional[str] = Field(
        None, alias="ReceivedTime", description="用户接收时间"
    )
    status: Optional[str] = Field(
        None, alias="Status", description="sent(成功), error(失败)"
    )
    remarks: Optional[str] = Field(None, alias="Remarks", description="备注")


class DescribeSmsRecordsResponse(BaseResponse):
    """查询短信记录的响应数据.

    Attributes:
        sms_records: 发送记录列表。协议字段为 SmsRecords。
        total_count: 记录总数。协议字段为 TotalCount。
        request_id: 唯一请求 ID，每次请求都会返回。协议字段为 RequestId。
    """

    sms_records: Optional[list[DescribeSmsRecordsSmsRecords]] = Field(
        None, alias="SmsRecords", description="发送记录列表"
    )
    total_count: Optional[int] = Field(
        None, alias="TotalCount", ge=0, description="记录总数"
    )
    request_id: Optional[str] = Field(
        None, alias="RequestId", description="唯一请求 ID，每次请求都会返回"
    )


class GetCloudBaseStatisticsDataColumn(BaseResponse):
    """数据列定义条目.

    Attributes:
        col_id: 列 id。
        col_name: 列名。
        col_data_type: 数据类型（0:string）。
    """

    col_id: Optional[str] = Field(None, description="列 id")
    col_name: Optional[str] = Field(None, description="列名")
    col_data_type: Optional[str] = Field(None, description="数据类型（0:string")


class GetCloudBaseStatisticsDataValue(BaseResponse):
    """数据行条目.

    Attributes:
        data_value: 数据值。
    """

    data_value: Optional[list[str]] = Field(None, description="数据值")


class GetCloudBaseStatisticsResponse(BaseResponse):
    """获取云开发数据的响应数据.

    Attributes:
        data_column: 数据列定义。
        data_value: 数据行。
        total_num: 总行数。
    """

    data_column: Optional[list[GetCloudBaseStatisticsDataColumn]] = Field(
        None, description="数据列定义"
    )
    data_value: Optional[list[GetCloudBaseStatisticsDataValue]] = Field(
        None, description="数据行"
    )
    total_num: Optional[int] = Field(None, description="总行数")


class GetCloudBaseVoIPSignResponse(BaseResponse):
    """获取实时语音签名的响应数据.

    Attributes:
        signature: 签名。
    """

    signature: Optional[str] = Field(None, description="签名")


class GetCloudTokenResponse(BaseResponse):
    """获取腾讯云API调用凭证的响应数据.

    Attributes:
        secret_id: 云服务临时密钥标识。协议字段为 secretid。
        secret_key: 云服务临时密钥。协议字段为 secretkey。
        token: 临时访问令牌。
        expired_time: 过期时间戳。
    """

    secret_id: Optional[str] = Field(
        None, alias="secretid", description="云服务临时密钥标识"
    )
    secret_key: Optional[str] = Field(
        None, alias="secretkey", description="云服务临时密钥"
    )
    token: Optional[str] = Field(None, description="临时访问令牌")
    expired_time: Optional[int] = Field(None, description="过期时间戳")


class GetOpenDataDataListJsonDataStepInfoList(BaseResponse):
    """按时间记录的步数条目.

    Attributes:
        timestamp: 时间戳。
        step: 步数。
    """

    timestamp: Optional[int] = Field(None, description="时间戳")
    step: Optional[int] = Field(None, description="步数")


class GetOpenDataDataListJsonData(BaseResponse):
    """云开放数据的业务内容.

    Attributes:
        step_info_list: 按时间记录的步数列表。协议字段为 stepInfoList。
    """

    step_info_list: Optional[list[GetOpenDataDataListJsonDataStepInfoList]] = Field(
        None, alias="stepInfoList", description="按时间记录的步数列表"
    )


class GetOpenDataDataListJson(BaseResponse):
    """数据详情.

    Attributes:
        cloud_id: 开放数据的云标识。协议字段为 cloudID。
        data: 云开放数据的业务内容。
    """

    cloud_id: Optional[str] = Field(
        None, alias="cloudID", description="开放数据的云标识"
    )
    data: Optional[GetOpenDataDataListJsonData] = Field(
        None, description="云开放数据的业务内容"
    )


class GetOpenDataDataList(BaseResponse):
    """开放数据条目.

    Attributes:
        cloud_id: 云端标识。
        json_: 数据详情。协议字段为 json。
    """

    cloud_id: Optional[str] = Field(None, description="cloud id")
    json_: Optional[GetOpenDataDataListJson] = Field(
        None, alias="json", description="数据详情"
    )


class GetOpenDataResponse(BaseResponse):
    """获取cloudID对应的数据的响应数据.

    Attributes:
        data_list: 开放数据列表。
    """

    data_list: Optional[list[GetOpenDataDataList]] = Field(
        None, description="开放数据列表"
    )


class CloudBaseReportAPIRequest(BaseRequest):
    """上报云开发活动的短信发送任务或 H5 页面打开事件的请求参数.

    Attributes:
        report_action: 上报动作，目前支持（sendSmsTask：发送短信；openH5：H5 打开）。
        env_id: 环境 ID。
        activity_id: 活动 ID。
        task_id: 任务 ID【report_action 取 sendSmsTask 时必填】。
        phone_count: 下发手机号数量【report_action 取 sendSmsTask 时必填】。
        channel_id: 渠道 ID（云开发 CMS 使用 _cms_sms_）【report_action 取 openH5 时必填】。
        session_id: 会话 ID【report_action 取 openH5 时必填】。
    """

    report_action: str = Field(
        description="上报动作，目前支持（sendSmsTask：发送短信；openH5：H5 打开）。"
    )
    env_id: str = Field(description="环境 ID。")
    activity_id: str = Field(description="活动 ID。")
    task_id: Optional[str] = Field(
        None, description="任务 ID【report_action 取 sendSmsTask 时必填】。"
    )
    phone_count: Optional[str] = Field(
        None, description="下发手机号数量【report_action 取 sendSmsTask 时必填】。"
    )
    channel_id: Optional[str] = Field(
        None,
        description="渠道 ID（云开发 CMS 使用 _cms_sms_）【report_action 取 openH5 时必填】。",
    )
    session_id: Optional[str] = Field(
        None, description="会话 ID【report_action 取 openH5 时必填】。"
    )


class CreateSendSmsTaskRequest(BaseRequest):
    """创建发短信任务的请求参数.

    Attributes:
        env: 环境 ID。
        file_url: 短信 CSV 文件地址CodeUri。
        template_id: 短信模板 ID，默认值为 844110。
    """

    env: str = Field(description="环境 ID。")
    file_url: str = Field(description="短信 CSV 文件地址CodeUri。")
    template_id: Optional[str] = Field(
        "844110", description="短信模板 ID，默认值为 844110。"
    )


class DescribeExtensionUploadInfoPostDataRequest(BaseRequest):
    """描述扩展上传文件信息的请求参数.

    Attributes:
        extension_files: 待上传的文件列表。协议字段为 ExtensionFiles。
    """

    extension_files: List[RequestObject[ExtensionFile]] = Field(
        alias="ExtensionFiles", description="待上传的文件列表。"
    )


class DescribeExtensionUploadInfoRequest(BaseRequest):
    """描述扩展上传文件信息的请求参数.

    Attributes:
        post_data: 云开发请求数据。协议字段为 PostData。
    """

    post_data: DescribeExtensionUploadInfoPostDataRequest = Field(
        alias="PostData", description="云开发请求数据"
    )


class DescribeSmsRecordsPostDataRequest(BaseRequest):
    """查询短信记录的请求参数.

    Attributes:
        env_id: 环境 ID。协议字段为 EnvId。
        start_date: 开始日期, 如:2021-01-01。协议字段为 StartDate。
        end_date: 结束日期, 如2021-01-07。协议字段为 EndDate。
        mobile: 电话号码。协议字段为 Mobile。
        query_id: 查询ID。协议字段为 QueryId。
        page_number: 页码(1开始)。协议字段为 PageNumber。
        page_size: 每页条目数。协议字段为 PageSize。
    """

    env_id: str = Field(alias="EnvId", description="环境 ID。")
    start_date: str = Field(alias="StartDate", description="开始日期, 如:2021-01-01。")
    end_date: str = Field(alias="EndDate", description="结束日期, 如2021-01-07。")
    mobile: Optional[str] = Field(None, alias="Mobile", description="电话号码。")
    query_id: Optional[str] = Field(None, alias="QueryId", description="查询ID。")
    page_number: int = Field(alias="PageNumber", ge=1, description="页码(1开始)。")
    page_size: int = Field(alias="PageSize", description="每页条目数。")


class DescribeSmsRecordsRequest(BaseRequest):
    """查询短信记录的请求参数.

    Attributes:
        post_data: 云开发请求数据。协议字段为 PostData。
    """

    post_data: DescribeSmsRecordsPostDataRequest = Field(
        alias="PostData", description="云开发请求数据"
    )


class GetCloudBaseStatisticsRequest(BaseRequest):
    """获取云开发数据的请求参数.

    Attributes:
        action: 获取动作，目前支持（smsMarketingOverviewData：短信营销概览数据；smsMarketingConversionData：短信营销转化数据；smsMarketingRealTimeData：短信营销实时数据）。
        begin_date: 开始时间戳。
        end_date: 结束时间戳。
        page_limit: 分页 limit【action 取 smsMarketingOverviewData、smsMarketingConversionData 时必填】。
        page_offset: 分页 offset【action 取 smsMarketingOverviewData、smsMarketingConversionData 时必填】。
        condition: 统计查询条件。
    """

    action: str = Field(
        description="获取动作，目前支持（smsMarketingOverviewData：短信营销概览数据；smsMarketingConversionData：短信营销转化数据；smsMarketingRealTimeData：短信营销实时数据）。"
    )
    begin_date: int = Field(description="开始时间戳。")
    end_date: int = Field(description="结束时间戳。")
    page_limit: Optional[int] = Field(
        None,
        description="分页 limit【action 取 smsMarketingOverviewData、smsMarketingConversionData 时必填】。",
    )
    page_offset: Optional[int] = Field(
        None,
        description="分页 offset【action 取 smsMarketingOverviewData、smsMarketingConversionData 时必填】。",
    )
    condition: Optional[JSONObject] = Field(None, description="统计查询条件。")


class GetCloudBaseVoIPSignRequest(BaseRequest):
    """获取实时语音签名的请求参数.

    Attributes:
        group_id: 游戏房间的标识。
        timestamp: 生成这个随机字符串的 UNIX 时间戳（精确到秒）。
        nonce: 随机字符串，长度应小于 128。
    """

    group_id: str = Field(description="游戏房间的标识。")
    timestamp: int = Field(description="生成这个随机字符串的 UNIX 时间戳（精确到秒）。")
    nonce: str = Field(max_length=127, description="随机字符串，长度应小于 128。")


class GetCloudTokenRequest(BaseRequest):
    """获取腾讯云API调用凭证的请求参数.

    Attributes:
        lifespan: 有效期（单位为秒，最大7200）。
    """

    lifespan: int = Field(le=7200, description="有效期（单位为秒，最大7200）。")


class GetOpenDataRequest(BaseRequest):
    """获取cloudID对应的数据的请求参数.

    Attributes:
        cloud_id_list: CloudID 列表。协议字段为 cloudid_list。
    """

    cloud_id_list: List[JSONValue] = Field(
        alias="cloudid_list", description="CloudID 列表。"
    )
