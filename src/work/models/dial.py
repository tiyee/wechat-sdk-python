"""企业微信通话的数据模型."""

from pydantic import Field
from typing_extensions import TypedDict

from ...core.models import JSONValue, StatusResponse


class GetDialRecordBody(TypedDict, total=False):
    """获取公费电话拨打记录的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
        offset: 分页偏移量。
        limit: 每页返回数量上限。
    """

    start_time: int
    end_time: int
    offset: int
    limit: int


class GetDialRecordResponse(StatusResponse):
    """获取公费电话拨打记录的返回字段.

    Attributes:
        record: 记录。
    """

    record: JSONValue = Field(None, description="record")
