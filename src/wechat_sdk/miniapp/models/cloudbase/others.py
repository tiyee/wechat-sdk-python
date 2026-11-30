from typing import Annotated, List, Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
    RequestFields,
    RequestObject,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class ExtensionFile(RequestFields, total=False):
    FileName: Optional[Annotated[str, Field(max_length=24)]]


class GetOpenDataParams(BaseRequest):
    openid: Optional[str] = Field(None, description="用户openid（敏感信息需要传入）")


class CreateSendSmsTaskResponse(BaseResponse):
    query_id: Optional[str] = Field(None, description="查询 ID")


class DescribeExtensionUploadInfoFilesData(BaseResponse):
    CodeUri: Optional[str] = Field(None, description="模板里使用的地址")
    UploadUrl: Optional[str] = Field(None, description="上传文件的临时地址，含签名")
    CustomKey: Optional[str] = Field(None, description="自定义密钥")
    MaxSize: Optional[JSONNumber] = Field(
        None,
        description="文件大小限制，单位M，客户端上传前需要主动检查文件大小，超过限制的文件会被删除",
    )


class DescribeExtensionUploadInfoResponse(BaseResponse):
    FilesData: Optional[list[DescribeExtensionUploadInfoFilesData]] = Field(
        None, description="待上传文件的信息数组"
    )
    RequestId: Optional[str] = Field(None, description="唯一请求 ID，每次请求都会返回")


class DescribeSmsRecordsSmsRecords(BaseResponse):
    Mobile: Optional[str] = Field(None, description="手机号码")
    Content: Optional[str] = Field(None, description="短信内容")
    ContentSize: Optional[JSONNumber] = Field(None, description="短信内容长度")
    Fee: Optional[JSONNumber] = Field(None, description="计费条数")
    CreateTime: Optional[str] = Field(None, description="发送时间")
    ReceivedTime: Optional[str] = Field(None, description="用户接收时间")
    Status: Optional[str] = Field(None, description="sent(成功), error(失败)")
    Remarks: Optional[str] = Field(None, description="备注")


class DescribeSmsRecordsResponse(BaseResponse):
    SmsRecords: Optional[list[DescribeSmsRecordsSmsRecords]] = Field(
        None, description="发送记录列表"
    )
    TotalCount: Optional[int] = Field(None, ge=0, description="记录总数")
    RequestId: Optional[str] = Field(None, description="唯一请求 ID，每次请求都会返回")


class GetCloudBaseStatisticsDataColumn(BaseResponse):
    col_id: Optional[str] = Field(None, description="列 id")
    col_name: Optional[str] = Field(None, description="列名")
    col_data_type: Optional[str] = Field(None, description="数据类型（0:string")


class GetCloudBaseStatisticsDataValue(BaseResponse):
    data_value: Optional[list[str]] = Field(None, description="数据值")


class GetCloudBaseStatisticsResponse(BaseResponse):
    data_column: Optional[list[GetCloudBaseStatisticsDataColumn]] = Field(
        None, description="数据列定义"
    )
    data_value: Optional[list[GetCloudBaseStatisticsDataValue]] = Field(
        None, description="数据行"
    )
    total_num: Optional[int] = Field(None, description="总行数")


class GetCloudBaseVoIpSignResponse(BaseResponse):
    signature: Optional[str] = Field(None, description="签名")


class GetCloudTokenResponse(BaseResponse):
    secretid: Optional[str] = Field(None, description="云服务临时密钥标识")
    secretkey: Optional[str] = Field(None, description="云服务临时密钥")
    token: Optional[str] = Field(None, description="临时访问令牌")
    expired_time: Optional[int] = Field(None, description="过期时间戳")


class GetOpenDataDataListJsonDataStepInfoList(BaseResponse):
    timestamp: Optional[int] = Field(None, description="时间戳")
    step: Optional[int] = Field(None, description="步数")


class GetOpenDataDataListJsonData(BaseResponse):
    stepInfoList: Optional[list[GetOpenDataDataListJsonDataStepInfoList]] = Field(
        None, description="按时间记录的步数列表"
    )


class GetOpenDataDataListJson(BaseResponse):
    cloudID: Optional[str] = Field(None, description="开放数据的云标识")
    data: Optional[GetOpenDataDataListJsonData] = Field(
        None, description="云开放数据的业务内容"
    )


class GetOpenDataDataList(BaseResponse):
    cloud_id: Optional[str] = Field(None, description="cloud id")
    json_: Optional[GetOpenDataDataListJson] = Field(
        None, alias="json", description="数据详情"
    )


class GetOpenDataResponse(BaseResponse):
    data_list: Optional[list[GetOpenDataDataList]] = Field(
        None, description="开放数据列表"
    )


class CloudbaseReportAPIRequest(BaseRequest):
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
    env: str = Field(description="环境 ID。")
    file_url: str = Field(description="短信 CSV 文件地址CodeUri。")
    template_id: Optional[str] = Field(
        "844110", description="短信模板 ID，默认值为 844110。"
    )


class DescribeExtensionUploadInfoPostDataRequest(BaseRequest):
    ExtensionFiles: List[RequestObject[ExtensionFile]] = Field(
        description="待上传的文件列表。"
    )


class DescribeExtensionUploadInfoRequest(BaseRequest):
    PostData: DescribeExtensionUploadInfoPostDataRequest = Field(
        description="云开发请求数据"
    )


class DescribeSmsRecordsPostDataRequest(BaseRequest):
    EnvId: str = Field(description="环境 ID。")
    StartDate: str = Field(description="开始日期, 如:2021-01-01。")
    EndDate: str = Field(description="结束日期, 如2021-01-07。")
    Mobile: Optional[str] = Field(None, description="电话号码。")
    QueryId: Optional[str] = Field(None, description="查询ID。")
    PageNumber: int = Field(ge=1, description="页码(1开始)。")
    PageSize: int = Field(description="每页条目数。")


class DescribeSmsRecordsRequest(BaseRequest):
    PostData: DescribeSmsRecordsPostDataRequest = Field(description="云开发请求数据")


class GetCloudBaseStatisticsRequest(BaseRequest):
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
    group_id: str = Field(description="游戏房间的标识。")
    timestamp: int = Field(description="生成这个随机字符串的 UNIX 时间戳（精确到秒）。")
    nonce: str = Field(max_length=127, description="随机字符串，长度应小于 128。")


class GetCloudTokenRequest(BaseRequest):
    lifespan: int = Field(le=7200, description="有效期（单位为秒，最大7200）。")


class GetOpenDataRequest(BaseRequest):
    cloudid_list: List[JSONValue] = Field(description="CloudID 列表。")
