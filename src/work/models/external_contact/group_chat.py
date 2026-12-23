"""企业微信客户群的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class AddJoinWayBody(TypedDict, total=False):
    """配置客户群进群方式的 JSON 业务字段.

    Attributes:
        scene: 业务场景。
        remark: 备注。
        auto_create_room: 是否自动创建房间。
        room_base_name: 房间基础名称。
        room_base_id: 房间基础 ID。
        chat_id_list: 会话 ID 列表。
        state: 状态码。
        mark_source: 是否标记客户来源。
        room_template_id: 房间模板 ID。
    """

    scene: Required[int]
    remark: str
    auto_create_room: int
    room_base_name: str
    room_base_id: int
    chat_id_list: Required[list[str]]
    state: str
    mark_source: bool
    room_template_id: int


class AddJoinWayResponse(StatusResponse):
    """配置客户群进群方式的返回字段.

    Attributes:
        config_id: 配置id。
    """

    config_id: JSONValue = Field(None, description="配置id")


class DelJoinWayBody(TypedDict, total=False):
    """删除客户群进群方式配置的 JSON 业务字段.

    Attributes:
        config_id: 配置 ID。
    """

    config_id: Required[str]


class GetBody(TypedDict, total=False):
    """获取客户群详情的 JSON 业务字段.

    Attributes:
        chat_id: 会话 ID。
        need_name: 是否需要姓名。
    """

    chat_id: Required[str]
    need_name: int


class GetJoinWayBody(TypedDict, total=False):
    """获取客户群进群方式配置的 JSON 业务字段.

    Attributes:
        config_id: 配置 ID。
    """

    config_id: Required[str]


class GetJoinWayResponse(StatusResponse):
    """获取客户群进群方式配置的返回字段.

    Attributes:
        join_way: 配置详情。
    """

    join_way: JSONValue = Field(None, description="配置详情")


class GetNewExternalUserIdBody(TypedDict, total=False):
    """转换客户群成员external_userid的 JSON 业务字段.

    Attributes:
        chat_id: 会话 ID。
        external_user_id_list: 外部联系人 ID 列表。协议字段为 external_userid_list。
    """

    chat_id: Required[str]
    external_user_id_list: Required[
        Annotated[list[str], Field(alias="external_userid_list")]
    ]


class GetNewExternalUserIdResponse(StatusResponse):
    """转换客户群成员external_userid的返回字段.

    Attributes:
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
        new_external_user_id: 新外部联系人id。协议字段为 new_external_userid。
    """

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="external_userid"
    )
    new_external_user_id: JSONValue = Field(
        None, alias="new_external_userid", description="新外部联系人id"
    )


class GetResponse(StatusResponse):
    """获取客户群详情的返回字段.

    Attributes:
        group_chat: 客户群详情。
    """

    group_chat: JSONValue = Field(None, description="客户群详情")


class GetRoomTemplateListBody(TypedDict, total=False):
    """获取群模板列表的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    cursor: str
    limit: int


class GetRoomTemplateListResponse(StatusResponse):
    """获取群模板列表的返回字段.

    Attributes:
        next_cursor: 分页游标，下次请求时填写以获取之后分页的记录。
        room_template_list: 群模板列表。
    """

    next_cursor: JSONValue = Field(
        None, description="分页游标，下次请求时填写以获取之后分页的记录"
    )
    room_template_list: JSONValue = Field(None, description="群模板列表")


