# Generated from src/pay/api/business_circle/users/points.py by tools/generate_aio_api.py.
"""微信支付用户积分接口."""

from typing import Optional

from .....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from .....core.responses import response_parser
from ...._resource import PayResource, segment
from ....models.business_circle.users.points import (
    GetCommitStatusParams,
    GetCommitStatusResponse,
)


class PointsAPI(PayResource):
    """微信支付用户积分接口."""

    @renamed_keywords(openid="open_id", sub_mchid="sub_mch_id", brandid="brand_id")
    @validate_request
    async def get_commit_status(
        self, *, open_id: str, sub_mch_id: Optional[str] = None, brand_id: int
    ) -> GetCommitStatusResponse:
        """接口英文名：GET /v3/businesscircle/users/{openid}/points/commit_status.

        该接口用于商圈会员待积分状态查询。

        Args:
            open_id (str): 用户标识。
            sub_mch_id (Optional[str]): 子商户号。
            brand_id (int): 品牌ID。

        Returns:
            GetCommitStatusResponse: points_commit_status 表示商圈会员待积分状态。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012534994.md
        """
        return await self._arequest(
            "GET",
            f"/v3/businesscircle/users/{segment(open_id)}/points/commit_status",
            params=parse_query(
                GetCommitStatusParams,
                {
                    "sub_mchid": sub_mch_id,
                    "brandid": brand_id,
                    "appid": self.client._require_credential("app_id"),
                },
            ),
            result_processor=response_parser(GetCommitStatusResponse),
        )
