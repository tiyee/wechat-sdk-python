from typing import Optional

from pydantic import Field, model_validator

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject
from wechat_sdk.core.models import EmptyResponse as EmptyResponse
from wechat_sdk.pay._resource import one_id


class GetOrganizationsParams(BaseRequest):
    organization_id: Optional[str] = Field(
        None, description="校园刷脸机构 ID，与机构名称二选一"
    )
    organization_name: Optional[str] = Field(
        None, description="校园刷脸机构名称，与机构 ID 二选一"
    )

    @model_validator(mode="after")
    def check_identifier(self):
        one_id(
            organization_id=self.organization_id,
            organization_name=self.organization_name,
        )
        return self


class GetOrganizationsResponse(BaseResponse):
    organization_id: str = Field(description="机构ID")
    organization_name: str = Field(description="机构名称")


class GetUserStudentInfo(BaseResponse):
    class_name: str = Field(description="班级名")


class GetUserStaffInfo(BaseResponse):
    occupation: str = Field(description="职业")


class GetUserResponse(BaseResponse):
    user_id: str = Field(description="刷脸用户ID")
    out_user_id: str = Field(description="商户刷脸用户ID")
    organization_id: str = Field(description="机构ID")
    user_name: str = Field(description="姓名")
    user_type: str = Field(description="用户类型")
    student_info: Optional[GetUserStudentInfo] = Field(None, description="学生信息")
    staff_info: Optional[GetUserStaffInfo] = Field(None, description="职工信息")
    status: str = Field(description="用户状态")
    contract_state: str = Field(description="签约状态")
    face_image_ok: bool = Field(description="人脸图片上传状态")
    contract_id: Optional[str] = Field(None, description="签约ID")


class UpdateUserRequest(BaseRequest):
    user_name: str = Field(description="姓名。")
    user_type: str = Field(description="用户类型。")
    student_info: Optional[JSONObject] = Field(None, description="学生信息。")
    staff_info: Optional[JSONObject] = Field(None, description="职工信息。")
    status: Optional[str] = Field(None, description="状态。")
    phone: Optional[str] = Field(None, description="手机号。")
