from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay.models.businesscircle.user_authorizations import (
    GetAuthorizationParams,
    GetAuthorizationResponse,
)


class UserAuthorizationsAPI(PayResource):
    @validate_request
    def get_authorization(
        self,
        *,
        openid: str,
    ) -> GetAuthorizationResponse:
        """接口英文名：GET /v3/businesscircle/user-authorizations/{openid}

        该接口用于商圈会员积分服务授权查询。

        :param openid: 顾客OpenID。
        :type openid: str
        :returns: GetAuthorizationResponse 对象，包含 openid、authorize_state、authorize_time、deauthorize_time。
        :rtype: GetAuthorizationResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012534848.md
        """
        return self._request(
            "GET",
            f"/v3/businesscircle/user-authorizations/{segment(openid)}",
            params=parse_query(
                GetAuthorizationParams,
                {"appid": self.client._require_credential("app_id")},
            ),
            result_processor=response_parser(GetAuthorizationResponse),
        )
