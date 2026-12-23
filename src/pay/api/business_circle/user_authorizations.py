"""微信支付智慧商圈用户授权接口."""

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ..._resource import PayResource, segment
from ...models.business_circle.user_authorizations import (
    GetAuthorizationParams,
    GetAuthorizationResponse,
)


class UserAuthorizationsAPI(PayResource):
    """微信支付智慧商圈用户授权接口."""

    @renamed_keywords(openid="open_id")
    @validate_request
    def get_authorization(
        self,
        *,
        open_id: str,
    ) -> GetAuthorizationResponse:
        """接口英文名：GET /v3/businesscircle/user-authorizations/{openid}.

        该接口用于商圈会员积分服务授权查询。

        Args:
            open_id (str): 顾客OpenID。

        Returns:
            GetAuthorizationResponse: 包含 open_id、authorize_state、authorize_time、deauthorize_time。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012534848.md
        """
        return self._request(
            "GET",
            f"/v3/businesscircle/user-authorizations/{segment(open_id)}",
            params=parse_query(
                GetAuthorizationParams,
                {"appid": self.client._require_credential("app_id")},
            ),
            result_processor=response_parser(GetAuthorizationResponse),
        )
