from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.cloudbase.others import (
    CloudbaseReportAPIRequest,
    CreateSendSmsTaskRequest,
    CreateSendSmsTaskResponse,
    DescribeExtensionUploadInfoPostDataRequest,
    DescribeExtensionUploadInfoRequest,
    DescribeExtensionUploadInfoResponse,
    DescribeSmsRecordsPostDataRequest,
    DescribeSmsRecordsRequest,
    DescribeSmsRecordsResponse,
    GetCloudBaseStatisticsRequest,
    GetCloudBaseStatisticsResponse,
    GetCloudBaseVoIPSignRequest,
    GetCloudBaseVoIpSignResponse,
    GetCloudTokenRequest,
    GetCloudTokenResponse,
    GetOpenDataParams,
    GetOpenDataRequest,
    GetOpenDataResponse,
    StatusResponse,
)


class OthersAPI(MiniAppAPI):
    @validate_request
    def cloudbasereportapi(
        self,
        report_action: str,
        env_id: str,
        activity_id: str,
        *,
        task_id: Optional[str] = None,
        phone_count: Optional[str] = None,
        channel_id: Optional[str] = None,
        session_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：cloudbaseReportAPI

        该接口用于云开发上报接口。

        :param report_action: 上报动作，目前支持（sendSmsTask：发送短信；openH5：H5 打开）。
        :type report_action: str
        :param env_id: 环境 ID。
        :type env_id: str
        :param activity_id: 活动 ID。
        :type activity_id: str
        :param task_id: 任务 ID【report_action 取 sendSmsTask 时必填】。
        :type task_id: Optional[str]
        :param phone_count: 下发手机号数量【report_action 取 sendSmsTask 时必填】。
        :type phone_count: Optional[str]
        :param channel_id: 渠道 ID（云开发 CMS 使用 _cms_sms_）【report_action 取 openH5 时必填】。
        :type channel_id: Optional[str]
        :param session_id: 会话 ID【report_action 取 openH5 时必填】。
        :type session_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、小游戏。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_cloudbasereportapi.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_cloudbasereportapi.md
        """
        return self._request(
            "POST",
            "/tcb/cloudbasereport",
            json=CloudbaseReportAPIRequest(
                report_action=report_action,
                env_id=env_id,
                activity_id=activity_id,
                task_id=task_id,
                phone_count=phone_count,
                channel_id=channel_id,
                session_id=session_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def createsendsmstask(
        self,
        env: str,
        file_url: str,
        *,
        template_id: Optional[str] = "844110",
    ) -> AccountResponse[CreateSendSmsTaskResponse]:
        """接口英文名：createSendSmsTask

        该接口用于创建发短信任务。

        :param env: 环境 ID。
        :type env: str
        :param file_url: 短信 CSV 文件地址CodeUri。
        :type file_url: str
        :param template_id: 短信模板 ID，默认值为 844110。
        :type template_id: Optional[str]
        :returns: CreateSendSmsTaskResponse 对象中的 query_id 表示查询 ID。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreateSendSmsTaskResponse]

        适用账号：小程序、小游戏。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_createsendsmstask.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_createsendsmstask.md
        """
        return self._request(
            "POST",
            "/tcb/createsendsmstask",
            json=CreateSendSmsTaskRequest(
                env=env, file_url=file_url, template_id=template_id
            ).to_payload(),
            result_processor=account_response_parser(CreateSendSmsTaskResponse),
        )

    @validate_request
    def describeextensionuploadinfo(
        self, ExtensionFiles: List[JSON]
    ) -> AccountResponse[DescribeExtensionUploadInfoResponse]:
        """接口英文名：describeExtensionUploadInfo

        该接口用于描述扩展上传文件信息。

        :param ExtensionFiles: 待上传的文件列表。
            每个元素使用以下字段。

            - FileType（str，文件类型）
            - FileName（str，文件名，长度不超过24）

        :type ExtensionFiles: List[JSON]
        :returns: DescribeExtensionUploadInfoResponse 对象，包含 FilesData、RequestId。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DescribeExtensionUploadInfoResponse]

        适用账号：小程序、小游戏。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_describeextensionuploadinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_describeextensionuploadinfo.md
        """
        return self._request(
            "POST",
            "/tcb/describeextensionuploadinfo",
            json=DescribeExtensionUploadInfoRequest(
                PostData=DescribeExtensionUploadInfoPostDataRequest(
                    ExtensionFiles=ExtensionFiles
                )
            ).to_payload(),
            result_processor=account_response_parser(
                DescribeExtensionUploadInfoResponse
            ),
        )

    @validate_request
    def describesmsrecords(
        self,
        EnvId: str,
        StartDate: str,
        EndDate: str,
        PageNumber: int,
        PageSize: int,
        *,
        Mobile: Optional[str] = None,
        QueryId: Optional[str] = None,
    ) -> AccountResponse[DescribeSmsRecordsResponse]:
        """接口英文名：describeSmsRecords

        该接口用于查询短信记录。

        :param EnvId: 环境 ID。
        :type EnvId: str
        :param StartDate: 开始日期, 如:2021-01-01。
        :type StartDate: str
        :param EndDate: 结束日期, 如2021-01-07。
        :type EndDate: str
        :param PageNumber: 页码(1开始)。
        :type PageNumber: int
        :param PageSize: 每页条目数。
        :type PageSize: int
        :param Mobile: 电话号码。
        :type Mobile: Optional[str]
        :param QueryId: 查询ID。
        :type QueryId: Optional[str]
        :returns: DescribeSmsRecordsResponse 对象，包含 SmsRecords、TotalCount、RequestId。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DescribeSmsRecordsResponse]

        适用账号：小程序、小游戏。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_describesmsrecords.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_describesmsrecords.md
        """
        return self._request(
            "POST",
            "/tcb/describesmsrecords",
            json=DescribeSmsRecordsRequest(
                PostData=DescribeSmsRecordsPostDataRequest(
                    EnvId=EnvId,
                    StartDate=StartDate,
                    EndDate=EndDate,
                    Mobile=Mobile,
                    QueryId=QueryId,
                    PageNumber=PageNumber,
                    PageSize=PageSize,
                )
            ).to_payload(),
            result_processor=account_response_parser(DescribeSmsRecordsResponse),
        )

    @validate_request
    def getcloudbasestatistics(
        self,
        action: str,
        begin_date: int,
        end_date: int,
        *,
        page_limit: Optional[int] = None,
        page_offset: Optional[int] = None,
        condition: Optional[JSON] = None,
    ) -> AccountResponse[GetCloudBaseStatisticsResponse]:
        """接口英文名：getCloudBaseStatistics

        该接口用于获取云开发数据。

        :param action: 获取动作，目前支持（smsMarketingOverviewData：短信营销概览数据；smsMarketingConversionData：短信营销转化数据；smsMarketingRealTimeData：短信营销实时数据）。
        :type action: str
        :param begin_date: 开始时间戳。
        :type begin_date: int
        :param end_date: 结束时间戳。
        :type end_date: int
        :param page_limit: 分页 limit【action 取 smsMarketingOverviewData、smsMarketingConversionData 时必填】。
        :type page_limit: Optional[int]
        :param page_offset: 分页 offset【action 取 smsMarketingOverviewData、smsMarketingConversionData 时必填】。
        :type page_offset: Optional[int]
        :param condition: 统计查询条件。
        :type condition: Optional[JSON]
        :returns: GetCloudBaseStatisticsResponse 对象，包含 data_column、data_value、total_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCloudBaseStatisticsResponse]

        适用账号：小程序、小游戏。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudbasestatistics.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudbasestatistics.md
        """
        return self._request(
            "POST",
            "/tcb/getstatistics",
            json=GetCloudBaseStatisticsRequest(
                action=action,
                begin_date=begin_date,
                end_date=end_date,
                page_limit=page_limit,
                page_offset=page_offset,
                condition=condition,
            ).to_payload(),
            result_processor=account_response_parser(GetCloudBaseStatisticsResponse),
        )

    @validate_request
    def getcloudbasevoipsign(
        self, group_id: str, timestamp: int, nonce: str
    ) -> AccountResponse[GetCloudBaseVoIpSignResponse]:
        """接口英文名：getCloudBaseVoIPSign

        该接口用于获取实时语音签名。

        :param group_id: 游戏房间的标识。
        :type group_id: str
        :param timestamp: 生成这个随机字符串的 UNIX 时间戳（精确到秒）。
        :type timestamp: int
        :param nonce: 随机字符串，长度应小于 128。
        :type nonce: str
        :returns: GetCloudBaseVoIpSignResponse 对象中的 signature 表示签名。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCloudBaseVoIpSignResponse]

        适用账号：小程序、公众号、服务号、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudbasevoipsign.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudbasevoipsign.md
        """
        return self._request(
            "POST",
            "/wxa/getvoipsign",
            json=GetCloudBaseVoIPSignRequest(
                group_id=group_id, timestamp=timestamp, nonce=nonce
            ).to_payload(),
            result_processor=account_response_parser(GetCloudBaseVoIpSignResponse),
        )

    @validate_request
    def getcloudtoken(self, lifespan: int) -> AccountResponse[GetCloudTokenResponse]:
        """接口英文名：getCloudToken

        该接口用于获取腾讯云API调用凭证。

        :param lifespan: 有效期（单位为秒，最大7200）。
        :type lifespan: int
        :returns: GetCloudTokenResponse 对象，包含 secretid、secretkey、token、expired_time。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCloudTokenResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudtoken.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudtoken.md
        """
        return self._request(
            "POST",
            "/tcb/getqcloudtoken",
            json=GetCloudTokenRequest(lifespan=lifespan).to_payload(),
            result_processor=account_response_parser(GetCloudTokenResponse),
        )

    @validate_request
    def getopendata(
        self,
        cloudid_list: List[Any],
        *,
        openid: Optional[str] = None,
    ) -> AccountResponse[GetOpenDataResponse]:
        """接口英文名：getOpenData

        该接口用于获取cloudID对应的数据。

        :param cloudid_list: CloudID 列表。
        :type cloudid_list: List[Any]
        :param openid: 用户openid（敏感信息需要传入）。
        :type openid: Optional[str]
        :returns: GetOpenDataResponse 对象中的 data_list 表示开放数据列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetOpenDataResponse]

        适用账号：小程序、公众号、服务号、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getopendata.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getopendata.md
        """
        return self._request(
            "POST",
            "/wxa/getopendata",
            params=parse_query(GetOpenDataParams, {"openid": openid}),
            json=GetOpenDataRequest(cloudid_list=cloudid_list).to_payload(),
            result_processor=account_response_parser(GetOpenDataResponse),
        )
