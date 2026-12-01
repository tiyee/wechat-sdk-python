from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddContactWayBody(TypedDict, total=False):
    """配置客户联系「联系我」方式的 JSON 业务字段。"""

    type: Required[JSONValue]
    scene: Required[JSONValue]
    style: JSONValue
    remark: JSONValue
    skip_verify: JSONValue
    state: JSONValue
    user: list[JSONValue]
    party: list[JSONValue]
    is_temp: JSONValue
    expires_in: JSONValue
    chat_expires_in: JSONValue
    union_id: Annotated[JSONValue, Field(alias="unionid")]
    is_exclusive: JSONValue
    mark_source: JSONValue
    conclusions: JSONObject


class AddContactWayResponse(StatusResponse):
    """配置客户联系「联系我」方式的返回字段。"""

    config_id: JSONValue = Field(None, description="新增联系方式的配置id")
    qr_code: JSONValue = Field(None, description="联系我二维码链接，仅在scene为2时返回")


class AddCorpTagBody(TypedDict, total=False):
    """添加企业客户或班级标签的 JSON 业务字段。"""

    group_id: JSONValue
    group_name: JSONValue
    order: JSONValue
    tag: list[JSONValue]
    agent_id: Annotated[JSONValue, Field(alias="agentid")]


class AddCorpTagResponse(StatusResponse):
    """添加企业客户或班级标签的返回字段。"""

    tag_group: JSONValue = Field(None, description="tag_group")


class AddFollowRuleBody(TypedDict, total=False):
    """添加规则配置的 JSON 业务字段。"""

    external_subscriber_range: Required[JSONObject]
    user_range: Required[JSONObject]


class AddFollowRuleResponse(StatusResponse):
    """添加规则配置的返回字段。"""

    rule_id: JSONValue = Field(None, description="添加的规则id")


class AddInterceptRuleBody(TypedDict, total=False):
    """新建敏感词规则的 JSON 业务字段。"""

    rule_name: Required[JSONValue]
    word_list: Required[list[JSONValue]]
    semantics_list: list[JSONValue]
    intercept_type: Required[JSONValue]
    applicable_range: Required[JSONObject]


class AddInterceptRuleResponse(StatusResponse):
    """新建敏感词规则的返回字段。"""

    rule_id: JSONValue = Field(None, description="规则id")


class AddMomentTaskBody(TypedDict, total=False):
    """创建发表任务的 JSON 业务字段。"""

    text: JSONObject
    attachments: list[JSONValue]
    visible_range: JSONObject


class AddMomentTaskResponse(StatusResponse):
    """创建发表任务的返回字段。"""

    job_id: JSONValue = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节，24小时有效"
    )


class AddMsgTemplateBody(TypedDict, total=False):
    """创建企业群发的 JSON 业务字段。"""

    chat_type: JSONValue
    external_user_id: Annotated[list[JSONValue], Field(alias="external_userid")]
    chat_id_list: list[JSONValue]
    tag_filter: JSONObject
    sender: JSONValue
    allow_select: JSONValue
    text: JSONObject
    attachments: list[JSONValue]


class AddMsgTemplateResponse(StatusResponse):
    """创建企业群发的返回字段。"""

    fail_list: JSONValue = Field(
        None, description="无效或无法发送的external_userid或chatid列表"
    )
    msg_id: JSONValue = Field(
        None, alias="msgid", description="企业群发消息的id，可用于获取群发消息发送结果"
    )


class AddPendingSubsciberBody(TypedDict, total=False):
    """批量导入家长的 JSON 业务字段。"""

    pending_info: Required[list[JSONValue]]


class AddPendingSubsciberResponse(StatusResponse):
    """批量导入家长的返回字段。"""

    fail_list: JSONValue = Field(
        None, description="失败记录, 每个失败记录也会返回errcode以及errmsg"
    )


class AddProductAlbumBody(TypedDict, total=False):
    """创建商品图册的 JSON 业务字段。"""

    description: Required[JSONValue]
    price: Required[JSONValue]
    product_sn: JSONValue
    attachments: Required[list[JSONValue]]


class AddProductAlbumResponse(StatusResponse):
    """创建商品图册的返回字段。"""

    product_id: JSONValue = Field(None, description="商品id")


class AddStrategyTagBody(TypedDict, total=False):
    """为指定规则组创建企业客户标签的 JSON 业务字段。"""

    strategy_id: Required[JSONValue]
    group_id: JSONValue
    group_name: JSONValue
    order: JSONValue
    tag: list[JSONValue]


