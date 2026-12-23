"""小程序小说预览的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    StatusResponse,
)


class GetPreviewSettingSettingChapterSetting(BaseResponse):
    """章节预览设置条目.

    Attributes:
        chapter_index: 章节索引，从 0 开始,未设置的章节将使用 default_words 作为预览字数。
        words: 章节字数。
    """

    chapter_index: Optional[JSONNumber] = Field(
        None,
        description="章节索引，从 0 开始,未设置的章节将使用 default_words 作为预览字数",
    )
    words: Optional[JSONNumber] = Field(None, description="章节字数")


class GetPreviewSettingSetting(BaseResponse):
    """预览设置.

    Attributes:
        book_id: 作品id。
        default_words: 默认预览字数。
        chapter_setting: 章节预览设置。
    """

    book_id: Optional[str] = Field(None, description="作品id")
    default_words: Optional[JSONNumber] = Field(None, description="默认预览字数")
    chapter_setting: Optional[list[GetPreviewSettingSettingChapterSetting]] = Field(
        None, description="章节预览设置"
    )


class GetPreviewSettingResponse(BaseResponse):
    """预览设置获取的响应数据.

    Attributes:
        setting: 预览设置。
    """

    setting: Optional[GetPreviewSettingSetting] = Field(None, description="预览设置")


SetPreviewSettingResponse = StatusResponse


class GetPreviewSettingRequest(BaseRequest):
    """预览设置获取的请求参数.

    Attributes:
        book_id: 作品id。
    """

    book_id: str = Field(description="作品id。")


class SetPreviewSettingRequest(BaseRequest):
    """修改小说的默认预览字数和指定章节的预览字数的请求参数.

    Attributes:
        setting: 预览配置。
    """

    setting: JSONObject = Field(description="预览配置。")
