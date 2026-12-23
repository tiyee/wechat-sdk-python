"""公众号语音识别与翻译的数据模型."""

from typing import Literal, Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse


class AddVoiceToRecoForTextParams(BaseRequest):
    """上传语音文件并提交语音转文字识别任务的查询参数.

    Attributes:
        format: 文件格式（只支持mp3，16k，单声道，最大1M）。
        voice_id: 语音唯一标识。
        lang: 语言，zh_CN 或 en_US，默认中文。
    """

    format: Literal["mp3"] = Field(
        description="文件格式（只支持mp3，16k，单声道，最大1M）"
    )
    voice_id: str = Field(min_length=1, description="语音唯一标识")
    lang: Optional[Literal["zh_CN", "en_US"]] = Field(
        "zh_CN", description="语言，zh_CN 或 en_US，默认中文"
    )


class QueryRecoResultForTextParams(BaseRequest):
    """根据语音任务标识查询转写结果的查询参数.

    Attributes:
        voice_id: 语音唯一标识。
        lang: 语言，zh_CN 或 en_US，默认中文。
    """

    voice_id: str = Field(min_length=1, description="语音唯一标识")
    lang: Optional[Literal["zh_CN", "en_US"]] = Field(
        "zh_CN", description="语言，zh_CN 或 en_US，默认中文"
    )


class TranslateContentParams(BaseRequest):
    """将文本从指定源语言翻译为目标语言的查询参数.

    Attributes:
        l_from: 源语言，zh_CN 或 en_US。协议字段为 lfrom。
        l_to: 目标语言，zh_CN 或 en_US。协议字段为 lto。
    """

    l_from: str = Field(alias="lfrom", description="源语言，zh_CN 或 en_US")
    l_to: str = Field(alias="lto", description="目标语言，zh_CN 或 en_US")


class QueryRecoResultForTextResponse(BaseResponse):
    """根据语音任务标识查询转写结果的响应数据.

    Attributes:
        result: 识别结果。
    """

    result: Optional[str] = Field(None, description="识别结果")


class TranslateContentResponse(BaseResponse):
    """将文本从指定源语言翻译为目标语言的响应数据.

    Attributes:
        from_content: 原文内容。
        to_content: 译文内容。
    """

    from_content: Optional[str] = Field(None, description="原文内容")
    to_content: Optional[str] = Field(None, description="译文内容")