class ListBody(TypedDict, total=False):
    """获取客户群列表的 JSON 业务字段.

    Attributes:
        status_filter: 状态筛选条件。
        owner_filter: 所有者筛选条件。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    status_filter: int
    owner_filter: JSONObject
    cursor: str
    limit: Required[int]


class ListResponse(StatusResponse):
    """获取客户群列表的返回字段.

    Attributes:
        group_chat_list: 客户群列表。
        next_cursor: 分页游标，下次请求时填写以获取之后分页的记录。
    """

    group_chat_list: JSONValue = Field(None, description="客户群列表")
    next_cursor: JSONValue = Field(
        None, description="分页游标，下次请求时填写以获取之后分页的记录"
    )


class OnJobTransferBody(TypedDict, total=False):
    """分配在职成员的客户群的 JSON 业务字段.

    Attributes:
        chat_id_list: 会话 ID 列表。
        new_owner: 新所有者。
    """

    chat_id_list: Required[list[str]]
    new_owner: Required[str]


class OnJobTransferResponse(StatusResponse):
    """分配在职成员的客户群的返回字段.

    Attributes:
        failed_chat_list: 没能成功继承的群。
    """

    failed_chat_list: JSONValue = Field(None, description="没能成功继承的群")


class StatisticBody(TypedDict, total=False):
    """按群主聚合的方式的 JSON 业务字段.

    Attributes:
        day_begin_time: 当天开始时间。
        day_end_time: 当天结束时间。
        owner_filter: 所有者筛选条件。
        order_by: 排序字段。
        order_asc: 是否按升序排列。
        offset: 分页偏移量。
        limit: 每页返回数量上限。
    """

    day_begin_time: Required[int]
    day_end_time: int
    owner_filter: JSONObject
    order_by: int
    order_asc: int
    offset: int
    limit: int


class StatisticGroupByDayBody(TypedDict, total=False):
    """按自然日聚合的方式的 JSON 业务字段.

    Attributes:
        day_begin_time: 当天开始时间。
        day_end_time: 当天结束时间。
        owner_filter: 所有者筛选条件。
    """

    day_begin_time: Required[int]
    day_end_time: int
    owner_filter: JSONObject


class StatisticGroupByDayResponse(StatusResponse):
    """按自然日聚合的方式的返回字段.

    Attributes:
        items: 记录列表。
    """

    items: JSONValue = Field(None, description="记录列表")


class StatisticResponse(StatusResponse):
    """按群主聚合的方式的返回字段.

    Attributes:
        total: 命中过滤条件的记录总个数。
        next_offset: 当前分页的下一个offset。
        items: 记录列表。
    """

    total: JSONValue = Field(None, description="命中过滤条件的记录总个数")
    next_offset: JSONValue = Field(None, description="当前分页的下一个offset")
    items: JSONValue = Field(None, description="记录列表")


class TransferBody(TypedDict, total=False):
    """分配离职成员的客户群的 JSON 业务字段.

    Attributes:
        chat_id_list: 会话 ID 列表。
        new_owner: 新所有者。
    """

    chat_id_list: Required[list[str]]
    new_owner: Required[str]


class TransferResponse(StatusResponse):
    """分配离职成员的客户群的返回字段.

    Attributes:
        failed_chat_list: 没能成功继承的群。
    """

    failed_chat_list: JSONValue = Field(None, description="没能成功继承的群")


class UpdateJoinWayBody(TypedDict, total=False):
    """更新客户群进群方式配置的 JSON 业务字段.

    Attributes:
        config_id: 配置 ID。
        scene: 业务场景。
        remark: 备注。
        auto_create_room: 是否自动创建房间。
        room_base_name: 房间基础名称。
        room_base_id: 房间基础 ID。
        chat_id_list: 会话 ID 列表。
        state: 状态码。
        mark_source: 是否标记客户来源。
        room_template_id: 房间模板 ID。
    """

    config_id: Required[str]
    scene: Required[int]
    remark: str
    auto_create_room: int
    room_base_name: str
    room_base_id: int
    chat_id_list: Required[list[str]]
    state: str
    mark_source: bool
    room_template_id: int


GetNewExternalUseridBody = GetNewExternalUserIdBody
GetNewExternalUseridResponse = GetNewExternalUserIdResponse
OnjobTransferBody = OnJobTransferBody
OnjobTransferResponse = OnJobTransferResponse