class AddStrategyTagResponse(StatusResponse):
    """为指定规则组创建企业客户标签的返回字段。"""

    tag_group: JSONValue = Field(None, description="tag_group")


class BatchToExternalUserIdBody(TypedDict, total=False):
    """手机号转外部联系人ID的 JSON 业务字段。"""

    mobiles: Required[list[JSONValue]]


class BatchToExternalUserIdResponse(StatusResponse):
    """手机号转外部联系人ID的返回字段。"""

    success_list: JSONValue = Field(None, description="转换成功列表")
    fail_list: JSONValue = Field(None, description="转换失败列表")


class CancelGroupMsgSendBody(TypedDict, total=False):
    """停止企业群发的 JSON 业务字段。"""

    msg_id: Required[Annotated[JSONValue, Field(alias="msgid")]]


class CancelMomentTaskBody(TypedDict, total=False):
    """停止发表企业朋友圈的 JSON 业务字段。"""

    moment_id: Required[JSONValue]


class CheckFollowUserBody(TypedDict, total=False):
    """检查用户是否配置了客户联系功能使用权限的 JSON 业务字段。"""

    user_id: Annotated[list[JSONValue], Field(alias="userid")]
    party_id: Annotated[list[JSONValue], Field(alias="partyid")]


class CheckFollowUserResponse(StatusResponse):
    """检查用户是否配置了客户联系功能使用权限的返回字段。"""

    authorized: JSONValue = Field(None, description="authorized")
    unauthorized: JSONValue = Field(None, description="unauthorized")


class CloseTempChatBody(TypedDict, total=False):
    """结束临时会话的 JSON 业务字段。"""

    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]
    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]


class ContactListBody(TypedDict, total=False):
    """获取已服务的外部联系人的 JSON 业务字段。"""

    cursor: JSONValue
    limit: JSONValue


class ContactListResponse(StatusResponse):
    """获取已服务的外部联系人的返回字段。"""

    info_list: JSONValue = Field(None, description="info_list")
    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空,**有效期为4小时",
    )


class ConvertToOpenIdBody(TypedDict, total=False):
    """外部联系人openid转换的 JSON 业务字段。"""

    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]


class CustomerAcquisitionQuotaResponse(StatusResponse):
    """查询剩余使用量的返回字段。"""

    total: JSONValue = Field(None, description="历史累计使用量")
    balance: JSONValue = Field(None, description="剩余使用量")
    quota_list: JSONValue = Field(None, description="quota_list")


class DelContactWayBody(TypedDict, total=False):
    """删除企业已配置的「联系我」方式的 JSON 业务字段。"""

    config_id: Required[JSONValue]


class DelCorpTagBody(TypedDict, total=False):
    """删除企业客户或班级标签的 JSON 业务字段。"""

    tag_id: list[JSONValue]
    group_id: list[JSONValue]
    agent_id: Annotated[JSONValue, Field(alias="agentid")]


class DelFollowRuleBody(TypedDict, total=False):
    """删除规则配置的 JSON 业务字段。"""

    rule_id: Required[JSONValue]


class DelInterceptRuleBody(TypedDict, total=False):
    """删除敏感词规则的 JSON 业务字段。"""

    rule_id: Required[JSONValue]


class DelStrategyTagBody(TypedDict, total=False):
    """删除指定规则组下的企业客户标签的 JSON 业务字段。"""

    tag_id: list[JSONValue]
    group_id: list[JSONValue]


class DeleteProductAlbumBody(TypedDict, total=False):
    """删除商品图册的 JSON 业务字段。"""

    product_id: Required[JSONValue]


class EditCorpTagBody(TypedDict, total=False):
    """编辑企业客户或班级标签的 JSON 业务字段。"""

    id: Required[JSONValue]
    name: JSONValue
    order: JSONValue
    agent_id: Annotated[JSONValue, Field(alias="agentid")]


class EditFollowRuleBody(TypedDict, total=False):
    """编辑规则配置的 JSON 业务字段。"""

    rule_id: Required[JSONValue]
    external_subscriber_range: JSONObject
    user_range: JSONObject


class EditStrategyTagBody(TypedDict, total=False):
    """编辑指定规则组下的企业客户标签的 JSON 业务字段。"""

    id: Required[JSONValue]
    name: JSONValue
    order: JSONValue


