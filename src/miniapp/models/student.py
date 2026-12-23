"""小程序学生身份的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse
from ...core.models import StatusResponse as StatusResponse


class QuickCheckStudentIdentityResponse(BaseResponse):
    """使用授权查询码核验用户的学生身份的响应数据.

    Attributes:
        bind_status: 绑定状态： 1-未绑定 2-审核中 3-已绑定。
        is_student: 用户学生身份绑定状态说明。
    """

    bind_status: Optional[int] = Field(
        None, description="绑定状态： 1-未绑定 2-审核中 3-已绑定"
    )
    is_student: Optional[bool] = Field(None, description="用户学生身份绑定状态说明")


class QuickCheckStudentIdentityRequest(BaseRequest):
    """使用授权查询码核验用户的学生身份的请求参数.

    Attributes:
        open_id: 用户在业务方下的openid。
        wx_student_check_code: 用户授权查询code。协议字段为 wx_studentcheck_code。
    """

    open_id: str = Field(alias="openid", description="用户在业务方下的openid。")
    wx_student_check_code: str = Field(
        alias="wx_studentcheck_code", description="用户授权查询code。"
    )
