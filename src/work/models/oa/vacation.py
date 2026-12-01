from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetcorpconfResponse(StatusResponse):
    """获取企业假期管理配置的返回字段。"""

    lists: Optional[list[JSONObject]] = Field(None, description="假期列表")


class GetuservacationquotaBody(TypedDict, total=False):
    """获取成员假期余额的 JSON 业务字段。"""

    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetuservacationquotaResponse(StatusResponse):
    """获取成员假期余额的返回字段。"""

    lists: Optional[list[JSONObject]] = Field(None, description="假期列表")


class SetoneuserquotaBody(TypedDict, total=False):
    """修改成员假期余额的 JSON 业务字段。"""

    user_id: Required[Annotated[str, Field(alias="userid")]]
    vacation_id: Required[int]
    left_duration: Required[Annotated[int, Field(alias="leftduration")]]
    time_attr: Required[int]
    remarks: str
