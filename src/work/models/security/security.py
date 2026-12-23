"""企业微信安全的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue, StatusResponse


class GetFileOperRecordBody(TypedDict, total=False):
    """查询成员的文件操作记录的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
        user_id_list: 用户 ID 列表。协议字段为 userid_list。
        operation: 操作内容。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    start_time: Required[int]
    end_time: Required[int]
    user_id_list: Annotated[list[str], Field(alias="userid_list")]
    operation: JSONObject
    cursor: str
    limit: int


class GetFileOperRecordResponse(StatusResponse):
    """查询成员的文件操作记录的返回字段.

    Attributes:
        has_more: 是否还有下一页。
        next_cursor: 仅has_more值为true时返回该字段，下一次调用将该值填到cursor字段，以实现分页查询。
        record_list: 记录列表。
    """

    has_more: Optional[bool] = Field(None, description="是否还有更多数据")
    next_cursor: Optional[str] = Field(
        None,
        description="仅has_more值为true时返回该字段，下一次调用将该值填到cursor字段，以实现分页查询",
    )
    record_list: JSONValue = Field(None, description="record_list")


class GetScreenOperRecordBody(TypedDict, total=False):
    """查询成员的截屏及录屏操作记录的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
        user_id_list: 用户 ID 列表。协议字段为 userid_list。
        department_id_list: 部门 ID 列表。
        screen_shot_type: 截屏类型。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    start_time: Required[int]
    end_time: Required[int]
    user_id_list: Annotated[list[str], Field(alias="userid_list")]
    department_id_list: list[int]
    screen_shot_type: int
    cursor: str
    limit: int


class GetScreenOperRecordResponse(StatusResponse):
    """查询成员的截屏及录屏操作记录的返回字段.

    Attributes:
        has_more: 是否还有下一页。
        next_cursor: 仅has_more值为true时返回该字段，下一次调用将该值填到cursor字段，以实现分页查询。
        record_list: 记录列表。
    """

    has_more: Optional[bool] = Field(None, description="是否还有更多数据")
    next_cursor: Optional[str] = Field(
        None,
        description="仅has_more值为true时返回该字段，下一次调用将该值填到cursor字段，以实现分页查询",
    )
    record_list: JSONValue = Field(None, description="record_list")


class GetServerDomainIpResponse(StatusResponse):
    """获取企业微信域名IP信息的返回字段.

    Attributes:
        domain_list: 域名列表。
        ip_list: IP 地址列表。
    """

    domain_list: JSONValue = Field(None, description="domain_list")
    ip_list: JSONValue = Field(None, description="ip_list")
