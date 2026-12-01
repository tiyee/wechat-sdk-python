from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddContactWayBody(TypedDict, total=False):
    """获取客服账号链接的 JSON 业务字段。"""

    open_kfid: Required[str]
    scene: str


class AddContactWayResponse(StatusResponse):
    """获取客服账号链接的返回字段。"""

    url: Optional[str] = Field(
        None,
        description="客服链接，开发者可将该链接嵌入到H5页面中，用户点击链接即可向对应的微信客服账号发起咨询",
    )


class GetCorpStatisticBody(TypedDict, total=False):
    """获取「客户数据统计」企业汇总数据的 JSON 业务字段。"""

    open_kfid: Required[str]
    start_time: Required[int]
    end_time: Required[int]


class GetCorpStatisticResponse(StatusResponse):
    """获取「客户数据统计」企业汇总数据的返回字段。"""

    statistic_list: JSONValue = Field(None, description="统计数据列表")


class GetServicerStatisticBody(TypedDict, total=False):
    """获取「客户数据统计」接待人员明细数据的 JSON 业务字段。"""

    open_kfid: Required[str]
    servicer_userid: str
    start_time: Required[int]
    end_time: Required[int]


class GetServicerStatisticResponse(StatusResponse):
    """获取「客户数据统计」接待人员明细数据的返回字段。"""

    statistic_list: JSONValue = Field(None, description="统计数据列表")


class GetStatisticBody(TypedDict, total=False):
    """获取客服数据统计的 JSON 业务字段。"""

    start_time: Required[int]
    end_time: Required[int]


class GetStatisticResponse(StatusResponse):
    """获取客服数据统计的返回字段。"""

    statistic_list: JSONValue = Field(None, description="统计数据列表")


class RecallMsgBody(TypedDict, total=False):
    """撤回消息的 JSON 业务字段。"""

    msgid: Required[JSONValue]
    open_kfid: Required[JSONValue]


class SendMsgOnEventBody(TypedDict, total=False):
    """发送欢迎语等事件响应消息的 JSON 业务字段。"""

    code: Required[str]
    msgid: str
    msgtype: Required[str]
    text: JSONObject
    msgmenu: JSONObject


class SendMsgOnEventResponse(StatusResponse):
    """发送欢迎语等事件响应消息的返回字段。"""

    msgid: Optional[str] = Field(None, description="消息ID")


class SendMsgResponse(StatusResponse):
    """发送消息的返回字段。"""

    msgid: Optional[str] = Field(None, description="消息ID")


class SyncMsgBody(TypedDict, total=False):
    """接收消息和事件的 JSON 业务字段。"""

    cursor: str
    token: str
    limit: int
    voice_format: int
    open_kfid: str


class SyncMsgResponse(StatusResponse):
    """接收消息和事件的返回字段。"""

    next_cursor: Optional[str] = Field(
        None, description="下次调用带上该值，则从当前的位置继续往后拉，以实现增量拉取"
    )
    has_more: Optional[int] = Field(None, description="是否还有更多数据")
    msg_list: Optional[list[JSONObject]] = Field(None, description="消息列表")
