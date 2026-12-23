"""企业微信接口的查询参数及协议字段名."""

from typing import Literal, Optional

from pydantic import Field

from ...core.models import BaseRequest


class AccessTokenParams(BaseRequest):
    """获取接口调用凭据的查询参数.

    Attributes:
        access_token: 查询新企业注册状态返回的 contact_sync.access_token。
    """

    access_token: str = Field(
        min_length=1, description="查询新企业注册状态返回的 contact_sync.access_token。"
    )


class AgentIdParams(BaseRequest):
    """企业应用查询参数.

    Attributes:
        agent_id: 目标企业应用的 AgentID。协议字段为 agentid。
    """

    agent_id: int = Field(alias="agentid", description="目标企业应用的 AgentID。")


class ChatIdParams(BaseRequest):
    """群聊查询参数.

    Attributes:
        chat_id: 要查询的群聊 ID。协议字段为 chatid。
    """

    chat_id: str = Field(alias="chatid", min_length=1, description="要查询的群聊 ID。")


class CodeParams(BaseRequest):
    """网页授权码查询参数.

    Attributes:
        code: 用户完成网页授权后取得的临时授权码。
    """

    code: str = Field(min_length=1, description="用户完成网页授权后取得的临时授权码。")


class CorpTokenParams(BaseRequest):
    """企业访问凭据的查询参数.

    Attributes:
        corp_id: 当前调用账号的企业 ID。协议字段为 corpid。
        corp_secret: 当前调用账号的应用密钥。协议字段为 corpsecret。
    """

    corp_id: str = Field(
        alias="corpid", min_length=1, description="当前调用账号的企业 ID"
    )
    corp_secret: str = Field(
        alias="corpsecret", min_length=1, description="当前调用账号的应用密钥"
    )


class DepartmentIdParams(BaseRequest):
    """部门查询参数.

    Attributes:
        department_id: 要操作的通讯录部门 ID。协议字段为 id。
    """

    department_id: int = Field(alias="id", description="要操作的通讯录部门 ID。")


class ExternalContactParams(BaseRequest):
    """外部联系人查询参数.

    Attributes:
        external_user_id: 要查询的外部联系人 ID。协议字段为 external_userid。
        cursor: 翻页游标，首次查询可省略，续页传上次返回的 next_cursor。
    """

    external_user_id: str = Field(
        alias="external_userid", min_length=1, description="要查询的外部联系人 ID。"
    )
    cursor: Optional[str] = Field(
        None, description="翻页游标，首次查询可省略，续页传上次返回的 next_cursor。"
    )


class GroupIdParams(BaseRequest):
    """群组查询参数.

    Attributes:
        group_id: 邮件群组的邮箱地址，用作群组 ID。协议字段为 groupid。
    """

    group_id: str = Field(
        alias="groupid", min_length=1, description="邮件群组的邮箱地址，用作群组 ID。"
    )


class JobIdParams(BaseRequest):
    """异步任务查询参数.

    Attributes:
        job_id: 提交任务时接口返回的任务 ID。协议字段为 jobid。
    """

    job_id: str = Field(
        alias="jobid", min_length=1, description="提交任务时接口返回的任务 ID。"
    )


class JsCodeToSessionParams(BaseRequest):
    """换取登录会话的临时凭证.

    Attributes:
        js_code: 小程序登录时取得的临时登录凭证。
        grant_type: 小程序登录码的授权类型。
    """

    js_code: str = Field(min_length=1, description="小程序登录时取得的临时登录凭证。")
    grant_type: Literal["authorization_code"] = Field(
        "authorization_code", description="小程序登录码的授权类型"
    )


class LivingIdParams(BaseRequest):
    """直播查询参数.

    Attributes:
        living_id: 待查询直播的 ID。协议字段为 livingid。
    """

    living_id: str = Field(
        alias="livingid", min_length=1, description="待查询直播的 ID。"
    )


class MailGroupSearchParams(BaseRequest):
    """邮件组搜索条件.

    Attributes:
        fuzzy: 搜索模式，1 表示模糊搜索，0 表示获取全部。
        group_id: 模糊搜索邮件群组时用于匹配邮箱地址的搜索词。协议字段为 groupid。
    """

    fuzzy: int = Field(
        ge=0, le=1, description="搜索模式，1 表示模糊搜索，0 表示获取全部。"
    )
    group_id: Optional[str] = Field(
        None,
        alias="groupid",
        description="模糊搜索邮件群组时用于匹配邮箱地址的搜索词。",
    )


class MailSearchParams(BaseRequest):
    """邮件搜索条件.

    Attributes:
        fuzzy: 搜索模式，1 表示模糊搜索，0 表示获取全部。
        email: 用于匹配公共邮箱的邮件地址。
    """

    fuzzy: int = Field(
        ge=0, le=1, description="搜索模式，1 表示模糊搜索，0 表示获取全部。"
    )
    email: Optional[str] = Field(None, description="用于匹配公共邮箱的邮件地址。")


class MediaTypeParams(BaseRequest):
    """素材类型查询参数.

    Attributes:
        media_type: 上传素材的类型，按此接口支持的微信素材类型填写。协议字段为 type。
    """

    media_type: str = Field(
        alias="type",
        min_length=1,
        description="上传素材的类型，按此接口支持的微信素材类型填写。",
    )


