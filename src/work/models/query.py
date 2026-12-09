"""企业微信接口的查询参数及协议字段名。"""

from typing import Literal, Optional

from pydantic import Field

from ...core.models import BaseRequest


class AccessTokenParams(BaseRequest):
    access_token: str = Field(
        min_length=1, description="查询新企业注册状态返回的 contact_sync.access_token。"
    )


class AgentIdParams(BaseRequest):
    agent_id: int = Field(alias="agentid", description="目标企业应用的 AgentID。")


class ChatIdParams(BaseRequest):
    chat_id: str = Field(alias="chatid", min_length=1, description="要查询的群聊 ID。")


class CodeParams(BaseRequest):
    code: str = Field(min_length=1, description="用户完成网页授权后取得的临时授权码。")


class CorpTokenParams(BaseRequest):
    corp_id: str = Field(
        alias="corpid", min_length=1, description="当前调用账号的企业 ID"
    )
    corp_secret: str = Field(
        alias="corpsecret", min_length=1, description="当前调用账号的应用密钥"
    )


class DepartmentIdParams(BaseRequest):
    department_id: int = Field(alias="id", description="要操作的通讯录部门 ID。")


class ExternalContactParams(BaseRequest):
    external_user_id: str = Field(
        alias="external_userid", min_length=1, description="要查询的外部联系人 ID。"
    )
    cursor: Optional[str] = Field(
        None, description="翻页游标，首次查询可省略，续页传上次返回的 next_cursor。"
    )


class GroupIdParams(BaseRequest):
    group_id: str = Field(
        alias="groupid", min_length=1, description="邮件群组的邮箱地址，用作群组 ID。"
    )


class JobIdParams(BaseRequest):
    job_id: str = Field(
        alias="jobid", min_length=1, description="提交任务时接口返回的任务 ID。"
    )


class JsCodeToSessionParams(BaseRequest):
    js_code: str = Field(min_length=1, description="小程序登录时取得的临时登录凭证。")
    grant_type: Literal["authorization_code"] = Field(
        "authorization_code", description="小程序登录码的授权类型"
    )


class LivingIdParams(BaseRequest):
    living_id: str = Field(
        alias="livingid", min_length=1, description="待查询直播的 ID。"
    )


class MailGroupSearchParams(BaseRequest):
    fuzzy: int = Field(
        ge=0, le=1, description="搜索模式，1 表示模糊搜索，0 表示获取全部。"
    )
    group_id: Optional[str] = Field(
        None,
        alias="groupid",
        description="模糊搜索邮件群组时用于匹配邮箱地址的搜索词。",
    )


class MailSearchParams(BaseRequest):
    fuzzy: int = Field(
        ge=0, le=1, description="搜索模式，1 表示模糊搜索，0 表示获取全部。"
    )
    email: Optional[str] = Field(None, description="用于匹配公共邮箱的邮件地址。")


class MediaTypeParams(BaseRequest):
    media_type: str = Field(
        alias="type",
        min_length=1,
        description="上传素材的类型，按此接口支持的微信素材类型填写。",
    )


class MemberDepartmentParams(BaseRequest):
    department_id: int = Field(description="用于限定查询范围的部门 ID。")


class MessageDebugParams(BaseRequest):
    debug: Optional[int] = Field(
        None,
        ge=0,
        le=1,
        description="传 1 开启接口调试，可从错误响应获取额外的排查信息。",
    )


class OpenKfIdParams(BaseRequest):
    open_kf_id: str = Field(
        alias="open_kfid", min_length=1, description="要查询接待人员的微信客服账号 ID。"
    )


class OptionalDepartmentIdParams(BaseRequest):
    department_id: Optional[int] = Field(
        None, alias="id", description="用于限定查询范围的部门 ID。"
    )


class ResponseCodeParams(BaseRequest):
    response_code: str = Field(
        min_length=1, description="机器人收到消息时取得的响应码，用于回复该消息。"
    )


class RobotIdParams(BaseRequest):
    robot_id: str = Field(min_length=1, description="会话存档记录中要查询的机器人 ID。")


class ServiceMediaParams(BaseRequest):
    media_type: str = Field(
        alias="type",
        min_length=1,
        description="上传素材的类型，按此接口支持的微信素材类型填写。",
    )
    attachment_type: Optional[int] = Field(
        None, description="收银台场景填 3，普通临时素材上传时省略。"
    )


class SizeTypeParams(BaseRequest):
    size_type: Optional[int] = Field(
        None,
        ge=1,
        le=4,
        description="加入企业二维码的尺寸档位。1、2、3、4 分别对应边长 171、399、741、2052 像素的正方形图片。",
    )


class TagIdParams(BaseRequest):
    tag_id: int = Field(alias="tagid", description="待操作的通讯录标签 ID。")


class TicketTypeParams(BaseRequest):
    ticket_type: str = Field(
        alias="type",
        min_length=1,
        description="agent_config 用于应用 JS-SDK 签名，wx_card 用于卡券签名。",
    )


class UploadAttachmentParams(BaseRequest):
    media_type: str = Field(
        min_length=1, description="上传素材的类型，按此接口支持的微信素材类型填写。"
    )
    attachment_type: int = Field(
        ge=1, le=2, description="附件用途，1 表示客户朋友圈，2 表示商品图册。"
    )


class UserIdParams(BaseRequest):
    user_id: str = Field(
        alias="userid", min_length=1, description="企业通讯录中的成员 UserID。"
    )


class WebhookKeyParams(BaseRequest):
    key: str = Field(min_length=1, description="目标 Webhook 地址中的 key。")


class WebhookUploadParams(BaseRequest):
    key: str = Field(
        min_length=1, description="Webhook 地址中的 key，用于标识目标群机器人。"
    )
    media_type: str = Field(
        alias="type",
        min_length=1,
        description="上传素材的类型，按此接口支持的微信素材类型填写。",
    )