class EditSubscriberBody(TypedDict, total=False):
    """编辑已关注「学校通知」的家长的 JSON 业务字段。"""

    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]
    tag_id: list[JSONValue]
    remark: JSONValue
    remark_mobiles: list[JSONValue]


class FromServiceExternalUserIdBody(TypedDict, total=False):
    """external_userid转换的 JSON 业务字段。"""

    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]
    source_agent_id: Required[Annotated[JSONValue, Field(alias="source_agentid")]]


class FromServiceExternalUserIdResponse(StatusResponse):
    """external_userid转换的返回字段。"""

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="企业主体的external_userid"
    )


class GetContactWayBody(TypedDict, total=False):
    """获取企业已配置的「联系我」方式的 JSON 业务字段。"""

    config_id: Required[JSONValue]


class GetContactWayResponse(StatusResponse):
    """获取企业已配置的「联系我」方式的返回字段。"""

    contact_way: JSONValue = Field(None, description="contact_way")


class GetCorpTagListBody(TypedDict, total=False):
    """获取企业客户或班级标签库的 JSON 业务字段。"""

    tag_id: list[JSONValue]
    group_id: JSONValue


class GetCorpTagListResponse(StatusResponse):
    """获取企业客户或班级标签库的返回字段。"""

    tag_group: JSONValue = Field(None, description="标签组列表")


class GetFollowUserListResponse(StatusResponse):
    """获取配置了客户联系功能的成员列表的返回字段。"""

    follow_user: JSONValue = Field(
        None, description="配置了客户联系功能的成员userid列表"
    )


class GetGroupMsgListV2Body(TypedDict, total=False):
    """获取群发记录列表的 JSON 业务字段。"""

    chat_type: JSONValue
    start_time: Required[JSONValue]
    end_time: Required[JSONValue]
    creator: JSONValue
    filter_type: JSONValue
    limit: JSONValue
    cursor: JSONValue


class GetGroupMsgListV2Response(StatusResponse):
    """获取群发记录列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    group_msg_list: JSONValue = Field(None, description="群发记录列表")


class GetGroupMsgSendResultBody(TypedDict, total=False):
    """获取企业群发成员执行结果的 JSON 业务字段。"""

    msg_id: Required[Annotated[JSONValue, Field(alias="msgid")]]
    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]
    limit: JSONValue
    cursor: JSONValue


class GetGroupMsgSendResultResponse(StatusResponse):
    """获取企业群发成员执行结果的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    send_list: JSONValue = Field(None, description="群成员发送结果列表")


class GetGroupMsgTaskBody(TypedDict, total=False):
    """获取群发成员发送任务列表的 JSON 业务字段。"""

    msg_id: Required[Annotated[JSONValue, Field(alias="msgid")]]
    limit: JSONValue
    cursor: JSONValue


class GetGroupMsgTaskResponse(StatusResponse):
    """获取群发成员发送任务列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    task_list: JSONValue = Field(None, description="群发成员发送任务列表")


class GetInterceptRuleBody(TypedDict, total=False):
    """获取敏感词规则详情的 JSON 业务字段。"""

    rule_id: Required[JSONValue]


class GetInterceptRuleListResponse(StatusResponse):
    """获取敏感词规则列表的返回字段。"""

    rule_list: JSONValue = Field(None, description="rule_list")


class GetInterceptRuleResponse(StatusResponse):
    """获取敏感词规则详情的返回字段。"""

    rule: JSONValue = Field(None, description="rule")


class GetMomentCommentsBody(TypedDict, total=False):
    """获取客户朋友圈的互动数据的 JSON 业务字段。"""

    moment_id: Required[JSONValue]
    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]


class GetMomentCommentsResponse(StatusResponse):
    """获取客户朋友圈的互动数据的返回字段。"""

    comment_list: JSONValue = Field(None, description="评论列表")
    like_list: JSONValue = Field(None, description="点赞列表")


class GetMomentCustomerListBody(TypedDict, total=False):
    """获取客户朋友圈发表时选择的可见范围的 JSON 业务字段。"""

    moment_id: Required[JSONValue]
    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]
    cursor: JSONValue
    limit: JSONValue


class GetMomentCustomerListResponse(StatusResponse):
    """获取客户朋友圈发表时选择的可见范围的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    customer_list: JSONValue = Field(None, description="成员可见客户列表")


