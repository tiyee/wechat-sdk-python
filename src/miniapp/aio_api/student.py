# Generated from src/miniapp/api/student.py by tools/generate_aio_api.py.
"""小程序学生身份接口."""

from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.student import (
    QuickCheckStudentIdentityRequest,
    QuickCheckStudentIdentityResponse,
)
from ._base import MiniAppAPI


class StudentAPI(MiniAppAPI):
    """小程序学生身份接口."""

    @renamed_keywords(openid="open_id", wx_studentcheck_code="wx_student_check_code")
    @validate_request
    async def quick_check_student_identity(
        self, open_id: str, wx_student_check_code: str
    ) -> QuickCheckStudentIdentityResponse:
        """接口英文名：quickCheckStudentIdentity.

        该接口用于使用授权查询码核验用户的学生身份。

        Args:
            open_id (str): 用户在业务方下的openid。
            wx_student_check_code (str): 用户授权查询code。

        Returns:
            QuickCheckStudentIdentityResponse: 包含 bind_status、is_student。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/student/api_quickcheckstudentidentity.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/student/api_quickcheckstudentidentity.md
        """
        return await self._arequest(
            "POST",
            "/intp/quickcheckstudentidentity",
            json=QuickCheckStudentIdentityRequest(
                openid=open_id, wx_studentcheck_code=wx_student_check_code
            ).to_payload(),
            result_processor=response_parser(QuickCheckStudentIdentityResponse),
        )
