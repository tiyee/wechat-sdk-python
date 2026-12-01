from typing import Literal, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddVoiceToRecoForTextParams(BaseRequest):
    format: Literal["mp3"] = Field(
        description="文件格式（只支持mp3，16k，单声道，最大1M）"
    )
    voice_id: str = Field(min_length=1, description="语音唯一标识")
    lang: Optional[Literal["zh_CN", "en_US"]] = Field(
        "zh_CN", description="语言，zh_CN 或 en_US，默认中文"
    )


class QueryRecoResultForTextParams(BaseRequest):
    voice_id: str = Field(min_length=1, description="语音唯一标识")
    lang: Optional[Literal["zh_CN", "en_US"]] = Field(
        "zh_CN", description="语言，zh_CN 或 en_US，默认中文"
    )


class TranslateContentParams(BaseRequest):
    l_from: str = Field(alias="lfrom", description="源语言，zh_CN 或 en_US")
    l_to: str = Field(alias="lto", description="目标语言，zh_CN 或 en_US")


class QueryRecoResultForTextResponse(BaseResponse):
    result: Optional[str] = Field(None, description="识别结果")


class TranslateContentResponse(BaseResponse):
    from_content: Optional[str] = Field(None, description="原文内容")
    to_content: Optional[str] = Field(None, description="译文内容")
