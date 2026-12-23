"""企业微信客户联系的数据模型."""

from typing import Annotated, Union

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class AddContactWayBody(TypedDict, total=False):
    """配置客户联系「联系我」方式的 JSON 业务字段.

    Attributes:
        type: 类型。
        scene: 业务场景。
        style: 样式。
        remark: 备注。
        skip_verify: 是否跳过验证。
        state: 状态码。
        user: 用户信息。
        party: 部门。
        is_temp: 是否为临时数据。
        expires_in: 有效时长。
        chat_expires_in: 会话有效时长。
        union_id: 微信开放平台用户标识。协议字段为 unionid。
        is_exclusive: 是否独享。
        mark_source: 是否标记客户来源。
        conclusions: 结论。
    """

    type: Required[int]
    scene: Required[int]
    style: int
    remark: str
    skip_verify: bool
    state: str
    user: list[str]
    party: list[int]
    is_temp: bool
    expires_in: int
    chat_expires_in: int
    union_id: Annotated[str, Field(alias="unionid")]
    is_exclusive: bool
    mark_source: bool
    conclusions: JSONObject


class AddContactWayResponse(StatusResponse):
    """配置客户联系「联系我」方式的返回字段.

    Attributes:
        config_id: 新增联系方式的配置id。
        qr_code: 联系我二维码链接，仅在scene为2时返回。
    """

    config_id: JSONValue = Field(None, description="新增联系方式的配置id")
    qr_code: JSONValue = Field(None, description="联系我二维码链接，仅在scene为2时返回")


class AddCorpTagBody(TypedDict, total=False):
    """添加企业客户或班级标签的 JSON 业务字段.

    Attributes:
        group_id: 分组 ID。
        group_name: 分组名称。
        order: 顺序。
        tag: 标签。
        agent_id: 企业应用 ID。协议字段为 agentid。
    """

    group_id: str
    group_name: str
    order: int
    tag: list[JSONObject]
    agent_id: Annotated[int, Field(alias="agentid")]


class AddCorpTagResponse(StatusResponse):
    """添加企业客户或班级标签的返回字段.

    Attributes:
        tag_group: 标签群组。
    """

    tag_group: JSONValue = Field(None, description="tag_group")


class AddFollowRuleBody(TypedDict, total=False):
    """添加规则配置的 JSON 业务字段.

    Attributes:
        external_subscriber_range: 外部订阅者范围。
        user_range: 用户范围。
    """

    external_subscriber_range: Required[JSONObject]
    user_range: Required[JSONObject]


class AddFollowRuleResponse(StatusResponse):
    """添加规则配置的返回字段.

    Attributes:
        rule_id: 添加的规则id。
    """

    rule_id: JSONValue = Field(None, description="添加的规则id")


class AddInterceptRuleBody(TypedDict, total=False):
    """新建敏感词规则的 JSON 业务字段.

    Attributes:
        rule_name: 规则名称。
        word_list: 词语列表。
        semantics_list: 语义列表。
        intercept_type: 拦截类型。
        applicable_range: 适用范围。
    """

    rule_name: Required[str]
    word_list: Required[list[str]]
    semantics_list: list[int]
    intercept_type: Required[int]
    applicable_range: Required[JSONObject]


class AddInterceptRuleResponse(StatusResponse):
    """新建敏感词规则的返回字段.

    Attributes:
        rule_id: 规则id。
    """

    rule_id: JSONValue = Field(None, description="规则id")


class AddMomentTaskBody(TypedDict, total=False):
    """创建发表任务的 JSON 业务字段.

    Attributes:
        text: 文本内容。
        attachments: 附件列表。
        visible_range: 可见范围。
    """

    text: JSONObject
    attachments: list[JSONObject]
    visible_range: JSONObject


class AddMomentTaskResponse(StatusResponse):
    """创建发表任务的返回字段.

    Attributes:
        job_id: 异步任务id，最大长度为64字节，24小时有效。协议字段为 jobid。
    """

    job_id: JSONValue = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节，24小时有效"
    )