class GetMomentListBody(TypedDict, total=False):
    """获取企业全部的发表列表的 JSON 业务字段。"""

    start_time: Required[JSONValue]
    end_time: Required[JSONValue]
    creator: JSONValue
    filter_type: JSONValue
    cursor: JSONValue
    limit: JSONValue


class GetMomentListResponse(StatusResponse):
    """获取企业全部的发表列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    moment_list: JSONValue = Field(None, description="朋友圈列表")


class GetMomentSendResultBody(TypedDict, total=False):
    """获取客户朋友圈发表后的可见客户列表的 JSON 业务字段。"""

    moment_id: Required[JSONValue]
    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]
    cursor: JSONValue
    limit: JSONValue


class GetMomentSendResultResponse(StatusResponse):
    """获取客户朋友圈发表后的可见客户列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    customer_list: JSONValue = Field(None, description="成员发送成功客户列表")


class GetMomentTaskBody(TypedDict, total=False):
    """获取客户朋友圈企业发表的列表的 JSON 业务字段。"""

    moment_id: Required[JSONValue]
    cursor: JSONValue
    limit: JSONValue


class GetMomentTaskResponse(StatusResponse):
    """获取客户朋友圈企业发表的列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    task_list: JSONValue = Field(None, description="发表任务列表")


class GetMomentTaskResultResponse(StatusResponse):
    """获取任务创建结果的返回字段。"""

    status: JSONValue = Field(
        None,
        description="任务状态，整型，1表示开始创建任务，2表示正在创建任务中，3表示创建任务已完成",
    )
    type: JSONValue = Field(
        None, description="操作类型，字节串，此处固定为add_moment_task"
    )
    result: JSONValue = Field(None, description="详细的处理结果")


class GetNewExternalUserIdBody(TypedDict, total=False):
    """转换external_userid的 JSON 业务字段。"""

    external_user_id_list: Required[
        Annotated[list[JSONValue], Field(alias="external_userid_list")]
    ]


class GetNewExternalUserIdResponse(StatusResponse):
    """转换external_userid的返回字段。"""

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="external_userid"
    )
    new_external_user_id: JSONValue = Field(
        None, alias="new_external_userid", description="新外部联系人id"
    )


class GetPendingSubsciberBody(TypedDict, total=False):
    """获取家长信息的 JSON 业务字段。"""

    foreign_key: Required[JSONValue]


class GetPendingSubsciberResponse(StatusResponse):
    """获取家长信息的返回字段。"""

    pending_info: JSONValue = Field(None, description="需要导入的信息")


class GetProductAlbumBody(TypedDict, total=False):
    """获取商品图册的 JSON 业务字段。"""

    product_id: Required[JSONValue]


class GetProductAlbumListBody(TypedDict, total=False):
    """获取商品图册列表的 JSON 业务字段。"""

    limit: JSONValue
    cursor: JSONValue


class GetProductAlbumListResponse(StatusResponse):
    """获取商品图册列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None, description="用于分页查询的游标，字符串类型，用于下一次调用"
    )
    product_list: JSONValue = Field(None, description="商品列表")


class GetProductAlbumResponse(StatusResponse):
    """获取商品图册的返回字段。"""

    product: JSONValue = Field(None, description="商品详情")


class GetResponse(StatusResponse):
    """获取客户详情的返回字段。"""

    external_contact: JSONValue = Field(None, description="external_contact")
    follow_user: JSONValue = Field(None, description="follow_user")
    next_cursor: JSONValue = Field(
        None, description="分页的cursor，当跟进人多于500人时返回"
    )


class GetStrategyTagListBody(TypedDict, total=False):
    """获取指定规则组下的企业客户标签的 JSON 业务字段。"""

    strategy_id: JSONValue
    tag_id: list[JSONValue]
    group_id: list[JSONValue]


class GetStrategyTagListResponse(StatusResponse):
    """获取指定规则组下的企业客户标签的返回字段。"""

    tag_group: JSONValue = Field(None, description="标签组列表")


class GetSubscribeModeResponse(StatusResponse):
    """获取关注「学校通知」的模式的返回字段。"""

    subscribe_mode: JSONValue = Field(
        None, description="关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入"
    )


class GetSubscribeQrCodeResponse(StatusResponse):
    """获取「学校通知」二维码的返回字段。"""

    qr_code_big: JSONValue = Field(
        None, alias="qrcode_big", description="1200px的大尺寸二维码"
    )
    qr_code_middle: JSONValue = Field(
        None, alias="qrcode_middle", description="430px的中尺寸二维码"
    )
    qr_code_thumb: JSONValue = Field(
        None, alias="qrcode_thumb", description="258px的小尺寸二维码"
    )


