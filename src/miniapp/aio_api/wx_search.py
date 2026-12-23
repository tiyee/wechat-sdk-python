# Generated from src/miniapp/api/wx_search.py by tools/generate_aio_api.py.
"""小程序搜索接口."""

from typing import List

from ...core.request import JSON, validate_request
from ...core.responses import response_parser
from ..models.wx_search import (
    StatusResponse,
    SubmitPagesRequest,
)
from ._base import MiniAppAPI


class WxSearchAPI(MiniAppAPI):
    """小程序搜索接口."""

    @validate_request
    async def submit_pages(self, pages: List[JSON]) -> StatusResponse:
        """接口英文名：submitpages.

        该接口用于搜一搜数据推送。

        Args:
            pages (List[JSON]): 请求提交的小程序页面信息数组，一次可提交多个页面的信息。
                每个元素使用以下字段。

                - path（str，以pages/开头的小程序页面路径）
                - query（str，小程序页面请求参数）
                - data_list（对象列表，小程序页面的数据，一个页面可以同时提交多个结构化信息）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：小程序。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/wxsearch/api_submitpages.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/wxsearch/api_submitpages.md
        """
        return await self._arequest(
            "POST",
            "/wxa/search/wxaapi_submitpages",
            json=SubmitPagesRequest(pages=pages).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