class AddMsgTemplateBody(TypedDict, total=False):
    """创建企业群发的 JSON 业务字段.

    Attributes:
        chat_type: 会话类型。
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
        chat_id_list: 会话 ID 列表。
        tag_filter: 标签筛选条件。
        sender: 发送人。
        allow_select: 是否允许选择。
        text: 文本内容。
        attachments: 附件列表。
    """

    chat_type: str
    external_user_id: Annotated[list[str], Field(alias="external_userid")]
    chat_id_list: list[str]
    tag_filter: JSONObject
    sender: str
    allow_select: bool
    text: JSONObject
    attachments: list[JSONObject]


class AddMsgTemplateResponse(StatusResponse):
    """创建企业群发的返回字段.

    Attributes:
        fail_list: 无效或无法发送的external_userid或chatid列表。
        msg_id: 企业群发消息的id，可用于获取群发消息发送结果。协议字段为 msgid。
    """

    fail_list: JSONValue = Field(
        None, description="无效或无法发送的external_userid或chatid列表"
    )
    msg_id: JSONValue = Field(
        None, alias="msgid", description="企业群发消息的id，可用于获取群发消息发送结果"
    )


class AddPendingSubsciberBody(TypedDict, total=False):
    """批量导入家长的 JSON 业务字段.

    Attributes:
        pending_info: 待处理信息。
    """

    pending_info: Required[list[JSONObject]]


class AddPendingSubsciberResponse(StatusResponse):
    """批量导入家长的返回字段.

    Attributes:
        fail_list: 失败记录, 每个失败记录也会返回errcode以及errmsg。
    """

    fail_list: JSONValue = Field(
        None, description="失败记录, 每个失败记录也会返回errcode以及errmsg"
    )


class AddProductAlbumBody(TypedDict, total=False):
    """创建商品图册的 JSON 业务字段.

    Attributes:
        description: 描述。
        price: 价格。
        product_sn: 商品序列号。
        attachments: 附件列表。
    """

    description: Required[str]
    price: Required[int]
    product_sn: str
    attachments: Required[list[JSONObject]]


class AddProductAlbumResponse(StatusResponse):
    """创建商品图册的返回字段.

    Attributes:
        product_id: 商品id。
    """

    product_id: JSONValue = Field(None, description="商品id")


class AddStrategyTagBody(TypedDict, total=False):
    """为指定规则组创建企业客户标签的 JSON 业务字段.

    Attributes:
        strategy_id: 策略 ID。
        group_id: 分组 ID。
        group_name: 分组名称。
        order: 顺序。
        tag: 标签。
    """

    strategy_id: Required[int]
    group_id: str
    group_name: str
    order: int
    tag: list[JSONObject]


class AddStrategyTagResponse(StatusResponse):
    """为指定规则组创建企业客户标签的返回字段.

    Attributes:
        tag_group: 标签群组。
    """

    tag_group: JSONValue = Field(None, description="tag_group")


class BatchToExternalUserIdBody(TypedDict, total=False):
    """手机号转外部联系人ID的 JSON 业务字段.

    Attributes:
        mobiles: 手机号列表。
    """

    mobiles: Required[list[str]]


class BatchToExternalUserIdResponse(StatusResponse):
    """手机号转外部联系人ID的返回字段.

    Attributes:
        success_list: 转换成功列表。
        fail_list: 转换失败列表。
    """

    success_list: JSONValue = Field(None, description="转换成功列表")
    fail_list: JSONValue = Field(None, description="转换失败列表")


class CancelGroupMsgSendBody(TypedDict, total=False):
    """停止企业群发的 JSON 业务字段.

    Attributes:
        msg_id: 消息 ID。协议字段为 msgid。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]


class CancelMomentTaskBody(TypedDict, total=False):
    """停止发表企业朋友圈的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈 ID。
    """

    moment_id: Required[str]


class CheckFollowUserBody(TypedDict, total=False):
    """检查用户是否配置了客户联系功能使用权限的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        party_id: 部门 ID。协议字段为 partyid。
    """

    user_id: Annotated[list[str], Field(alias="userid")]
    party_id: Annotated[list[int], Field(alias="partyid")]


class CheckFollowUserResponse(StatusResponse):
    """检查用户是否配置了客户联系功能使用权限的返回字段.

    Attributes:
        authorized: 已授权。
        unauthorized: 未授权。
    """

    authorized: JSONValue = Field(None, description="authorized")
    unauthorized: JSONValue = Field(None, description="unauthorized")


class CloseTempChatBody(TypedDict, total=False):
    """结束临时会话的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]


