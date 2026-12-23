"""小程序 B2B 支付通知的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ....core.models import StatusResponse as StatusResponse


class GetRetailMessageListDataLine(BaseResponse):
    """数据条目.

    Attributes:
        msg_id: 消息id。
        msg_type: 消息类型。
        date: 消息日期。
        msg_time: 消息发送时间。
        send_uv: 发送人数。
        entry_uv: 进入人数。
        business_msg_id: 自定义msg_id。
    """

    msg_id: Optional[int] = Field(None, description="消息id")
    msg_type: Optional[int] = Field(None, description="消息类型")
    date: Optional[str] = Field(None, description="消息日期")
    msg_time: Optional[str] = Field(None, description="消息发送时间")
    send_uv: Optional[JSONNumber] = Field(None, description="发送人数")
    entry_uv: Optional[JSONNumber] = Field(None, description="进入人数")
    business_msg_id: Optional[str] = Field(None, description="自定义msg_id")


class GetRetailMessageListResponse(BaseResponse):
    """查询门店助手消息的下发效果的响应数据.

    Attributes:
        total_num: 查询到数据总数。
        data_line: 数据列表。
    """

    total_num: Optional[int] = Field(None, description="查询到数据总数")
    data_line: Optional[list[GetRetailMessageListDataLine]] = Field(
        None, description="数据列表"
    )


class GetRetailMessageListRequest(BaseRequest):
    """查询门店助手消息的下发效果的请求参数.

    Attributes:
        start: 分页起始位置，从0开始计数，用于分页查询，默认值为0。
        offset: 每页返回的数据条数上限，最大值为1000，默认值为20。
        begin_date: 开始时间，格式为“xxxx-yy-zz”的字符串，例如：“2024-08-01”。
        end_date: 结束时间，格式为“xxxx-yy-zz”的字符串，例如：“2024-08-10”。
    """

    start: Optional[int] = Field(
        0, ge=0, description="分页起始位置，从0开始计数，用于分页查询，默认值为0。"
    )
    offset: Optional[int] = Field(
        20, le=1000, description="每页返回的数据条数上限，最大值为1000，默认值为20。"
    )
    begin_date: str = Field(
        description="开始时间，格式为“xxxx-yy-zz”的字符串，例如：“2024-08-01”。"
    )
    end_date: str = Field(
        description="结束时间，格式为“xxxx-yy-zz”的字符串，例如：“2024-08-10”。"
    )


class RetailNotifyBusinessRequest(BaseRequest):
    """模板消息列表及下发的请求参数.

    Attributes:
        type: 枚举值参考B2b门店助手模板消息汇总列表。
        to_user_list: 门店负责人openid列表，最多一次发送200个openid。
        content: 消息内容，为json格式的字符串，不同类型对应的字符串示例见模板列表。
    """

    type: int = Field(description="枚举值参考B2b门店助手模板消息汇总列表。")
    to_user_list: List[JSONValue] = Field(
        max_length=200, description="门店负责人openid列表，最多一次发送200个openid。"
    )
    content: Optional[str] = Field(
        None,
        description="消息内容，为json格式的字符串，不同类型对应的字符串示例见模板列表。",
    )
