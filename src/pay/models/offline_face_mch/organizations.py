"""微信支付刷脸商户机构管理的数据模型."""

from typing import Optional

from pydantic import Field, model_validator

from ....core.models import BaseRequest, BaseResponse, JSONObject
from ....core.models import EmptyResponse as EmptyResponse
from ..._resource import one_id


class GetOrganizationsParams(BaseRequest):
    """查询校园刷脸机构的查询参数.

    Attributes:
        organization_id: 校园刷脸机构 ID，与机构名称二选一。
        organization_name: 校园刷脸机构名称，与机构 ID 二选一。
    """

    organization_id: Optional[str] = Field(
        None, description="校园刷脸机构 ID，与机构名称二选一"
    )
    organization_name: Optional[str] = Field(
        None, description="校园刷脸机构名称，与机构 ID 二选一"
    )

    @model_validator(mode="after")
    def check_identifier(self):
        """校验请求指定的业务标识.

        Returns:
            通过校验的 GetOrganizationsParams 实例。
        """
        one_id(
            organization_id=self.organization_id,
            organization_name=self.organization_name,
        )
        return self


class GetOrganizationsResponse(BaseResponse):
    """查询校园刷脸机构的响应数据.

    Attributes:
        organization_id: 机构ID。
        organization_name: 机构名称。
    """

    organization_id: str = Field(description="机构ID")
    organization_name: str = Field(description="机构名称")


class GetUserStudentInfo(BaseResponse):
    """学生信息.

    Attributes:
        class_name: 班级名。
    """

    class_name: str = Field(description="班级名")


class GetUserStaffInfo(BaseResponse):
    """职工信息.

    Attributes:
        occupation: 职业。
    """

    occupation: str = Field(description="职业")


class GetUserResponse(BaseResponse):
    """查询机构刷脸用户信息的响应数据.

    Attributes:
        user_id: 刷脸用户ID。
        out_user_id: 商户刷脸用户ID。
        organization_id: 机构ID。
        user_name: 姓名。
        user_type: 用户类型。
        student_info: 学生信息。
        staff_info: 职工信息。
        status: 用户状态。
        contract_state: 签约状态。
        face_image_ok: 人脸图片上传状态。
        contract_id: 签约ID。
    """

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
    """修改机构刷脸用户信息的请求参数.

    Attributes:
        user_name: 姓名。
        user_type: 用户类型。
        student_info: 学生信息。
        staff_info: 职工信息。
        status: 状态。
        phone: 手机号。
    """

    user_name: str = Field(description="姓名。")
    user_type: str = Field(description="用户类型。")
    student_info: Optional[JSONObject] = Field(None, description="学生信息。")
    staff_info: Optional[JSONObject] = Field(None, description="职工信息。")
    status: Optional[str] = Field(None, description="状态。")
    phone: Optional[str] = Field(None, description="手机号。")