class ContactListBody(TypedDict, total=False):
    """获取已服务的外部联系人的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    cursor: str
    limit: int


class ContactListResponse(StatusResponse):
    """获取已服务的外部联系人的返回字段.

    Attributes:
        info_list: 信息列表。
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空,**有效期为4小时。
    """

    info_list: JSONValue = Field(None, description="info_list")
    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空,**有效期为4小时",
    )


class ConvertToOpenIdBody(TypedDict, total=False):
    """外部联系人openid转换的 JSON 业务字段.

    Attributes:
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]


class CustomerAcquisitionQuotaResponse(StatusResponse):
    """查询剩余使用量的返回字段.

    Attributes:
        total: 历史累计使用量。
        balance: 剩余使用量。
        quota_list: 额度列表。
    """

    total: JSONValue = Field(None, description="历史累计使用量")
    balance: JSONValue = Field(None, description="剩余使用量")
    quota_list: JSONValue = Field(None, description="quota_list")


class DelContactWayBody(TypedDict, total=False):
    """删除企业已配置的「联系我」方式的 JSON 业务字段.

    Attributes:
        config_id: 配置 ID。
    """

    config_id: Required[str]


class DelCorpTagBody(TypedDict, total=False):
    """删除企业客户或班级标签的 JSON 业务字段.

    Attributes:
        tag_id: 标签 ID。
        group_id: 分组 ID。
        agent_id: 企业应用 ID。协议字段为 agentid。
    """

    tag_id: list[str]
    group_id: list[str]
    agent_id: Annotated[int, Field(alias="agentid")]


class DelFollowRuleBody(TypedDict, total=False):
    """删除规则配置的 JSON 业务字段.

    Attributes:
        rule_id: 规则 ID。
    """

    rule_id: Required[int]


class DelInterceptRuleBody(TypedDict, total=False):
    """删除敏感词规则的 JSON 业务字段.

    Attributes:
        rule_id: 规则 ID。
    """

    rule_id: Required[str]


class DelStrategyTagBody(TypedDict, total=False):
    """删除指定规则组下的企业客户标签的 JSON 业务字段.

    Attributes:
        tag_id: 标签 ID。
        group_id: 分组 ID。
    """

    tag_id: list[str]
    group_id: list[str]


class DeleteProductAlbumBody(TypedDict, total=False):
    """删除商品图册的 JSON 业务字段.

    Attributes:
        product_id: 商品 ID。
    """

    product_id: Required[str]


class EditCorpTagBody(TypedDict, total=False):
    """编辑企业客户或班级标签的 JSON 业务字段.

    Attributes:
        id: 标识符。
        name: 名称。
        order: 顺序。
        agent_id: 企业应用 ID。协议字段为 agentid。
    """

    id: Required[Union[str, list[str]]]
    name: str
    order: int
    agent_id: Annotated[int, Field(alias="agentid")]


class EditFollowRuleBody(TypedDict, total=False):
    """编辑规则配置的 JSON 业务字段.

    Attributes:
        rule_id: 规则 ID。
        external_subscriber_range: 外部订阅者范围。
        user_range: 用户范围。
    """

    rule_id: Required[int]
    external_subscriber_range: JSONObject
    user_range: JSONObject


class EditStrategyTagBody(TypedDict, total=False):
    """编辑指定规则组下的企业客户标签的 JSON 业务字段.

    Attributes:
        id: 标识符。
        name: 名称。
        order: 顺序。
    """

    id: Required[str]
    name: str
    order: int


class EditSubscriberBody(TypedDict, total=False):
    """编辑已关注「学校通知」的家长的 JSON 业务字段.

    Attributes:
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
        tag_id: 标签 ID。
        remark: 备注。
        remark_mobiles: 备注手机号列表。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    tag_id: list[str]
    remark: str
    remark_mobiles: list[str]


class FromServiceExternalUserIdBody(TypedDict, total=False):
    """external_userid转换的 JSON 业务字段.

    Attributes:
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
        source_agent_id: 来源应用 ID。协议字段为 source_agentid。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    source_agent_id: Required[Annotated[int, Field(alias="source_agentid")]]


