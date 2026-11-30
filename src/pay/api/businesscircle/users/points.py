from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay.models.businesscircle.users.points import (
    GetCommitStatusParams,
    GetCommitStatusResponse,
)


class PointsAPI(PayResource):
    @validate_request
    def get_commit_status(
        self, *, openid: str, sub_mchid: Optional[str] = None, brandid: int
    ) -> GetCommitStatusResponse:
        """接口英文名：GET /v3/businesscircle/users/{openid}/points/commit_status

        该接口用于商圈会员待积分状态查询。

        :param openid: 用户标识。
        :type openid: str
        :param sub_mchid: 子商户号。
        :type sub_mchid: Optional[str]
        :param brandid: 品牌ID。
        :type brandid: int
        :returns: GetCommitStatusResponse 对象中的 points_commit_status 表示商圈会员待积分状态。
        :rtype: GetCommitStatusResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012534994.md
        """
        return self._request(
            "GET",
            f"/v3/businesscircle/users/{segment(openid)}/points/commit_status",
            params=parse_query(
                GetCommitStatusParams,
                {
                    "sub_mchid": sub_mchid,
                    "brandid": brandid,
                    "appid": self.client._require_credential("app_id"),
                },
            ),
            result_processor=response_parser(GetCommitStatusResponse),
        )
