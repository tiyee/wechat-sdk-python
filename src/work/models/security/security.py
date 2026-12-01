from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue, StatusResponse


class GetFileOperRecordBody(TypedDict, total=False):
    """查询成员的文件操作记录的 JSON 业务字段。"""

    start_time: Required[int]
    end_time: Required[int]
    user_id_list: Annotated[list[JSONValue], Field(alias="userid_list")]
    operation: JSONObject
    cursor: str
    limit: int


class GetFileOperRecordResponse(StatusResponse):
    """查询成员的文件操作记录的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有更多数据")
    next_cursor: Optional[str] = Field(
        None,
        description="仅has_more值为true时返回该字段，下一次调用将该值填到cursor字段，以实现分页查询",
    )
    record_list: JSONValue = Field(None, description="record_list")


class GetScreenOperRecordBody(TypedDict, total=False):
    """查询成员的截屏及录屏操作记录的 JSON 业务字段。"""

    start_time: Required[int]
    end_time: Required[int]
    user_id_list: Annotated[list[JSONValue], Field(alias="userid_list")]
    department_id_list: list[JSONValue]
    screen_shot_type: int
    cursor: str
    limit: int


class GetScreenOperRecordResponse(StatusResponse):
    """查询成员的截屏及录屏操作记录的返回字段。"""

    has_more: Optional[bool] = Field(None, description="是否还有更多数据")
    next_cursor: Optional[str] = Field(
        None,
        description="仅has_more值为true时返回该字段，下一次调用将该值填到cursor字段，以实现分页查询",
    )
    record_list: JSONValue = Field(None, description="record_list")


class GetServerDomainIpResponse(StatusResponse):
    """获取企业微信域名IP信息的返回字段。"""

    domain_list: JSONValue = Field(None, description="domain_list")
    ip_list: JSONValue = Field(None, description="ip_list")