class FromServiceExternalUserIdResponse(StatusResponse):
    """external_userid转换的返回字段.

    Attributes:
        external_user_id: 企业主体的external_userid。
    """

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="企业主体的external_userid"
    )


class GetContactWayBody(TypedDict, total=False):
    """获取企业已配置的「联系我」方式的 JSON 业务字段.

    Attributes:
        config_id: 配置 ID。
    """

    config_id: Required[str]


class GetContactWayResponse(StatusResponse):
    """获取企业已配置的「联系我」方式的返回字段.

    Attributes:
        contact_way: 联系人方式。
    """

    contact_way: JSONValue = Field(None, description="contact_way")


class GetCorpTagListBody(TypedDict, total=False):
    """获取企业客户或班级标签库的 JSON 业务字段.

    Attributes:
        tag_id: 标签 ID。
        group_id: 分组 ID。
    """

    tag_id: list[str]
    group_id: list[str]


class GetCorpTagListResponse(StatusResponse):
    """获取企业客户或班级标签库的返回字段.

    Attributes:
        tag_group: 标签组列表。
    """

    tag_group: JSONValue = Field(None, description="标签组列表")


class GetFollowUserListResponse(StatusResponse):
    """获取配置了客户联系功能的成员列表的返回字段.

    Attributes:
        follow_user: 配置了客户联系功能的成员userid列表。
    """

    follow_user: JSONValue = Field(
        None, description="配置了客户联系功能的成员userid列表"
    )


class GetGroupMsgListV2Body(TypedDict, total=False):
    """获取群发记录列表的 JSON 业务字段.

    Attributes:
        chat_type: 会话类型。
        start_time: 开始时间。
        end_time: 结束时间。
        creator: 创建人。
        filter_type: 过滤类型。
        limit: 每页返回数量上限。
        cursor: 分页游标。
    """

    chat_type: str
    start_time: Required[int]
    end_time: Required[int]
    creator: str
    filter_type: int
    limit: int
    cursor: str


class GetGroupMsgListV2Response(StatusResponse):
    """获取群发记录列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        group_msg_list: 群发记录列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    group_msg_list: JSONValue = Field(None, description="群发记录列表")


class GetGroupMsgSendResultBody(TypedDict, total=False):
    """获取企业群发成员执行结果的 JSON 业务字段.

    Attributes:
        msg_id: 消息 ID。协议字段为 msgid。
        user_id: 用户 ID。协议字段为 userid。
        limit: 每页返回数量上限。
        cursor: 分页游标。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    limit: int
    cursor: str


class GetGroupMsgSendResultResponse(StatusResponse):
    """获取企业群发成员执行结果的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        send_list: 群成员发送结果列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    send_list: JSONValue = Field(None, description="群成员发送结果列表")


class GetGroupMsgTaskBody(TypedDict, total=False):
    """获取群发成员发送任务列表的 JSON 业务字段.

    Attributes:
        msg_id: 消息 ID。协议字段为 msgid。
        limit: 每页返回数量上限。
        cursor: 分页游标。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]
    limit: int
    cursor: str


class GetGroupMsgTaskResponse(StatusResponse):
    """获取群发成员发送任务列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        task_list: 群发成员发送任务列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    task_list: JSONValue = Field(None, description="群发成员发送任务列表")


class GetInterceptRuleBody(TypedDict, total=False):
    """获取敏感词规则详情的 JSON 业务字段.

    Attributes:
        rule_id: 规则 ID。
    """

    rule_id: Required[str]


class GetInterceptRuleListResponse(StatusResponse):
    """获取敏感词规则列表的返回字段.

    Attributes:
        rule_list: 规则列表。
    """

    rule_list: JSONValue = Field(None, description="rule_list")


class GetInterceptRuleResponse(StatusResponse):
    """获取敏感词规则详情的返回字段.

    Attributes:
        rule: 规则。
    """

    rule: JSONValue = Field(None, description="rule")


class GetMomentCommentsBody(TypedDict, total=False):
    """获取客户朋友圈的互动数据的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈 ID。
        user_id: 用户 ID。协议字段为 userid。
    """

    moment_id: Required[str]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetMomentCommentsResponse(StatusResponse):
    """获取客户朋友圈的互动数据的返回字段.

    Attributes:
        comment_list: 评论列表。
        like_list: 点赞列表。
    """

    comment_list: JSONValue = Field(None, description="评论列表")
    like_list: JSONValue = Field(None, description="点赞列表")


class GetMomentCustomerListBody(TypedDict, total=False):
    """获取客户朋友圈发表时选择的可见范围的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈 ID。
        user_id: 用户 ID。协议字段为 userid。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    moment_id: Required[str]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    cursor: str
    limit: int


