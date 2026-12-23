"""企业微信服务商获客助手的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue, StatusResponse


class GetBillListBody(TypedDict, total=False):
    """获取代支付流水的 JSON 业务字段.

    Attributes:
        begin_time: 开始时间。
        end_time: 结束时间。
        auth_corp_id: 授权企业 ID。协议字段为 auth_corpid。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    begin_time: Required[int]
    end_time: Required[int]
    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    cursor: str
    limit: int


class GetBillListResponse(StatusResponse):
    """获取代支付流水的返回字段.

    Attributes:
        next_cursor: 分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段。
        bill_list: 代支付流水记录列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段",
    )
    bill_list: JSONValue = Field(None, description="代支付流水记录列表")
