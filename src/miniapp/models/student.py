from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class QuickCheckStudentIdentityResponse(BaseResponse):
    bind_status: Optional[int] = Field(
        None, description="绑定状态： 1-未绑定 2-审核中 3-已绑定"
    )
    is_student: Optional[bool] = Field(None, description="用户学生身份绑定状态说明")


class QuickCheckStudentIdentityRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户在业务方下的openid。")
    wx_student_check_code: str = Field(
        alias="wx_studentcheck_code", description="用户授权查询code。"
    )