class GetUnassignedListBody(TypedDict, total=False):
    """获取待分配的离职成员列表的 JSON 业务字段。"""

    cursor: JSONValue
    page_size: JSONValue
    page_id: JSONValue


class GetUnassignedListResponse(StatusResponse):
    """获取待分配的离职成员列表的返回字段。"""

    info: JSONValue = Field(None, description="info")
    is_last: JSONValue = Field(None, description="是否是最后一条记录")
    next_cursor: JSONValue = Field(
        None,
        description='分页查询游标,已经查完则返回空("")，使用```page_id```作为查询参数时不返回',
    )


class GetUserBehaviorDataBody(TypedDict, total=False):
    """获取「联系客户统计」数据的 JSON 业务字段。"""

    user_id: Annotated[list[JSONValue], Field(alias="userid")]
    party_id: Annotated[list[JSONValue], Field(alias="partyid")]
    start_time: Required[JSONValue]
    end_time: Required[JSONValue]


class GetUserBehaviorDataResponse(StatusResponse):
    """获取「联系客户统计」数据的返回字段。"""

    behavior_data: JSONValue = Field(None, description="behavior_data")


class ListContactWayBody(TypedDict, total=False):
    """获取企业已配置的「联系我」列表的 JSON 业务字段。"""

    start_time: JSONValue
    end_time: JSONValue
    cursor: JSONValue
    limit: JSONValue


class ListContactWayResponse(StatusResponse):
    """获取企业已配置的「联系我」列表的返回字段。"""

    contact_way: JSONValue = Field(None, description="contact_way")
    next_cursor: JSONValue = Field(
        None,
        description="分页参数，用于查询下一个分页的数据，**为空时表示没有更多的分页",
    )


class ListFollowRuleResponse(StatusResponse):
    """获取家长可添加老师的规则配置的返回字段。"""

    follow_rule: JSONValue = Field(
        None, description="企业关注者（家长）可以添加企业成员（老师）好友的规则"
    )


class ListPendingSubsciberBody(TypedDict, total=False):
    """获取家长列表的 JSON 业务字段。"""

    offset: Required[JSONValue]
    limit: Required[JSONValue]


class ListPendingSubsciberResponse(StatusResponse):
    """获取家长列表的返回字段。"""

    total: JSONValue = Field(None, description="数据总条数")
    pending_info: JSONValue = Field(
        None, description="需要导入的信息，一次最多可获取1000条"
    )


class ListResponse(StatusResponse):
    """获取客户列表的返回字段。"""

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="外部联系人的userid列表"
    )


class ListSubscriberBody(TypedDict, total=False):
    """获取已关注「学校通知」的家长列表的 JSON 业务字段。"""

    tag_id: JSONValue
    offset: JSONValue
    limit: JSONValue


class ListSubscriberResponse(StatusResponse):
    """获取已关注「学校通知」的家长列表的返回字段。"""

    external_subscriber: JSONValue = Field(
        None, description="外部关注者（家长）的信息列表"
    )


class MarkTagBody(TypedDict, total=False):
    """编辑客户企业标签的 JSON 业务字段。"""

    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]
    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]
    add_tag: list[JSONValue]
    remove_tag: list[JSONValue]


class OpenGidToChatIdBody(TypedDict, total=False):
    """客户群opengid转换的 JSON 业务字段。"""

    open_gid: Required[Annotated[JSONValue, Field(alias="opengid")]]


class RemarkBody(TypedDict, total=False):
    """修改客户备注信息的 JSON 业务字段。"""

    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]
    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]
    remark: JSONValue
    description: JSONValue
    remark_company: JSONValue
    remark_mobiles: list[JSONValue]
    remark_pic_media_id: Annotated[JSONValue, Field(alias="remark_pic_mediaid")]


class RemindGroupMsgSendBody(TypedDict, total=False):
    """提醒成员群发的 JSON 业务字段。"""

    msg_id: Required[Annotated[JSONValue, Field(alias="msgid")]]


class RemoveSubscriberBody(TypedDict, total=False):
    """移除已关注「学校通知」的家长的 JSON 业务字段。"""

    external_user_id: Required[
        Annotated[list[JSONValue], Field(alias="external_userid")]
    ]


class SendWelcomeMsgBody(TypedDict, total=False):
    """发送新客户欢迎语的 JSON 业务字段。"""

    welcome_code: Required[JSONValue]
    text: JSONObject
    attachments: list[JSONValue]


