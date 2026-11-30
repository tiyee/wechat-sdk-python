from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    StatusResponse,
)


class GetPreviewSettingSettingChapterSetting(BaseResponse):
    chapter_index: Optional[JSONNumber] = Field(
        None,
        description="章节索引，从 0 开始,未设置的章节将使用 default_words 作为预览字数",
    )
    words: Optional[JSONNumber] = Field(None, description="章节字数")


class GetPreviewSettingSetting(BaseResponse):
    book_id: Optional[str] = Field(None, description="作品id")
    default_words: Optional[JSONNumber] = Field(None, description="默认预览字数")
    chapter_setting: Optional[list[GetPreviewSettingSettingChapterSetting]] = Field(
        None, description="章节预览设置"
    )


class GetPreviewSettingResponse(BaseResponse):
    setting: Optional[GetPreviewSettingSetting] = Field(None, description="预览设置")


SetPreviewSettingResponse = StatusResponse


class GetPreviewSettingRequest(BaseRequest):
    book_id: str = Field(description="作品id。")


class SetPreviewSettingRequest(BaseRequest):
    setting: JSONObject = Field(description="预览配置。")
