# Generated from src/miniapp/api/ad.py by tools/generate_aio_api.py.
import secrets
import time
from typing import Any, Callable, List, Optional

from ...core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ...core.responses import (
    ResultT,
    response_parser,
)
from ..models.ad import (
    AddUserActionRequest,
    AddUserActionSetRequest,
    AdvertisingRequestParams,
    AdvertisingResponse,
    GetUserActionSetReportsParams,
    GetUserActionSetsParams,
)
from ..security import _json
from ._base import MiniAppAPI


class AdAPI(MiniAppAPI):
    @renamed_keywords(type="business_type")
    @validate_request
    async def add_user_action_set(
        self,
        business_type: str,
        name: str,
        *,
        account_id: Optional[int] = None,
        version: str = "v1.0",
        timestamp: Optional[int] = None,
        nonce: Optional[str] = None,
        description: Optional[str] = None,
        wechat_app_id: Optional[str] = None,
    ) -> AdvertisingResponse:
        """接口英文名：ad.addUserActionSet

        该接口用于创建广告行为数据源。

        :param business_type: 业务类型。
        :type business_type: str
        :param name: 广告数据源名称。
        :type name: str
        :param account_id: 广告账号 ID。
        :type account_id: Optional[int]
        :param version: 广告接口版本号。
        :type version: str
        :param timestamp: 请求的 Unix 时间戳（秒）。
        :type timestamp: Optional[int]
        :param nonce: 请求随机串。
        :type nonce: Optional[str]
        :param description: 广告数据源说明。
        :type description: Optional[str]
        :param wechat_app_id: 关联的微信应用 AppID。
        :type wechat_app_id: Optional[str]
        :returns: AdvertisingResponse 对象。ret、code 和 message 记录平台状态，业务数据位于 data（Optional[dict[str, JSONValue]]）。
        :rtype: AdvertisingResponse

        适用账号：已接入微信广告的小程序。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/ad/Advertisement_creation_data_source.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/ad/Advertisement_creation_data_source.md
        """
        return await self._advertising(
            "POST",
            "/marketing/user_action_sets/add",
            params=parse_query(
                AdvertisingRequestParams,
                {"version": version, "timestamp": timestamp, "nonce": nonce},
            ),
            json=AddUserActionSetRequest(
                type=business_type,
                name=name,
                description=description,
                wechat_app_id=wechat_app_id,
                account_id=account_id,
            ).to_payload(),
            result_processor=response_parser(AdvertisingResponse),
        )

    @renamed_keywords(type="business_types")
    @validate_request
    async def get_user_action_sets(
        self,
        *,
        account_id: Optional[int] = None,
        version: str = "v1.0",
        timestamp: Optional[int] = None,
        nonce: Optional[str] = None,
        user_action_set_id: Optional[int] = None,
        wechat_app_id: Optional[str] = None,
        business_types: Optional[List[str]] = None,
        name: Optional[str] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        fields: Optional[List[str]] = None,
    ) -> AdvertisingResponse:
        """接口英文名：ad.getUserActionSets

        该接口用于按数据源 ID、名称或类型分页查询广告行为数据源。

        :param account_id: 广告账号 ID。
        :type account_id: Optional[int]
        :param version: 广告接口版本号。
        :type version: str
        :param timestamp: 请求的 Unix 时间戳（秒）。
        :type timestamp: Optional[int]
        :param nonce: 请求随机串。
        :type nonce: Optional[str]
        :param user_action_set_id: 广告行为数据源 ID。
        :type user_action_set_id: Optional[int]
        :param wechat_app_id: 关联的微信应用 AppID。
        :type wechat_app_id: Optional[str]
        :param business_types: 业务类型。
        :type business_types: Optional[List[str]]
        :param name: 广告数据源名称。
        :type name: Optional[str]
        :param page: 分页页码。
        :type page: Optional[int]
        :param page_size: 每页记录数。
        :type page_size: Optional[int]
        :param fields: 希望返回的业务字段。
        :type fields: Optional[List[str]]
        :returns: AdvertisingResponse 对象。ret、code 和 message 记录平台状态，业务数据位于 data（Optional[dict[str, JSONValue]]）。
        :rtype: AdvertisingResponse

        适用账号：已接入微信广告的小程序。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/ad/Advertising_data_source_query.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/ad/Advertising_data_source_query.md
        """
        return await self._advertising(
            "GET",
            "/marketing/user_action_sets/get",
            params=parse_query(
                GetUserActionSetsParams,
                {
                    "version": version,
                    "timestamp": timestamp,
                    "nonce": nonce,
                    "user_action_set_id": user_action_set_id,
                    "account_id": account_id,
                    "wechat_app_id": wechat_app_id,
                    "type": business_types,
                    "name": name,
                    "page": page,
                    "page_size": page_size,
                    "fields": fields,
                },
            ),
            result_processor=response_parser(AdvertisingResponse),
        )

    @validate_request
    async def get_user_action_set_reports(
        self,
        user_action_set_id: int,
        *,
        account_id: Optional[int] = None,
        version: str = "v1.0",
        timestamp: Optional[int] = None,
        nonce: Optional[str] = None,
        date_range: Optional[JSON] = None,
        time_granularity: Optional[str] = None,
        aggregation: Optional[str] = None,
        fields: Optional[List[str]] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> AdvertisingResponse:
        """接口英文名：ad.getUserActionSetReports

        该接口用于查询广告行为数据源报表。

        :param user_action_set_id: 广告行为数据源 ID。
        :type user_action_set_id: int
        :param account_id: 广告账号 ID。
        :type account_id: Optional[int]
        :param version: 广告接口版本号。
        :type version: str
        :param timestamp: 请求的 Unix 时间戳（秒）。
        :type timestamp: Optional[int]
        :param nonce: 请求随机串。
        :type nonce: Optional[str]
        :param date_range: 日期范围对象，start_date 和 end_date 为 YYYY-MM-DD 格式的字符串。
        :type date_range: Optional[JSON]
        :param time_granularity: 报表的时间粒度。
        :type time_granularity: Optional[str]
        :param aggregation: 报表聚合维度。
        :type aggregation: Optional[str]
        :param fields: 希望返回的业务字段。
        :type fields: Optional[List[str]]
        :param page: 分页页码。
        :type page: Optional[int]
        :param page_size: 每页记录数。
        :type page_size: Optional[int]
        :returns: AdvertisingResponse 对象。ret、code 和 message 记录平台状态，业务数据位于 data（Optional[dict[str, JSONValue]]）。
        :rtype: AdvertisingResponse

        适用账号：已接入微信广告的小程序。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/ad/Advertising_data_source_report_query.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/ad/Advertising_data_source_report_query.md
        """
        return await self._advertising(
            "GET",
            "/marketing/user_action_set_reports/get",
            params=parse_query(
                GetUserActionSetReportsParams,
                {
                    "version": version,
                    "timestamp": timestamp,
                    "nonce": nonce,
                    "user_action_set_id": user_action_set_id,
                    "account_id": account_id,
                    "date_range": date_range,
                    "time_granularity": time_granularity,
                    "aggregation": aggregation,
                    "fields": fields,
                    "page": page,
                    "page_size": page_size,
                },
            ),
            result_processor=response_parser(AdvertisingResponse),
        )

    @validate_request
    async def add_user_action(
        self,
        actions: List[JSON],
        user_action_set_id: int,
        *,
        account_id: Optional[int] = None,
        version: str = "v1.0",
        timestamp: Optional[int] = None,
        nonce: Optional[str] = None,
    ) -> AdvertisingResponse:
        """接口英文名：ad.addUserAction

        该接口用于回传广告转化行为数据。

        :param actions: 本次回传的广告行为记录。
        :type actions: List[JSON]
        :param user_action_set_id: 广告行为数据源 ID。
        :type user_action_set_id: int
        :param account_id: 广告账号 ID。
        :type account_id: Optional[int]
        :param version: 广告接口版本号。
        :type version: str
        :param timestamp: 请求的 Unix 时间戳（秒）。
        :type timestamp: Optional[int]
        :param nonce: 请求随机串。
        :type nonce: Optional[str]
        :returns: AdvertisingResponse 对象。ret、code 和 message 记录平台状态，业务数据位于 data（Optional[dict[str, JSONValue]]）。
        :rtype: AdvertisingResponse

        适用账号：已接入微信广告的小程序。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/ad/Return_advertising_data.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/ad/Return_advertising_data.md
        """
        return await self._advertising(
            "POST",
            "/marketing/user_actions/add",
            params=parse_query(
                AdvertisingRequestParams,
                {"version": version, "timestamp": timestamp, "nonce": nonce},
            ),
            json=AddUserActionRequest(
                actions=actions,
                user_action_set_id=user_action_set_id,
                account_id=account_id,
            ).to_payload(),
            result_processor=response_parser(AdvertisingResponse),
        )

    async def _advertising(
        self,
        method: str,
        path: str,
        *,
        params: JSON,
        result_processor: Callable[[JSON], ResultT],
        **options: Any,
    ) -> ResultT:
        if "timestamp" not in params:
            params["timestamp"] = int(time.time())
        if "nonce" not in params:
            params["nonce"] = secrets.token_hex(12)
        query = {
            k: _json(v).decode() if isinstance(v, (list, dict)) else v
            for k, v in params.items()
        }
        return await self._arequest(
            method, path, params=query, result_processor=result_processor, **options
        )
