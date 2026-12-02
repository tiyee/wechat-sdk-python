# Generated from src/work/api/report/resident.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.report.resident import (
    CategoryStatisticBody,
    CategoryStatisticResponse,
    GetCorpStatusBody,
    GetCorpStatusResponse,
    GetGridInfoResponse,
    GetOrderInfoBody,
    GetOrderInfoResponse,
    GetOrderListBody,
    GetOrderListResponse,
    GetUserStatusBody,
    GetUserStatusResponse,
)


class ResidentAPI(WorkAPI):
    async def category_statistic(
        self, **fields: Unpack[CategoryStatisticBody]
    ) -> CategoryStatisticResponse:
        """接口英文名：category_statistic

        该接口用于获取上报事件分类统计。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CategoryStatisticBody]
        :returns: CategoryStatisticResponse 对象，保留微信返回的业务字段。
        :rtype: CategoryStatisticResponse

        https://developer.work.weixin.qq.com/document/path/93517
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/resident/category_statistic",
            json=wire_body(CategoryStatisticBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CategoryStatisticResponse),
        )

    async def get_corp_status(
        self, **fields: Unpack[GetCorpStatusBody]
    ) -> GetCorpStatusResponse:
        """接口英文名：get_corp_status

        该接口用于获取单位居民上报数据统计。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCorpStatusBody]
        :returns: GetCorpStatusResponse 对象，保留微信返回的业务字段。
        :rtype: GetCorpStatusResponse

        https://developer.work.weixin.qq.com/document/path/93515
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/resident/get_corp_status",
            json=wire_body(GetCorpStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetCorpStatusResponse),
        )

    async def get_grid_info(self) -> GetGridInfoResponse:
        """接口英文名：get_grid_info

        该接口用于获取配置的网格及网格负责人。

        代开发应用、第三方应用暂不支持此接口。

        :returns: GetGridInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetGridInfoResponse

        https://developer.work.weixin.qq.com/document/path/93514
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/report/resident/get_grid_info",
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetGridInfoResponse),
        )

    async def get_order_info(
        self, **fields: Unpack[GetOrderInfoBody]
    ) -> GetOrderInfoResponse:
        """接口英文名：get_order_info

        该接口用于获取居民上报的事件详情信息。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetOrderInfoBody]
        :returns: GetOrderInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetOrderInfoResponse

        https://developer.work.weixin.qq.com/document/path/93519
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/resident/get_order_info",
            json=self._checked_body(GetOrderInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetOrderInfoResponse),
        )

    async def get_order_list(
        self, **fields: Unpack[GetOrderListBody]
    ) -> GetOrderListResponse:
        """接口英文名：get_order_list

        该接口用于获取居民上报事件列表。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetOrderListBody]
        :returns: GetOrderListResponse 对象，保留微信返回的业务字段。
        :rtype: GetOrderListResponse

        https://developer.work.weixin.qq.com/document/path/93518
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/resident/get_order_list",
            json=wire_body(GetOrderListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetOrderListResponse),
        )

    async def get_user_status(
        self, **fields: Unpack[GetUserStatusBody]
    ) -> GetUserStatusResponse:
        """接口英文名：get_user_status

        该接口用于获取个人居民上报数据统计。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserStatusBody]
        :returns: GetUserStatusResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserStatusResponse

        https://developer.work.weixin.qq.com/document/path/93516
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/resident/get_user_status",
            json=self._checked_body(GetUserStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetUserStatusResponse),
        )
