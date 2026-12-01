from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetBillListBody(TypedDict, total=False):
    """获取代支付流水的 JSON 业务字段。"""

    begin_time: Required[JSONValue]
    end_time: Required[JSONValue]
    auth_corp_id: Required[Annotated[JSONValue, Field(alias="auth_corpid")]]
    cursor: JSONValue
    limit: JSONValue


class GetBillListResponse(StatusResponse):
    """获取代支付流水的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段",
    )
    bill_list: JSONValue = Field(None, description="代支付流水记录列表")
