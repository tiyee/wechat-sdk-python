from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import JSONObject, JSONValue, StatusResponse


class GetUserInfo3rdResponse(StatusResponse):
    """获取家校访问用户身份的返回字段。"""

    parents: JSONValue = Field(None, description="家长列表")
    students: Optional[list[JSONObject]] = Field(
        None, description="学生所在学校和账号列表"
    )
    device_id: Optional[str] = Field(None, alias="DeviceId", description="移动端设备号")


Getuserinfo3rdResponse = GetUserInfo3rdResponse