class MemberDepartmentParams(BaseRequest):
    """部门成员查询参数.

    Attributes:
        department_id: 用于限定查询范围的部门 ID。
    """

    department_id: int = Field(description="用于限定查询范围的部门 ID。")


class MessageDebugParams(BaseRequest):
    """调试消息的查询参数.

    Attributes:
        debug: 传 1 开启接口调试，可从错误响应获取额外的排查信息。
    """

    debug: Optional[int] = Field(
        None,
        ge=0,
        le=1,
        description="传 1 开启接口调试，可从错误响应获取额外的排查信息。",
    )


class OpenKfIdParams(BaseRequest):
    """客服账号查询参数.

    Attributes:
        open_kf_id: 要查询接待人员的微信客服账号 ID。协议字段为 open_kfid。
    """

    open_kf_id: str = Field(
        alias="open_kfid", min_length=1, description="要查询接待人员的微信客服账号 ID。"
    )


class OptionalDepartmentIdParams(BaseRequest):
    """可选的部门筛选参数.

    Attributes:
        department_id: 用于限定查询范围的部门 ID。协议字段为 id。
    """

    department_id: Optional[int] = Field(
        None, alias="id", description="用于限定查询范围的部门 ID。"
    )


class ResponseCodeParams(BaseRequest):
    """响应码查询参数.

    Attributes:
        response_code: 机器人收到消息时取得的响应码，用于回复该消息。
    """

    response_code: str = Field(
        min_length=1, description="机器人收到消息时取得的响应码，用于回复该消息。"
    )


class RobotIdParams(BaseRequest):
    """机器人查询参数.

    Attributes:
        robot_id: 会话存档记录中要查询的机器人 ID。
    """

    robot_id: str = Field(min_length=1, description="会话存档记录中要查询的机器人 ID。")


class ServiceMediaParams(BaseRequest):
    """客服素材查询参数.

    Attributes:
        media_type: 上传素材的类型，按此接口支持的微信素材类型填写。协议字段为 type。
        attachment_type: 收银台场景填 3，普通临时素材上传时省略。
    """

    media_type: str = Field(
        alias="type",
        min_length=1,
        description="上传素材的类型，按此接口支持的微信素材类型填写。",
    )
    attachment_type: Optional[int] = Field(
        None, description="收银台场景填 3，普通临时素材上传时省略。"
    )


class SizeTypeParams(BaseRequest):
    """尺寸和类型查询参数.

    Attributes:
        size_type: 加入企业二维码的尺寸档位。1、2、3、4 分别对应边长 171、399、741、2052 像素的正方形图片。
    """

    size_type: Optional[int] = Field(
        None,
        ge=1,
        le=4,
        description="加入企业二维码的尺寸档位。1、2、3、4 分别对应边长 171、399、741、2052 像素的正方形图片。",
    )


class TagIdParams(BaseRequest):
    """标签查询参数.

    Attributes:
        tag_id: 待操作的通讯录标签 ID。协议字段为 tagid。
    """

    tag_id: int = Field(alias="tagid", description="待操作的通讯录标签 ID。")


class TicketTypeParams(BaseRequest):
    """票据类型查询参数.

    Attributes:
        ticket_type: agent_config 用于应用 JS-SDK 签名，wx_card 用于卡券签名。协议字段为 type。
    """

    ticket_type: str = Field(
        alias="type",
        min_length=1,
        description="agent_config 用于应用 JS-SDK 签名，wx_card 用于卡券签名。",
    )


class UploadAttachmentParams(BaseRequest):
    """上传附件的查询参数.

    Attributes:
        media_type: 上传素材的类型，按此接口支持的微信素材类型填写。
        attachment_type: 附件用途，1 表示客户朋友圈，2 表示商品图册。
    """

    media_type: str = Field(
        min_length=1, description="上传素材的类型，按此接口支持的微信素材类型填写。"
    )
    attachment_type: int = Field(
        ge=1, le=2, description="附件用途，1 表示客户朋友圈，2 表示商品图册。"
    )


class UserIdParams(BaseRequest):
    """成员查询参数.

    Attributes:
        user_id: 企业通讯录中的成员 UserID。协议字段为 userid。
    """

    user_id: str = Field(
        alias="userid", min_length=1, description="企业通讯录中的成员 UserID。"
    )


class WebhookKeyParams(BaseRequest):
    """群机器人 Webhook 标识.

    Attributes:
        key: 目标 Webhook 地址中的 key。
    """

    key: str = Field(min_length=1, description="目标 Webhook 地址中的 key。")


class WebhookUploadParams(BaseRequest):
    """群机器人素材上传参数.

    Attributes:
        key: Webhook 地址中的 key，用于标识目标群机器人。
        media_type: 上传素材的类型，按此接口支持的微信素材类型填写。协议字段为 type。
    """

    key: str = Field(
        min_length=1, description="Webhook 地址中的 key，用于标识目标群机器人。"
    )
    media_type: str = Field(
        alias="type",
        min_length=1,
        description="上传素材的类型，按此接口支持的微信素材类型填写。",
    )
