from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.student import (
    QuickCheckStudentIdentityRequest,
    QuickCheckStudentIdentityResponse,
)


class StudentAPI(MiniAppAPI):
    @validate_request
    def quickcheckstudentidentity(
        self, openid: str, wx_studentcheck_code: str
    ) -> AccountResponse[QuickCheckStudentIdentityResponse]:
        """接口英文名：quickCheckStudentIdentity

        该接口用于使用授权查询码核验用户的学生身份。

        :param openid: 用户在业务方下的openid。
        :type openid: str
        :param wx_studentcheck_code: 用户授权查询code。
        :type wx_studentcheck_code: str
        :returns: QuickCheckStudentIdentityResponse 对象，包含 bind_status、is_student。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QuickCheckStudentIdentityResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/student/api_quickcheckstudentidentity.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/student/api_quickcheckstudentidentity.md
        """
        return self._request(
            "POST",
            "/intp/quickcheckstudentidentity",
            json=QuickCheckStudentIdentityRequest(
                openid=openid, wx_studentcheck_code=wx_studentcheck_code
            ).to_payload(),
            result_processor=account_response_parser(QuickCheckStudentIdentityResponse),
        )
