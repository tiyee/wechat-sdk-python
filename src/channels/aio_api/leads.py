# Generated from src/channels/api/leads.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.channels.aio_api._api import ChannelsAPI
from wechat_sdk.channels.models.leads import (
    GetLeadsComponentIdRequest,
    GetLeadsComponentIdResponse,
    GetLeadsComponentPromoteRecordRequest,
    GetLeadsComponentPromoteRecordResponse,
    GetLeadsInfoByComponentIdRequest,
    GetLeadsInfoByComponentIdResponse,
    GetLeadsInfoByRequestIdRequest,
    GetLeadsInfoByRequestIdResponse,
    GetLeadsRequestIdRequest,
    GetLeadsRequestIdResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser


class LeadsAPI(ChannelsAPI):
    @validate_request
    async def get_leads_info_by_request_id(
        self, *, request_id: str, version: int, last_buffer: Optional[str] = None
    ) -> GetLeadsInfoByRequestIdResponse:
        """接口英文名：getleadsinfobyrequestid

        该接口用于按直播场次获取留资信息详情。

        :param request_id: 用于查询某个留资组件某场直播收集的留资信息。
        :type request_id: str
        :param version: 接口版本号。
        :type version: int
        :param last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
        :type last_buffer: Optional[str]
        :returns: GetLeadsInfoByRequestIdResponse 对象，包含 user_data、last_buffer、continue_flag。
        :rtype: GetLeadsInfoByRequestIdResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadsinfobyrequestid.md
        """
        return await self._arequest(
            "POST",
            "/channels/leads/get_leads_info_by_request_id",
            json=GetLeadsInfoByRequestIdRequest(
                request_id=request_id, last_buffer=last_buffer, version=version
            ).to_payload(),
            result_processor=response_parser(GetLeadsInfoByRequestIdResponse),
        )

    @validate_request
    async def get_leads_info_by_component_id(
        self,
        *,
        leads_component_id: str,
        version: int,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
        last_buffer: Optional[str] = None,
    ) -> GetLeadsInfoByComponentIdResponse:
        """接口英文名：getleadsinfobycomponentid

        该接口用于按留资组件和时间范围查询用户留资详情。

        :param leads_component_id: 用于查询某个留资组件某段时间内收集的留资信息。
        :type leads_component_id: str
        :param version: 接口版本号。
        :type version: int
        :param start_time: 开始时间。
        :type start_time: Optional[int]
        :param end_time: 结束时间。
        :type end_time: Optional[int]
        :param last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
        :type last_buffer: Optional[str]
        :returns: GetLeadsInfoByComponentIdResponse 对象，包含 user_data、last_buffer、continue_flag。
        :rtype: GetLeadsInfoByComponentIdResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadsinfobycomponentid.md
        """
        return await self._arequest(
            "POST",
            "/channels/leads/get_leads_info_by_component_id",
            json=GetLeadsInfoByComponentIdRequest(
                leads_component_id=leads_component_id,
                start_time=start_time,
                end_time=end_time,
                last_buffer=last_buffer,
                version=version,
            ).to_payload(),
            result_processor=response_parser(GetLeadsInfoByComponentIdResponse),
        )

    @validate_request
    async def get_leads_request_id(
        self, *, leads_component_id: str, last_buffer: Optional[str] = None
    ) -> GetLeadsRequestIdResponse:
        """接口英文名：getleadsrequestid

        该接口用于查询留资组件关联的直播场次请求标识。

        :param leads_component_id: 用于查询某个留资组件的直播列表对应的request_id列表信息。
        :type leads_component_id: str
        :param last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
        :type last_buffer: Optional[str]
        :returns: GetLeadsRequestIdResponse 对象，包含 item、last_buffer、continue_flag。
        :rtype: GetLeadsRequestIdResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadsrequestid.md
        """
        return await self._arequest(
            "POST",
            "/channels/leads/get_leads_request_id",
            json=GetLeadsRequestIdRequest(
                leads_component_id=leads_component_id, last_buffer=last_buffer
            ).to_payload(),
            result_processor=response_parser(GetLeadsRequestIdResponse),
        )

    @validate_request
    async def get_leads_component_promote_record(
        self,
        *,
        leads_component_id: str,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
        last_buffer: Optional[str] = None,
    ) -> GetLeadsComponentPromoteRecordResponse:
        """接口英文名：getleadscomponentpromoterecord

        该接口用于获取留资组件直播推广记录信息详情。

        :param leads_component_id: 用于查询某个留资组件某段时间内的直播推广记录信息。
        :type leads_component_id: str
        :param start_time: 开始时间。
        :type start_time: Optional[int]
        :param end_time: 结束时间。
        :type end_time: Optional[int]
        :param last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
        :type last_buffer: Optional[str]
        :returns: GetLeadsComponentPromoteRecordResponse 对象，包含 record_data、last_buffer、continue_flag。
        :rtype: GetLeadsComponentPromoteRecordResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadscomponentpromoterecord.md
        """
        return await self._arequest(
            "POST",
            "/channels/leads/get_leads_component_promote_record",
            json=GetLeadsComponentPromoteRecordRequest(
                leads_component_id=leads_component_id,
                start_time=start_time,
                end_time=end_time,
                last_buffer=last_buffer,
            ).to_payload(),
            result_processor=response_parser(GetLeadsComponentPromoteRecordResponse),
        )

    @validate_request
    async def get_leads_component_id(
        self, *, last_buffer: Optional[str] = None
    ) -> GetLeadsComponentIdResponse:
        """接口英文名：getleadscomponentid

        该接口用于查询账号的留资组件 ID 列表。

        :param last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
        :type last_buffer: Optional[str]
        :returns: GetLeadsComponentIdResponse 对象，包含 item、last_buffer、continue_flag。
        :rtype: GetLeadsComponentIdResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadscomponentid.md
        """
        return await self._arequest(
            "POST",
            "/channels/leads/get_leads_component_id",
            json=GetLeadsComponentIdRequest(last_buffer=last_buffer).to_payload(),
            result_processor=response_parser(GetLeadsComponentIdResponse),
        )
