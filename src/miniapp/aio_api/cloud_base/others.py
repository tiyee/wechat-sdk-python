# Generated from src/miniapp/api/cloud_base/others.py by tools/generate_aio_api.py.
"""小程序云开发其他服务接口."""

from typing import Any, List, Optional

from ....core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.cloud_base.others import (
    CloudBaseReportAPIRequest,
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
    GetCloudBaseVoIPSignResponse,
    GetCloudTokenRequest,
    GetCloudTokenResponse,
    GetOpenDataParams,
    GetOpenDataRequest,
    GetOpenDataResponse,
    StatusResponse,
)
from .._base import MiniAppAPI


class OthersAPI(MiniAppAPI):
    """小程序云开发其他服务接口."""

    @validate_request
    async def cloud_base_report_api(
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
        """接口英文名：cloudbaseReportAPI.

        该接口用于上报云开发活动的短信发送任务或 H5 页面打开事件。

        Args:
            report_action (str): 上报动作，目前支持（sendSmsTask：发送短信；openH5：H5 打开）。
            env_id (str): 环境 ID。
            activity_id (str): 活动 ID。
            task_id (Optional[str]): 任务 ID【report_action 取 sendSmsTask 时必填】。
            phone_count (Optional[str]): 下发手机号数量【report_action 取 sendSmsTask 时必填】。
            channel_id (Optional[str]): 渠道 ID（云开发 CMS 使用 _cms_sms_）【report_action 取 openH5 时必填】。
            session_id (Optional[str]): 会话 ID【report_action 取 openH5 时必填】。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_cloudbasereportapi.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_cloudbasereportapi.md
        """
        return await self._arequest(
            "POST",
            "/tcb/cloudbasereport",
            json=CloudBaseReportAPIRequest(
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
    async def create_send_sms_task(
        self,
        env: str,
        file_url: str,
        *,
        template_id: Optional[str] = "844110",
    ) -> CreateSendSmsTaskResponse:
        """接口英文名：createSendSmsTask.

        该接口用于创建发短信任务。

        Args:
            env (str): 环境 ID。
            file_url (str): 短信 CSV 文件地址CodeUri。
            template_id (Optional[str]): 短信模板 ID，默认值为 844110。

        Returns:
            CreateSendSmsTaskResponse: query_id 表示查询 ID。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_createsendsmstask.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_createsendsmstask.md
        """
        return await self._arequest(
            "POST",
            "/tcb/createsendsmstask",
            json=CreateSendSmsTaskRequest(
                env=env, file_url=file_url, template_id=template_id
            ).to_payload(),
            result_processor=response_parser(CreateSendSmsTaskResponse),
        )

    @renamed_keywords(ExtensionFiles="extension_files")
    @validate_request
    async def describe_extension_upload_info(
        self, extension_files: List[JSON]
    ) -> DescribeExtensionUploadInfoResponse:
        """接口英文名：describeExtensionUploadInfo.

        该接口用于描述扩展上传文件信息。

        Args:
            extension_files (List[JSON]): 待上传的文件列表。
                每个元素使用以下字段。

                - FileType（str，文件类型）
                - FileName（str，文件名，长度不超过24）

        Returns:
            DescribeExtensionUploadInfoResponse: 包含 files_data、request_id。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_describeextensionuploadinfo.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_describeextensionuploadinfo.md
        """
        return await self._arequest(
            "POST",
            "/tcb/describeextensionuploadinfo",
            json=DescribeExtensionUploadInfoRequest(
                PostData=DescribeExtensionUploadInfoPostDataRequest(
                    ExtensionFiles=extension_files
                )
            ).to_payload(),
            result_processor=response_parser(DescribeExtensionUploadInfoResponse),
        )

    @renamed_keywords(
        EnvId="env_id",
        StartDate="start_date",
        EndDate="end_date",
        PageNumber="page_number",
        PageSize="page_size",
        Mobile="mobile",
        QueryId="query_id",
    )
    @validate_request
    async def describe_sms_records(
        self,
        env_id: str,
        start_date: str,
        end_date: str,
        page_number: int,
        page_size: int,
        *,
        mobile: Optional[str] = None,
        query_id: Optional[str] = None,
    ) -> DescribeSmsRecordsResponse:
        """接口英文名：describeSmsRecords.

        该接口用于查询短信记录。

        Args:
            env_id (str): 环境 ID。
            start_date (str): 开始日期, 如:2021-01-01。
            end_date (str): 结束日期, 如2021-01-07。
            page_number (int): 页码(1开始)。
            page_size (int): 每页条目数。
            mobile (Optional[str]): 电话号码。
            query_id (Optional[str]): 查询ID。

        Returns:
            DescribeSmsRecordsResponse: 包含 sms_records、total_count、request_id。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_describesmsrecords.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_describesmsrecords.md
        """
        return await self._arequest(
            "POST",
            "/tcb/describesmsrecords",
            json=DescribeSmsRecordsRequest(
                PostData=DescribeSmsRecordsPostDataRequest(
                    EnvId=env_id,
                    StartDate=start_date,
                    EndDate=end_date,
                    Mobile=mobile,
                    QueryId=query_id,
                    PageNumber=page_number,
                    PageSize=page_size,
                )
            ).to_payload(),
            result_processor=response_parser(DescribeSmsRecordsResponse),
        )

    @validate_request
    async def get_cloud_base_statistics(
        self,
        action: str,
        begin_date: int,
        end_date: int,
        *,
        page_limit: Optional[int] = None,
        page_offset: Optional[int] = None,
        condition: Optional[JSON] = None,
    ) -> GetCloudBaseStatisticsResponse:
        """接口英文名：getCloudBaseStatistics.

        该接口用于获取云开发数据。

        Args:
            action (str): 获取动作，目前支持（smsMarketingOverviewData：短信营销概览数据；smsMarketingConversionData：短信营销转化数据；smsMarketingRealTimeData：短信营销实时数据）。
            begin_date (int): 开始时间戳。
            end_date (int): 结束时间戳。
            page_limit (Optional[int]): 分页 limit【action 取 smsMarketingOverviewData、smsMarketingConversionData 时必填】。
            page_offset (Optional[int]): 分页 offset【action 取 smsMarketingOverviewData、smsMarketingConversionData 时必填】。
            condition (Optional[JSON]): 统计查询条件。

        Returns:
            GetCloudBaseStatisticsResponse: 包含 data_column、data_value、total_num。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudbasestatistics.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudbasestatistics.md
        """
        return await self._arequest(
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
            result_processor=response_parser(GetCloudBaseStatisticsResponse),
        )

    @validate_request
    async def get_cloud_base_voip_sign(
        self, group_id: str, timestamp: int, nonce: str
    ) -> GetCloudBaseVoIPSignResponse:
        """接口英文名：getCloudBaseVoIPSign.

        该接口用于获取实时语音签名。

        Args:
            group_id (str): 游戏房间的标识。
            timestamp (int): 生成这个随机字符串的 UNIX 时间戳（精确到秒）。
            nonce (str): 随机字符串，长度应小于 128。

        Returns:
            GetCloudBaseVoIPSignResponse: signature 表示签名。

        Notes:
            适用账号：小程序、公众号、服务号、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudbasevoipsign.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudbasevoipsign.md
        """
        return await self._arequest(
            "POST",
            "/wxa/getvoipsign",
            json=GetCloudBaseVoIPSignRequest(
                group_id=group_id, timestamp=timestamp, nonce=nonce
            ).to_payload(),
            result_processor=response_parser(GetCloudBaseVoIPSignResponse),
        )

    @validate_request
    async def get_cloud_token(self, lifespan: int) -> GetCloudTokenResponse:
        """接口英文名：getCloudToken.

        该接口用于获取腾讯云API调用凭证。

        Args:
            lifespan (int): 有效期（单位为秒，最大7200）。

        Returns:
            GetCloudTokenResponse: 包含 secret_id、secret_key、token、expired_time。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudtoken.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getcloudtoken.md
        """
        return await self._arequest(
            "POST",
            "/tcb/getqcloudtoken",
            json=GetCloudTokenRequest(lifespan=lifespan).to_payload(),
            result_processor=response_parser(GetCloudTokenResponse),
        )

    @renamed_keywords(cloudid_list="cloud_id_list", openid="open_id")
    @validate_request
    async def get_open_data(
        self,
        cloud_id_list: List[Any],
        *,
        open_id: Optional[str] = None,
    ) -> GetOpenDataResponse:
        """接口英文名：getOpenData.

        该接口用于获取cloudID对应的数据。

        Args:
            cloud_id_list (List[Any]): CloudID 列表。
            open_id (Optional[str]): 用户openid（敏感信息需要传入）。

        Returns:
            GetOpenDataResponse: data_list 表示开放数据列表。

        Notes:
            适用账号：小程序、公众号、服务号、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getopendata.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/others/api_getopendata.md
        """
        return await self._arequest(
            "POST",
            "/wxa/getopendata",
            params=parse_query(GetOpenDataParams, {"openid": open_id}),
            json=GetOpenDataRequest(cloudid_list=cloud_id_list).to_payload(),
            result_processor=response_parser(GetOpenDataResponse),
        )