class GetMomentCustomerListResponse(StatusResponse):
    """获取客户朋友圈发表时选择的可见范围的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        customer_list: 成员可见客户列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    customer_list: JSONValue = Field(None, description="成员可见客户列表")


class GetMomentListBody(TypedDict, total=False):
    """获取企业全部的发表列表的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
        creator: 创建人。
        filter_type: 过滤类型。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    start_time: Required[int]
    end_time: Required[int]
    creator: str
    filter_type: int
    cursor: str
    limit: int


class GetMomentListResponse(StatusResponse):
    """获取企业全部的发表列表的返回字段.

    Attributes:
        next_cursor: 分页游标，下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        moment_list: 朋友圈列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    moment_list: JSONValue = Field(None, description="朋友圈列表")


class GetMomentSendResultBody(TypedDict, total=False):
    """获取客户朋友圈发表后的可见客户列表的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈 ID。
        user_id: 用户 ID。协议字段为 userid。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    moment_id: Required[str]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    cursor: str
    limit: int


class GetMomentSendResultResponse(StatusResponse):
    """获取客户朋友圈发表后的可见客户列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        customer_list: 成员发送成功客户列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    customer_list: JSONValue = Field(None, description="成员发送成功客户列表")


class GetMomentTaskBody(TypedDict, total=False):
    """获取客户朋友圈企业发表的列表的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈 ID。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    moment_id: Required[str]
    cursor: str
    limit: int


class GetMomentTaskResponse(StatusResponse):
    """获取客户朋友圈企业发表的列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        task_list: 发表任务列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    task_list: JSONValue = Field(None, description="发表任务列表")


class GetMomentTaskResultResponse(StatusResponse):
    """获取任务创建结果的返回字段.

    Attributes:
        status: 任务状态，整型，1表示开始创建任务，2表示正在创建任务中，3表示创建任务已完成。
        type: 操作类型，字节串，此处固定为add_moment_task。
        result: 详细的处理结果。
    """

    status: JSONValue = Field(
        None,
        description="任务状态，整型，1表示开始创建任务，2表示正在创建任务中，3表示创建任务已完成",
    )
    type: JSONValue = Field(
        None, description="操作类型，字节串，此处固定为add_moment_task"
    )
    result: JSONValue = Field(None, description="详细的处理结果")


class GetNewExternalUserIdBody(TypedDict, total=False):
    """转换external_userid的 JSON 业务字段.

    Attributes:
        external_user_id_list: 外部联系人 ID 列表。协议字段为 external_userid_list。
    """

    external_user_id_list: Required[
        Annotated[list[str], Field(alias="external_userid_list")]
    ]


class GetNewExternalUserIdResponse(StatusResponse):
    """转换external_userid的返回字段.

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


class GetPendingSubsciberBody(TypedDict, total=False):
    """获取家长信息的 JSON 业务字段.

    Attributes:
        foreign_key: 外部关联键。
    """

    foreign_key: Required[str]


class GetPendingSubsciberResponse(StatusResponse):
    """获取家长信息的返回字段.

    Attributes:
        pending_info: 需要导入的信息。
    """

    pending_info: JSONValue = Field(None, description="需要导入的信息")


class GetProductAlbumBody(TypedDict, total=False):
    """获取商品图册的 JSON 业务字段.

    Attributes:
        product_id: 商品 ID。
    """

    product_id: Required[str]


class GetProductAlbumListBody(TypedDict, total=False):
    """获取商品图册列表的 JSON 业务字段.

    Attributes:
        limit: 每页返回数量上限。
        cursor: 分页游标。
    """

    limit: int
    cursor: str


class GetProductAlbumListResponse(StatusResponse):
    """获取商品图册列表的返回字段.

    Attributes:
        next_cursor: 用于分页查询的游标，字符串类型，用于下一次调用。
        product_list: 商品列表。
    """

    next_cursor: JSONValue = Field(
        None, description="用于分页查询的游标，字符串类型，用于下一次调用"
    )
    product_list: JSONValue = Field(None, description="商品列表")


