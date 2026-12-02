# Generated from src/pay/api/business_circle/users/points.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay.models.business_circle.users.points import (
    GetCommitStatusParams,
    GetCommitStatusResponse,
)


class PointsAPI(PayResource):
    @renamed_keywords(openid="open_id", sub_mchid="sub_mch_id", brandid="brand_id")
    @validate_request
    async def get_commit_status(
        self, *, open_id: str, sub_mch_id: Optional[str] = None, brand_id: int
    ) -> GetCommitStatusResponse:
        """接口英文名：GET /v3/businesscircle/users/{openid}/points/commit_status

        该接口用于商圈会员待积分状态查询。

        :param open_id: 用户标识。
        :type open_id: str
        :param sub_mch_id: 子商户号。
        :type sub_mch_id: Optional[str]
        :param brand_id: 品牌ID。
        :type brand_id: int
        :returns: GetCommitStatusResponse 对象中的 points_commit_status 表示商圈会员待积分状态。
        :rtype: GetCommitStatusResponse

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
