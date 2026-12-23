"""小程序安全中心内容安全的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class MediaCheckAsyncResponse(BaseResponse):
    """异步检查音频或图片的内容安全的响应数据.

    Attributes:
        trace_id: 唯一请求标识，标记单次请求，用于匹配异步推送结果。
    """

    trace_id: Optional[str] = Field(
        None, description="唯一请求标识，标记单次请求，用于匹配异步推送结果"
    )


class MsgSecCheckDetail(BaseResponse):
    """详细检测结果条目.

    Attributes:
        strategy: 策略类型。
        err_code: 错误码，仅当该值为0时，该项结果有效。协议字段为 errcode。
        suggest: 建议，有risky、pass、review三种值。
        label: 命中标签枚举值，100 正常。
        keyword: 命中的自定义关键词。
        prob: 0-100，代表置信度，越高代表越有可能属于当前返回的标签（label）。
        level: 内容安全检测等级。
    """

    strategy: Optional[str] = Field(None, description="策略类型")
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="错误码，仅当该值为0时，该项结果有效"
    )
    suggest: Optional[str] = Field(
        None, description="建议，有risky、pass、review三种值"
    )
    label: Optional[JSONNumber] = Field(None, description="命中标签枚举值，100 正常")
    keyword: Optional[str] = Field(None, description="命中的自定义关键词")
    prob: Optional[JSONNumber] = Field(
        None,
        description="0-100，代表置信度，越高代表越有可能属于当前返回的标签（label）",
    )
    level: Optional[int] = Field(None, description="内容安全检测等级")


class MsgSecCheckResult(BaseResponse):
    """综合结果的字段.

    Attributes:
        suggest: 建议，有risky、pass、review三种值。
        label: 命中标签枚举值，100 正常。
    """

    suggest: Optional[str] = Field(
        None, description="建议，有risky、pass、review三种值"
    )
    label: Optional[JSONNumber] = Field(None, description="命中标签枚举值，100 正常")


class MsgSecCheckResponse(BaseResponse):
    """检查用户发布的文本是否含有违规内容的响应数据.

    Attributes:
        detail: 详细检测结果。
        trace_id: 唯一请求标识，标记单次请求。
        result: 综合结果。
    """

    detail: Optional[list[MsgSecCheckDetail]] = Field(None, description="详细检测结果")
    trace_id: Optional[str] = Field(None, description="唯一请求标识，标记单次请求")
    result: Optional[MsgSecCheckResult] = Field(None, description="综合结果")


class MediaCheckAsyncRequest(BaseRequest):
    """异步检查音频或图片的内容安全的请求参数.

    Attributes:
        media_url: 要检测的图片或音频的url。
        media_type: 1:音频;2:图片。
        version: 接口版本号，2.0版本为固定值2。
        scene: 内容发布场景：1 资料，2 评论，3 论坛，4 社交日志。
        open_id: 用户的openid（用户需在近两小时访问过小程序）。
    """

    media_url: str = Field(description="要检测的图片或音频的url。")
    media_type: int = Field(description="1:音频;2:图片。")
    version: int = Field(description="接口版本号，2.0版本为固定值2。")
    scene: int = Field(description="内容发布场景：1 资料，2 评论，3 论坛，4 社交日志。")
    open_id: str = Field(
        alias="openid", description="用户的openid（用户需在近两小时访问过小程序）。"
    )


class MsgSecCheckRequest(BaseRequest):
    """检查用户发布的文本是否含有违规内容的请求参数.

    Attributes:
        content: 需检测的文本内容，文本字数的上限为2500字，需使用UTF-8编码。
        version: 接口版本号，2.0版本为固定值2。
        scene: 内容发布场景：1 资料，2 评论，3 论坛，4 社交日志。
        open_id: 用户的openid（用户需在近两小时访问过小程序）。
        title: 文本标题，需使用UTF-8编码。
        nickname: 用户昵称，需使用UTF-8编码。
        signature: 个性签名，该参数仅在资料类场景有效(scene=1)，需使用UTF-8编码。
    """

    content: str = Field(
        max_length=2500,
        description="需检测的文本内容，文本字数的上限为2500字，需使用UTF-8编码。",
    )
    version: int = Field(description="接口版本号，2.0版本为固定值2。")
    scene: int = Field(description="内容发布场景：1 资料，2 评论，3 论坛，4 社交日志。")
    open_id: str = Field(
        alias="openid", description="用户的openid（用户需在近两小时访问过小程序）。"
    )
    title: Optional[str] = Field(None, description="文本标题，需使用UTF-8编码。")
    nickname: Optional[str] = Field(None, description="用户昵称，需使用UTF-8编码。")
    signature: Optional[str] = Field(
        None,
        description="个性签名，该参数仅在资料类场景有效(scene=1)，需使用UTF-8编码。",
    )