class GetProductAlbumResponse(StatusResponse):
    """获取商品图册的返回字段.

    Attributes:
        product: 商品详情。
    """

    product: JSONValue = Field(None, description="商品详情")


class GetResponse(StatusResponse):
    """获取客户详情的返回字段.

    Attributes:
        external_contact: 外部联系人。
        follow_user: 跟进成员。
        next_cursor: 分页的cursor，当跟进人多于500人时返回。
    """

    external_contact: JSONValue = Field(None, description="external_contact")
    follow_user: JSONValue = Field(None, description="follow_user")
    next_cursor: JSONValue = Field(
        None, description="分页的cursor，当跟进人多于500人时返回"
    )


class GetStrategyTagListBody(TypedDict, total=False):
    """获取指定规则组下的企业客户标签的 JSON 业务字段.

    Attributes:
        strategy_id: 策略 ID。
        tag_id: 标签 ID。
        group_id: 分组 ID。
    """

    strategy_id: int
    tag_id: list[str]
    group_id: list[str]


class GetStrategyTagListResponse(StatusResponse):
    """获取指定规则组下的企业客户标签的返回字段.

    Attributes:
        tag_group: 标签组列表。
    """

    tag_group: JSONValue = Field(None, description="标签组列表")


class GetSubscribeModeResponse(StatusResponse):
    """获取关注「学校通知」的模式的返回字段.

    Attributes:
        subscribe_mode: 关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入。
    """

    subscribe_mode: JSONValue = Field(
        None, description="关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入"
    )


class GetSubscribeQrCodeResponse(StatusResponse):
    """获取「学校通知」二维码的返回字段.

    Attributes:
        qr_code_big: 1200px的大尺寸二维码。协议字段为 qrcode_big。
        qr_code_middle: 430px的中尺寸二维码。协议字段为 qrcode_middle。
        qr_code_thumb: 258px的小尺寸二维码。协议字段为 qrcode_thumb。
    """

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
    """获取待分配的离职成员列表的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        page_size: 每页记录数。
        page_id: 页面 ID。
    """

    cursor: str
    page_size: int
    page_id: int


class GetUnassignedListResponse(StatusResponse):
    """获取待分配的离职成员列表的返回字段.

    Attributes:
        info: 信息。
        is_last: 是否是最后一条记录。
        next_cursor: 分页查询游标,已经查完则返回空("")，使用```page_id```作为查询参数时不返回。
    """

    info: JSONValue = Field(None, description="info")
    is_last: JSONValue = Field(None, description="是否是最后一条记录")
    next_cursor: JSONValue = Field(
        None,
        description='分页查询游标,已经查完则返回空("")，使用```page_id```作为查询参数时不返回',
    )


class GetUserBehaviorDataBody(TypedDict, total=False):
    """获取「联系客户统计」数据的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        party_id: 部门 ID。协议字段为 partyid。
        start_time: 开始时间。
        end_time: 结束时间。
    """

    user_id: Annotated[list[str], Field(alias="userid")]
    party_id: Annotated[list[int], Field(alias="partyid")]
    start_time: Required[int]
    end_time: Required[int]


class GetUserBehaviorDataResponse(StatusResponse):
    """获取「联系客户统计」数据的返回字段.

    Attributes:
        behavior_data: 行为数据。
    """

    behavior_data: JSONValue = Field(None, description="behavior_data")


