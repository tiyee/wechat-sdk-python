# Generated from src/miniapp/api/transaction_guarantee/basic.py by tools/generate_aio_api.py.
"""小程序交易保障基础服务接口."""

from ....core.request import parse_query, validate_request
from ....core.responses import response_parser
from ...models.transaction_guarantee.basic import (
    GetGuaranteeStatusResponse,
    GetPenaltyListParams,
    GetPenaltyListResponse,
)
from .._base import MiniAppAPI


class BasicAPI(MiniAppAPI):
    """小程序交易保障基础服务接口."""

    @validate_request
    async def get_guarantee_status(self) -> GetGuaranteeStatusResponse:
        """接口英文名：GetGuaranteeStatus.

        该接口用于获取交易保障标状态。

        Returns:
            GetGuaranteeStatusResponse: 包含 is_actived、msg、reasons。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/basic/api_getguaranteestatus.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/basic/api_getguaranteestatus.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/wxamptrade/get_guarantee_status",
            result_processor=response_parser(GetGuaranteeStatusResponse),
        )

    @validate_request
    async def get_penalty_list(self, offset: int, limit: int) -> GetPenaltyListResponse:
        """接口英文名：GetPenaltyList.

        该接口用于获取小程序交易体验分违规记录。

        Args:
            offset (int): 获取从第offset条开始的limit条记录（序号从 0 开始），最大不超过总记录数。
            limit (int): 获取从第offset条开始的limit条记录（序号从 0 开始），最大不超过 100。

        Returns:
            GetPenaltyListResponse: 包含 appeal_list、current_score、total_num。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/basic/api_getpenaltylist.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/basic/api_getpenaltylist.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/wxamptrade/get_penalty_list",
            params=parse_query(
                GetPenaltyListParams, {"offset": offset, "limit": limit}
            ),
            result_processor=response_parser(GetPenaltyListResponse),
        )