class SetSubscribeModeBody(TypedDict, total=False):
    """设置关注「学校通知」的模式的 JSON 业务字段。"""

    subscribe_mode: Required[JSONValue]


class ToServiceExternalUserIdBody(TypedDict, total=False):
    """代开发应用external_userid转换的 JSON 业务字段。"""

    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]


class TransferBody(TypedDict, total=False):
    """离职成员的外部联系人再分配的 JSON 业务字段。"""

    external_user_id: Required[Annotated[JSONValue, Field(alias="external_userid")]]
    handover_user_id: Required[Annotated[JSONValue, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[JSONValue, Field(alias="takeover_userid")]]


class TransferCustomerBody(TypedDict, total=False):
    """分配在职成员的客户的 JSON 业务字段。"""

    handover_user_id: Required[Annotated[JSONValue, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[JSONValue, Field(alias="takeover_userid")]]
    external_user_id: Required[
        Annotated[list[JSONValue], Field(alias="external_userid")]
    ]
    transfer_success_msg: JSONValue


class TransferCustomerResponse(StatusResponse):
    """分配在职成员的客户的返回字段。"""

    customer: JSONValue = Field(None, description="customer")


class TransferResultBody(TypedDict, total=False):
    """查询客户接替状态的 JSON 业务字段。"""

    handover_user_id: Required[Annotated[JSONValue, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[JSONValue, Field(alias="takeover_userid")]]
    cursor: JSONValue


class TransferResultResponse(StatusResponse):
    """查询客户接替状态的返回字段。"""

    customer: JSONValue = Field(None, description="customer")
    next_cursor: JSONValue = Field(None, description="下个分页的起始cursor")


class UpdateContactWayBody(TypedDict, total=False):
    """更新企业已配置的「联系我」方式的 JSON 业务字段。"""

    config_id: Required[JSONValue]
    remark: JSONValue
    skip_verify: JSONValue
    style: JSONValue
    state: JSONValue
    user: list[JSONValue]
    party: list[JSONValue]
    expires_in: JSONValue
    chat_expires_in: JSONValue
    union_id: Annotated[JSONValue, Field(alias="unionid")]
    mark_source: JSONValue
    conclusions: JSONObject


class UpdateInterceptRuleBody(TypedDict, total=False):
    """修改敏感词规则的 JSON 业务字段。"""

    rule_id: Required[JSONValue]
    rule_name: JSONValue
    word_list: list[JSONValue]
    extra_rule: JSONObject
    intercept_type: JSONValue
    add_applicable_range: JSONObject
    remove_applicable_range: JSONObject


class UpdatePendingSubsciberBody(TypedDict, total=False):
    """修改家长信息的 JSON 业务字段。"""

    student_name: Required[JSONValue]
    tag_id: Required[JSONValue]
    mobile: Required[JSONValue]
    relation: Required[JSONValue]


class UpdateProductAlbumBody(TypedDict, total=False):
    """编辑商品图册的 JSON 业务字段。"""

    product_id: Required[JSONValue]
    description: JSONValue
    price: JSONValue
    product_sn: JSONValue
    attachments: list[JSONValue]


BatchToExternalUseridBody = BatchToExternalUserIdBody
BatchToExternalUseridResponse = BatchToExternalUserIdResponse
CancelGroupmsgSendBody = CancelGroupMsgSendBody
ConvertToOpenidBody = ConvertToOpenIdBody
FromServiceExternalUseridBody = FromServiceExternalUserIdBody
FromServiceExternalUseridResponse = FromServiceExternalUserIdResponse
GetGroupmsgListV2Body = GetGroupMsgListV2Body
GetGroupmsgListV2Response = GetGroupMsgListV2Response
GetGroupmsgSendResultBody = GetGroupMsgSendResultBody
GetGroupmsgSendResultResponse = GetGroupMsgSendResultResponse
GetGroupmsgTaskBody = GetGroupMsgTaskBody
GetGroupmsgTaskResponse = GetGroupMsgTaskResponse
GetNewExternalUseridBody = GetNewExternalUserIdBody
GetNewExternalUseridResponse = GetNewExternalUserIdResponse
OpengidToChatidBody = OpenGidToChatIdBody
RemindGroupmsgSendBody = RemindGroupMsgSendBody
ToServiceExternalUseridBody = ToServiceExternalUserIdBody
