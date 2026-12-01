from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetresultResponse(StatusResponse):
    """获取异步任务结果的返回字段。"""

    status: JSONValue = Field(
        None,
        description="任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成",
    )
    type: JSONValue = Field(
        None, description="操作类型，字节串，目前有：contact_id_translate"
    )
    result: JSONValue = Field(None, description="详细的处理结果")


class UseridToOpenuseridBody(TypedDict, total=False):
    """批量将成员 userid 转为服务商的 open_userid的 JSON 业务字段。"""

    open_userid_list: Required[list[JSONValue]]
    source_botid: Required[JSONValue]


class UseridToOpenuseridResponse(StatusResponse):
    """批量将成员 userid 转为服务商的 open_userid的返回字段。"""

    items: JSONValue = Field(None, description="ID转换结果")
    open_corpid: JSONValue = Field(None, description="智能机器人所在企业ID")
    invalid_open_userid_list: JSONValue = Field(
        None, description="无法转换的open_userid列表"
    )
