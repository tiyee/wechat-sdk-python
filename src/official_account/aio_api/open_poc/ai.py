# Generated from src/official_account/api/open_poc/ai.py by tools/generate_aio_api.py.
"""微信公众号 open_poc/ai 接口。"""

from typing import Annotated, Optional

from wechat_sdk.core.models import max_utf8_bytes
from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.open_poc.ai import (
    AddVoiceToRecoForTextParams,
    QueryRecoResultForTextParams,
    QueryRecoResultForTextResponse,
    StatusResponse,
    TranslateContentParams,
    TranslateContentResponse,
)

from ....core.request import File


class AIAPI(OfficialAccountAPI):
    @validate_request
    async def add_voice_to_reco_for_text(
        self,
        format: str,
        voice_id: str,
        media: File,
        *,
        lang: Optional[str] = "zh_CN",
    ) -> StatusResponse:
        """接口英文名：addVoiceTorecoForText

        该接口用于上传语音文件并提交语音转文字识别任务。

        :param format: 文件格式（只支持mp3，16k，单声道，最大1M）。
        :type format: str
        :param voice_id: 语音唯一标识。
        :type voice_id: str
        :param media: 语音内容。
        :type media: File
        :param lang: 语言，zh_CN 或 en_US，默认中文。
        :type lang: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_addvoicetorecofortext.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_addvoicetorecofortext.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ai/api_addvoicetorecofortext.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ai/api_addvoicetorecofortext.md
        """
        return await self._upload(
            "/cgi-bin/media/voice/addvoicetorecofortext",
            "media",
            media,
            maximum_bytes=1024 * 1024,
            params=parse_query(
                AddVoiceToRecoForTextParams,
                {"format": format, "voice_id": voice_id, "lang": lang},
            ),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def query_reco_result_for_text(
        self,
        voice_id: str,
        *,
        lang: Optional[str] = "zh_CN",
    ) -> QueryRecoResultForTextResponse:
        """接口英文名：queryRecoResultForText

        该接口用于根据语音任务标识查询转写结果。

        :param voice_id: 语音唯一标识。
        :type voice_id: str
        :param lang: 语言，zh_CN 或 en_US，默认中文。
        :type lang: Optional[str]
        :returns: QueryRecoResultForTextResponse 对象中的 result 表示识别结果。
        :rtype: QueryRecoResultForTextResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        请在上传语音后 10 秒内查询识别结果。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_queryrecoresultfortext.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_queryrecoresultfortext.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ai/api_queryrecoresultfortext.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ai/api_queryrecoresultfortext.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/media/voice/queryrecoresultfortext",
            params=parse_query(
                QueryRecoResultForTextParams, {"voice_id": voice_id, "lang": lang}
            ),
            result_processor=response_parser(QueryRecoResultForTextResponse),
        )

    @renamed_keywords(lfrom="l_from", lto="l_to")
    @validate_request
    async def translate_content(
        self, l_from: str, l_to: str, content: Annotated[str, max_utf8_bytes(600)]
    ) -> TranslateContentResponse:
        """接口英文名：translateContent

        该接口用于将文本从指定源语言翻译为目标语言。

        :param l_from: 源语言，zh_CN 或 en_US。
        :type l_from: str
        :param l_to: 目标语言，zh_CN 或 en_US。
        :type l_to: str
        :param content: 源内容(utf8格式，最大600Byte)。
        :type content: Annotated[str, max_utf8_bytes(600)]
        :returns: TranslateContentResponse 对象，包含 from_content、to_content。
        :rtype: TranslateContentResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        原文使用 UTF-8 编码，最多 600 字节。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_translatecontent.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_translatecontent.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ai/api_translatecontent.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ai/api_translatecontent.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/media/voice/translatecontent",
            params=parse_query(TranslateContentParams, {"lfrom": l_from, "lto": l_to}),
            content=content.encode("utf-8"),
            headers={"Content-Type": "text/plain; charset=utf-8"},
            result_processor=response_parser(TranslateContentResponse),
        )
