# Generated from src/official_account/api/we_data/api.py by tools/generate_aio_api.py.
"""公众号数据统计接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.we_data.api import (
    GetInterfaceSummaryHourRequest,
    GetInterfaceSummaryHourResponse,
    GetInterfaceSummaryRequest,
    GetInterfaceSummaryResponse,
)
from .._base import OfficialAccountAPI


class InterfaceDataAPI(OfficialAccountAPI):
    """公众号数据统计接口."""

    @validate_request
    async def get_interface_summary(
        self, begin_date: str, end_date: str
    ) -> GetInterfaceSummaryResponse:
        """接口英文名：getinterfacesummary.

        该接口用于查询指定日期内被动回复接口的调用次数、失败次数和耗时。

        Args:
            begin_date (str): 起始日期(YYYY-MM-DD格式)。
            end_date (str): 结束日期(最大时间跨度30天)。

        Returns:
            GetInterfaceSummaryResponse: list 属性可为 GetInterfaceSummaryList 对象或其列表，缺省为 None。
                每项可读取 ref_date（数据的日期）、callback_count（通过服务器配置地址获得消息后，被动回复用户消息的次数）、fail_count（上述动作的失败次数）、total_time_cost（总耗时，除以callback_count即为平均耗时）。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummary.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummary.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/api/api_getinterfacesummary.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/api/api_getinterfacesummary.md
        """
        return await self._arequest(
            "POST",
            "/datacube/getinterfacesummary",
            json=GetInterfaceSummaryRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetInterfaceSummaryResponse),
        )

    @validate_request
    async def get_interface_summary_hour(
        self, begin_date: str, end_date: str
    ) -> GetInterfaceSummaryHourResponse:
        """接口英文名：getinterfacesummaryhour.

        该接口用于按小时查询被动回复接口的调用次数、失败次数和耗时。

        Args:
            begin_date (str): 查询起始日期。
            end_date (str): 查询结束日期。

        Returns:
            GetInterfaceSummaryHourResponse: list 属性可为 GetInterfaceSummaryHourList 对象或其列表，缺省为 None。
                每项可读取 ref_date（数据的日期）、ref_hour（数据的小时）、callback_count（通过服务器配置地址获得消息后，被动回复用户消息的次数）、fail_count（上述动作的失败次数）。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            按官方请求示例发送起止日期。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummaryhour.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummaryhour.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/api/api_getinterfacesummaryhour.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/api/api_getinterfacesummaryhour.md
        """
        return await self._arequest(
            "POST",
            "/datacube/getinterfacesummaryhour",
            json=GetInterfaceSummaryHourRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetInterfaceSummaryHourResponse),
        )
