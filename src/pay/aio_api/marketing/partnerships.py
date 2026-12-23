# Generated from src/pay/api/marketing/partnerships.py by tools/generate_aio_api.py.
"""微信支付营销合作关系接口."""

from typing import Optional

from ....core.request import parse_query, validate_request
from ....core.responses import response_parser
from ..._resource import JSON, PayResource
from ...models.marketing.partnerships import (
    BuildRequest,
    BuildResponse,
    GetPartnershipsParams,
    GetPartnershipsResponse,
)


class PartnershipsAPI(PayResource):
    """微信支付营销合作关系接口."""

    @validate_request
    async def build(
        self, *, idempotency_key: str, partner: JSON, authorized_data: JSON
    ) -> BuildResponse:
        """接口英文名：POST /v3/marketing/partnerships/build.

        该接口用于建立合作关系。

        Args:
            idempotency_key (str): 标识同一次业务请求的幂等键。
            partner (JSON): 合作方信息。

                - type（str，合作方类别）
                - appid（str，合作方Appid）
                - merchant_id（str，合作方商户ID）
            authorized_data (JSON): 被授权数据。

                - business_type（str，授权业务类别）
                - stock_id（str，授权批次ID）

        Returns:
            BuildResponse: 包含 partner、authorized_data、state、build_time 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012380498.md
        """
        return await self._arequest(
            "POST",
            "/v3/marketing/partnerships/build",
            headers={"Idempotency-Key": idempotency_key},
            json=BuildRequest(
                partner=partner, authorized_data=authorized_data
            ).to_payload(),
            result_processor=response_parser(BuildResponse),
        )

    @validate_request
    async def get_partnerships(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        partner: Optional[JSON] = None,
        authorized_data: JSON,
    ) -> GetPartnershipsResponse:
        """接口英文名：GET /v3/marketing/partnerships.

        该接口用于查询合作关系列表。

        Args:
            limit (Optional[int]): 分页大小。
            offset (Optional[int]): 分页页码。
            partner (Optional[JSON]): 合作方信息。

                - type（str，合作方类别）
                - appid（str，合作方Appid）
                - merchant_id（str，合作方商户ID）
            authorized_data (JSON): 被授权数据。

                - business_type（str，授权业务类别）
                - stock_id（str，授权批次ID）

        Returns:
            GetPartnershipsResponse: 包含 data、offset、limit、total_count。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012380536.md
        """
        return await self._arequest(
            "GET",
            "/v3/marketing/partnerships",
            params=parse_query(
                GetPartnershipsParams,
                {
                    "limit": limit,
                    "offset": offset,
                    "partner": partner,
                    "authorized_data": authorized_data,
                },
            ),
            result_processor=response_parser(GetPartnershipsResponse),
        )
