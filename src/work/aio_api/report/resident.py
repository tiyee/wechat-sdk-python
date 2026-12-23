# Generated from src/work/api/report/resident.py by tools/generate_aio_api.py.
"""企业微信事件上报居民接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.report.resident import (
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
from .. import WorkAPI


class ResidentAPI(WorkAPI):
    """企业微信事件上报居民接口."""

    async def category_statistic(
        self, **fields: Unpack[CategoryStatisticBody]
    ) -> CategoryStatisticResponse:
        """接口英文名：category_statistic.

        该接口用于获取上报事件分类统计。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[CategoryStatisticBody]): 按 CategoryStatisticBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CategoryStatisticResponse: 包含 dashboard_list。

        Notes:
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
        """接口英文名：get_corp_status.

        该接口用于获取单位居民上报数据统计。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetCorpStatusBody]): 按 GetCorpStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetCorpStatusResponse: 包含 processing、added_today、solved_today、pending 等业务字段。

        Notes:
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
        """接口英文名：get_grid_info.

        该接口用于获取配置的网格及网格负责人。

        代开发应用、第三方应用暂不支持此接口。

        Returns:
            GetGridInfoResponse: 包含 grid_list。

        Notes:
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
        """接口英文名：get_order_info.

        该接口用于获取居民上报的事件详情信息。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetOrderInfoBody]): 必填参数为 order_id。按 GetOrderInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetOrderInfoResponse: 包含 order_info。

        Notes:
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
        """接口英文名：get_order_list.

        该接口用于获取居民上报事件列表。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetOrderListBody]): 按 GetOrderListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetOrderListResponse: 包含 next_cursor、order_list。

        Notes:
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
        """接口英文名：get_user_status.

        该接口用于获取个人居民上报数据统计。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetUserStatusBody]): 必填参数为 user_id。按 GetUserStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserStatusResponse: 包含 processing、added_today、solved_today、pending。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93516
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/resident/get_user_status",
            json=self._checked_body(GetUserStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetUserStatusResponse),
        )
