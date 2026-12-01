from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetPermitResponse(StatusResponse):
    """获取客户可建联成员的返回字段。"""

    user_list: JSONValue = Field(None, description="成员ID列表")
    department_list: Optional[list[int]] = Field(
        None,
        description="部门ID列表，可根据部门ID再调用「获取部门成员」接口，以获取部门下的成员ID",
    )
    tag_list: Optional[list[int]] = Field(None, description="标签ID列表")