class ListContactWayBody(TypedDict, total=False):
    """获取企业已配置的「联系我」列表的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    start_time: int
    end_time: int
    cursor: str
    limit: int


class ListContactWayResponse(StatusResponse):
    """获取企业已配置的「联系我」列表的返回字段.

    Attributes:
        contact_way: 联系人方式。
        next_cursor: 分页参数，用于查询下一个分页的数据，**为空时表示没有更多的分页。
    """

    contact_way: JSONValue = Field(None, description="contact_way")
    next_cursor: JSONValue = Field(
        None,
        description="分页参数，用于查询下一个分页的数据，**为空时表示没有更多的分页",
    )


class ListFollowRuleResponse(StatusResponse):
    """获取家长可添加老师的规则配置的返回字段.

    Attributes:
        follow_rule: 企业关注者（家长）可以添加企业成员（老师）好友的规则。
    """

    follow_rule: JSONValue = Field(
        None, description="企业关注者（家长）可以添加企业成员（老师）好友的规则"
    )


class ListPendingSubsciberBody(TypedDict, total=False):
    """获取家长列表的 JSON 业务字段.

    Attributes:
        offset: 分页偏移量。
        limit: 每页返回数量上限。
    """

    offset: Required[int]
    limit: Required[int]


class ListPendingSubsciberResponse(StatusResponse):
    """获取家长列表的返回字段.

    Attributes:
        total: 数据总条数。
        pending_info: 需要导入的信息，一次最多可获取1000条。
    """

    total: JSONValue = Field(None, description="数据总条数")
    pending_info: JSONValue = Field(
        None, description="需要导入的信息，一次最多可获取1000条"
    )


class ListResponse(StatusResponse):
    """获取客户列表的返回字段.

    Attributes:
        external_user_id: 外部联系人的userid列表。协议字段为 external_userid。
    """

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="外部联系人的userid列表"
    )


class ListSubscriberBody(TypedDict, total=False):
    """获取已关注「学校通知」的家长列表的 JSON 业务字段.

    Attributes:
        tag_id: 标签 ID。
        offset: 分页偏移量。
        limit: 每页返回数量上限。
    """

    tag_id: str
    offset: int
    limit: int


class ListSubscriberResponse(StatusResponse):
    """获取已关注「学校通知」的家长列表的返回字段.

    Attributes:
        external_subscriber: 外部关注者（家长）的信息列表。
    """

    external_subscriber: JSONValue = Field(
        None, description="外部关注者（家长）的信息列表"
    )


class MarkTagBody(TypedDict, total=False):
    """编辑客户企业标签的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
        add_tag: 要添加的标签。
        remove_tag: 移除的标签。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    add_tag: list[str]
    remove_tag: list[str]


class OpenGidToChatIdBody(TypedDict, total=False):
    """客户群opengid转换的 JSON 业务字段.

    Attributes:
        open_gid: 群开放标识。协议字段为 opengid。
    """

    open_gid: Required[Annotated[str, Field(alias="opengid")]]


class RemarkBody(TypedDict, total=False):
    """修改客户备注信息的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
        remark: 备注。
        description: 描述。
        remark_company: 备注公司名。
        remark_mobiles: 备注手机号列表。
        remark_pic_media_id: 备注图片素材 ID。协议字段为 remark_pic_mediaid。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    remark: str
    description: str
    remark_company: str
    remark_mobiles: list[str]
    remark_pic_media_id: Annotated[str, Field(alias="remark_pic_mediaid")]


class RemindGroupMsgSendBody(TypedDict, total=False):
    """提醒成员群发的 JSON 业务字段.

    Attributes:
        msg_id: 消息 ID。协议字段为 msgid。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]


class RemoveSubscriberBody(TypedDict, total=False):
    """移除已关注「学校通知」的家长的 JSON 业务字段.

    Attributes:
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
    """

    external_user_id: Required[Annotated[list[str], Field(alias="external_userid")]]


class SendWelcomeMsgBody(TypedDict, total=False):
    """发送新客户欢迎语的 JSON 业务字段.

    Attributes:
        welcome_code: 欢迎语凭证。
        text: 文本内容。
        attachments: 附件列表。
    """

    welcome_code: Required[str]
    text: JSONObject
    attachments: list[JSONObject]


class SetSubscribeModeBody(TypedDict, total=False):
    """设置关注「学校通知」的模式的 JSON 业务字段.

    Attributes:
        subscribe_mode: 订阅方式。
    """

    subscribe_mode: Required[int]


