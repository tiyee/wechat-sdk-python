from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddContactWayBody(TypedDict, total=False):
    """获取客服账号链接的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    scene: str


class AddContactWayResponse(StatusResponse):
    """获取客服账号链接的返回字段。"""

    url: Optional[str] = Field(
        None,
        description="客服链接，开发者可将该链接嵌入到H5页面中，用户点击链接即可向对应的微信客服账号发起咨询",
    )


class GetCorpStatisticBody(TypedDict, total=False):
    """获取「客户数据统计」企业汇总数据的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    start_time: Required[int]
    end_time: Required[int]


class GetCorpStatisticResponse(StatusResponse):
    """获取「客户数据统计」企业汇总数据的返回字段。"""

    statistic_list: JSONValue = Field(None, description="统计数据列表")


class GetServicerStatisticBody(TypedDict, total=False):
    """获取「客户数据统计」接待人员明细数据的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    servicer_user_id: Annotated[str, Field(alias="servicer_userid")]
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

    msg_id: Required[Annotated[JSONValue, Field(alias="msgid")]]
    open_kf_id: Required[Annotated[JSONValue, Field(alias="open_kfid")]]


class SendMsgOnEventBody(TypedDict, total=False):
    """发送欢迎语等事件响应消息的 JSON 业务字段。"""

    code: Required[str]
    msg_id: Annotated[str, Field(alias="msgid")]
    msg_type: Required[Annotated[str, Field(alias="msgtype")]]
    text: JSONObject
    msg_menu: Annotated[JSONObject, Field(alias="msgmenu")]


class SendMsgOnEventResponse(StatusResponse):
    """发送欢迎语等事件响应消息的返回字段。"""

    msg_id: Optional[str] = Field(None, alias="msgid", description="消息ID")


class SendMsgResponse(StatusResponse):
    """发送消息的返回字段。"""

    msg_id: Optional[str] = Field(None, alias="msgid", description="消息ID")


class SyncMsgBody(TypedDict, total=False):
    """接收消息和事件的 JSON 业务字段。"""

    cursor: str
    token: str
    limit: int
    voice_format: int
    open_kf_id: Annotated[str, Field(alias="open_kfid")]


class SyncMsgResponse(StatusResponse):
    """接收消息和事件的返回字段。"""

    next_cursor: Optional[str] = Field(
        None, description="下次调用带上该值，则从当前的位置继续往后拉，以实现增量拉取"
    )
    has_more: Optional[int] = Field(None, description="是否还有更多数据")
    msg_list: Optional[list[JSONObject]] = Field(None, description="消息列表")


class SendMsgBody(TypedDict, total=False):
    """客服消息的顶层请求字段。"""

    to_user: Annotated[str, Field(alias="touser")]
    open_kf_id: Annotated[str, Field(alias="open_kfid")]
    msg_id: Annotated[str, Field(alias="msgid")]
    msg_type: Annotated[str, Field(alias="msgtype")]
    text: JSONObject
    image: JSONObject
    voice: JSONObject
    video: JSONObject
    file: JSONObject
    link: JSONObject
    mini_program: Annotated[JSONObject, Field(alias="miniprogram")]
    msg_menu: Annotated[JSONObject, Field(alias="msgmenu")]
    location: JSONObject
    business_card: JSONObject
    ca_link: JSONObject
