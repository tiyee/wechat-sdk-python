from pydantic import Field
from typing_extensions import TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetDialRecordBody(TypedDict, total=False):
    """获取公费电话拨打记录的 JSON 业务字段。"""

    start_time: JSONValue
    end_time: JSONValue
    offset: JSONValue
    limit: JSONValue


class GetDialRecordResponse(StatusResponse):
    """获取公费电话拨打记录的返回字段。"""

    record: JSONValue = Field(None, description="record")