class ToServiceExternalUserIdBody(TypedDict, total=False):
    """代开发应用external_userid转换的 JSON 业务字段.

    Attributes:
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]


class TransferBody(TypedDict, total=False):
    """离职成员的外部联系人再分配的 JSON 业务字段.

    Attributes:
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
        handover_user_id: 移交人用户 ID。协议字段为 handover_userid。
        takeover_user_id: 接管人用户 ID。协议字段为 takeover_userid。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    handover_user_id: Required[Annotated[str, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[str, Field(alias="takeover_userid")]]


class TransferCustomerBody(TypedDict, total=False):
    """分配在职成员的客户的 JSON 业务字段.

    Attributes:
        handover_user_id: 移交人用户 ID。协议字段为 handover_userid。
        takeover_user_id: 接管人用户 ID。协议字段为 takeover_userid。
        external_user_id: 外部联系人 ID。协议字段为 external_userid。
        transfer_success_msg: 转账成功提示。
    """

    handover_user_id: Required[Annotated[str, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[str, Field(alias="takeover_userid")]]
    external_user_id: Required[Annotated[list[str], Field(alias="external_userid")]]
    transfer_success_msg: str


class TransferCustomerResponse(StatusResponse):
    """分配在职成员的客户的返回字段.

    Attributes:
        customer: 客户。
    """

    customer: JSONValue = Field(None, description="customer")


class TransferResultBody(TypedDict, total=False):
    """查询客户接替状态的 JSON 业务字段.

    Attributes:
        handover_user_id: 移交人用户 ID。协议字段为 handover_userid。
        takeover_user_id: 接管人用户 ID。协议字段为 takeover_userid。
        cursor: 分页游标。
    """

    handover_user_id: Required[Annotated[str, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[str, Field(alias="takeover_userid")]]
    cursor: str


class TransferResultResponse(StatusResponse):
    """查询客户接替状态的返回字段.

    Attributes:
        customer: 客户。
        next_cursor: 下个分页的起始cursor。
    """

    customer: JSONValue = Field(None, description="customer")
    next_cursor: JSONValue = Field(None, description="下个分页的起始cursor")


class UpdateContactWayBody(TypedDict, total=False):
    """更新企业已配置的「联系我」方式的 JSON 业务字段.

    Attributes:
        config_id: 配置 ID。
        remark: 备注。
        skip_verify: 是否跳过验证。
        style: 样式。
        state: 状态码。
        user: 用户信息。
        party: 部门。
        expires_in: 有效时长。
        chat_expires_in: 会话有效时长。
        union_id: 微信开放平台用户标识。协议字段为 unionid。
        mark_source: 是否标记客户来源。
        conclusions: 结论。
    """

    config_id: Required[str]
    remark: str
    skip_verify: bool
    style: int
    state: str
    user: list[str]
    party: list[int]
    expires_in: int
    chat_expires_in: int
    union_id: Annotated[str, Field(alias="unionid")]
    mark_source: bool
    conclusions: JSONObject


class UpdateInterceptRuleBody(TypedDict, total=False):
    """修改敏感词规则的 JSON 业务字段.

    Attributes:
        rule_id: 规则 ID。
        rule_name: 规则名称。
        word_list: 词语列表。
        extra_rule: 额外规则。
        intercept_type: 拦截类型。
        add_applicable_range: 新增适用范围。
        remove_applicable_range: 移除的适用范围。
    """

    rule_id: Required[str]
    rule_name: str
    word_list: list[str]
    extra_rule: JSONObject
    intercept_type: int
    add_applicable_range: JSONObject
    remove_applicable_range: JSONObject


class UpdatePendingSubsciberBody(TypedDict, total=False):
    """修改家长信息的 JSON 业务字段.

    Attributes:
        student_name: 学生姓名。
        tag_id: 标签 ID。
        mobile: 手机号。
        relation: 关联关系。
    """

    student_name: Required[str]
    tag_id: Required[str]
    mobile: Required[str]
    relation: Required[str]


class UpdateProductAlbumBody(TypedDict, total=False):
    """编辑商品图册的 JSON 业务字段.

    Attributes:
        product_id: 商品 ID。
        description: 描述。
        price: 价格。
        product_sn: 商品序列号。
        attachments: 附件列表。
    """

    product_id: Required[str]
    description: str
    price: int
    product_sn: str
    attachments: list[JSONObject]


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


class PendingSubscriber(TypedDict):
    """待处理的订阅成员.

    Attributes:
        student_name: 学生姓名。
        mobile: 手机号。
    """

    student_name: str
    mobile: str


class DelPendingSubsciberBody(TypedDict):
    """批量删除家长的请求体.

    Attributes:
        pending_info: 待处理信息。
    """

    pending_info: list[PendingSubscriber]
