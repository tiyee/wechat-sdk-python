from pydantic import Field

from wechat_sdk.core.models import JSONValue, StatusResponse


class SendResponse(StatusResponse):
    """发送「学校通知」的返回字段。"""

    invalid_parent_userid: JSONValue = Field(None, description="invalid_parent_userid")
    invalid_student_userid: JSONValue = Field(
        None, description="invalid_student_userid"
    )
    invalid_party: JSONValue = Field(None, description="invalid_party")
