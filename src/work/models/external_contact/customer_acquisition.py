from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateLinkBody(TypedDict, total=False):
    """创建获客链接的 JSON 业务字段。"""

    link_name: Required[JSONValue]
    range: JSONObject
    skip_verify: JSONValue
    priority_option: JSONObject
    mark_source: JSONValue


class CreateLinkResponse(StatusResponse):
    """创建获客链接的返回字段。"""

    link: JSONValue = Field(None, description="link")


class CreateOnceKeyBody(TypedDict, total=False):
    """生成代支付key的 JSON 业务字段。"""

    link_id: Required[JSONValue]
    key_num: JSONValue


class CreateOnceKeyResponse(StatusResponse):
    """生成代支付key的返回字段。"""

    keys: JSONValue = Field(None, description="生成的代支付key的列表")


class CustomerBody(TypedDict, total=False):
    """获取由获客链接添加的客户信息的 JSON 业务字段。"""

    link_id: Required[JSONValue]
    limit: JSONValue
    cursor: JSONValue


class CustomerResponse(StatusResponse):
    """获取由获客链接添加的客户信息的返回字段。"""

    customer_list: JSONValue = Field(None, description="customer_list")
    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )


class DeleteLinkBody(TypedDict, total=False):
    """删除获客链接的 JSON 业务字段。"""

    link_id: Required[JSONValue]


class GetBody(TypedDict, total=False):
    """获取获客链接详情的 JSON 业务字段。"""

    link_id: Required[JSONValue]
    extra: JSONValue


class GetChatInfoBody(TypedDict, total=False):
    """获取成员多次收消息详情的 JSON 业务字段。"""

    chat_key: Required[JSONValue]


class GetChatInfoResponse(StatusResponse):
    """获取成员多次收消息详情的返回字段。"""

    user_id: JSONValue = Field(None, alias="userid", description="成员的userid")
    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="客户id"
    )
    chat_info: JSONValue = Field(None, description="chat_info")


class GetCompAuthInfoResponse(StatusResponse):
    """获取组件授权信息的返回字段。"""

    pay_mode: JSONValue = Field(None, description="使用扣除方式")
    price: JSONValue = Field(
        None, description="当扣款方式为服务商代付(pay_mode=1)时，代付单价，单位为分"
    )
    link_auth_mode: JSONValue = Field(None, description="链接授权方式")
    auth_apps: JSONValue = Field(
        None, description="当1为关联应用创建链接时，返回对应的关联应用信息列表"
    )


class GetResponse(StatusResponse):
    """获取获客链接详情的返回字段。"""

    link: JSONValue = Field(None, description="link")
    range: JSONValue = Field(None, description="range")
    priority_option: JSONValue = Field(None, description="priority_option")


class ListLinkBody(TypedDict, total=False):
    """获取获客链接列表的 JSON 业务字段。"""

    limit: JSONValue
    cursor: JSONValue


class ListLinkResponse(StatusResponse):
    """获取获客链接列表的返回字段。"""

    link_id_list: JSONValue = Field(None, description="link_id列表")
    next_cursor: JSONValue = Field(
        None, description="分页游标，在下次请求时填写以获取之后分页的记录"
    )


class StatisticBody(TypedDict, total=False):
    """查询链接使用详情的 JSON 业务字段。"""

    link_id: Required[JSONValue]
    start_time: Required[JSONValue]
    end_time: Required[JSONValue]


class StatisticResponse(StatusResponse):
    """查询链接使用详情的返回字段。"""

    click_link_customer_cnt: JSONValue = Field(None, description="点击链接客户数")
    new_customer_cnt: JSONValue = Field(None, description="新增客户数")


class UpdateLinkBody(TypedDict, total=False):
    """编辑获客链接的 JSON 业务字段。"""

    link_id: Required[JSONValue]
    link_name: JSONValue
    range: JSONObject
    skip_verify: JSONValue
    priority_option: JSONObject
    mark_source: JSONValue
