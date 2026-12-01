from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddJoinWayBody(TypedDict, total=False):
    """配置客户群进群方式的 JSON 业务字段。"""

    scene: Required[JSONValue]
    remark: JSONValue
    auto_create_room: JSONValue
    room_base_name: JSONValue
    room_base_id: JSONValue
    chat_id_list: Required[list[JSONValue]]
    state: JSONValue
    mark_source: JSONValue
    room_template_id: JSONValue


class AddJoinWayResponse(StatusResponse):
    """配置客户群进群方式的返回字段。"""

    config_id: JSONValue = Field(None, description="配置id")


class DelJoinWayBody(TypedDict, total=False):
    """删除客户群进群方式配置的 JSON 业务字段。"""

    config_id: Required[JSONValue]


class GetBody(TypedDict, total=False):
    """获取客户群详情的 JSON 业务字段。"""

    chat_id: Required[JSONValue]
    need_name: JSONValue


class GetJoinWayBody(TypedDict, total=False):
    """获取客户群进群方式配置的 JSON 业务字段。"""

    config_id: Required[JSONValue]


class GetJoinWayResponse(StatusResponse):
    """获取客户群进群方式配置的返回字段。"""

    join_way: JSONValue = Field(None, description="配置详情")


class GetNewExternalUserIdBody(TypedDict, total=False):
    """转换客户群成员external_userid的 JSON 业务字段。"""

    chat_id: Required[JSONValue]
    external_user_id_list: Required[
        Annotated[list[JSONValue], Field(alias="external_userid_list")]
    ]


class GetNewExternalUserIdResponse(StatusResponse):
    """转换客户群成员external_userid的返回字段。"""

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="external_userid"
    )
    new_external_user_id: JSONValue = Field(
        None, alias="new_external_userid", description="新外部联系人id"
    )


class GetResponse(StatusResponse):
    """获取客户群详情的返回字段。"""

    group_chat: JSONValue = Field(None, description="客户群详情")


class GetRoomTemplateListBody(TypedDict, total=False):
    """获取群模板列表的 JSON 业务字段。"""

    cursor: JSONValue
    limit: JSONValue


class GetRoomTemplateListResponse(StatusResponse):
    """获取群模板列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None, description="分页游标，下次请求时填写以获取之后分页的记录"
    )
    room_template_list: JSONValue = Field(None, description="群模板列表")


class ListBody(TypedDict, total=False):
    """获取客户群列表的 JSON 业务字段。"""

    status_filter: JSONValue
    owner_filter: JSONObject
    cursor: JSONValue
    limit: Required[JSONValue]


class ListResponse(StatusResponse):
    """获取客户群列表的返回字段。"""

    group_chat_list: JSONValue = Field(None, description="客户群列表")
    next_cursor: JSONValue = Field(
        None, description="分页游标，下次请求时填写以获取之后分页的记录"
    )


class OnJobTransferBody(TypedDict, total=False):
    """分配在职成员的客户群的 JSON 业务字段。"""

    chat_id_list: Required[list[JSONValue]]
    new_owner: Required[JSONValue]


class OnJobTransferResponse(StatusResponse):
    """分配在职成员的客户群的返回字段。"""

    failed_chat_list: JSONValue = Field(None, description="没能成功继承的群")


class StatisticBody(TypedDict, total=False):
    """按群主聚合的方式的 JSON 业务字段。"""

    day_begin_time: Required[JSONValue]
    day_end_time: JSONValue
    owner_filter: JSONObject
    order_by: JSONValue
    order_asc: JSONValue
    offset: JSONValue
    limit: JSONValue


class StatisticGroupByDayBody(TypedDict, total=False):
    """按自然日聚合的方式的 JSON 业务字段。"""

    day_begin_time: Required[JSONValue]
    day_end_time: JSONValue
    owner_filter: JSONObject


class StatisticGroupByDayResponse(StatusResponse):
    """按自然日聚合的方式的返回字段。"""

    items: JSONValue = Field(None, description="记录列表")


class StatisticResponse(StatusResponse):
    """按群主聚合的方式的返回字段。"""

    total: JSONValue = Field(None, description="命中过滤条件的记录总个数")
    next_offset: JSONValue = Field(None, description="当前分页的下一个offset")
    items: JSONValue = Field(None, description="记录列表")


class TransferBody(TypedDict, total=False):
    """分配离职成员的客户群的 JSON 业务字段。"""

    chat_id_list: Required[list[JSONValue]]
    new_owner: Required[JSONValue]


class TransferResponse(StatusResponse):
    """分配离职成员的客户群的返回字段。"""

    failed_chat_list: JSONValue = Field(None, description="没能成功继承的群")


class UpdateJoinWayBody(TypedDict, total=False):
    """更新客户群进群方式配置的 JSON 业务字段。"""

    config_id: Required[JSONValue]
    scene: Required[JSONValue]
    remark: JSONValue
    auto_create_room: JSONValue
    room_base_name: JSONValue
    room_base_id: JSONValue
    chat_id_list: Required[list[JSONValue]]
    state: JSONValue
    mark_source: JSONValue
    room_template_id: JSONValue


GetNewExternalUseridBody = GetNewExternalUserIdBody
GetNewExternalUseridResponse = GetNewExternalUserIdResponse
OnjobTransferBody = OnJobTransferBody
OnjobTransferResponse = OnJobTransferResponse
