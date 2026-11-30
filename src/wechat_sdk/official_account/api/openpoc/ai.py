"""微信公众号 openpoc/ai 接口。"""

from typing import Annotated, Optional

from wechat_sdk.core.models import max_utf8_bytes
from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.openpoc.ai import (
    AddVoiceTorecoForTextParams,
    QueryRecoResultForTextParams,
    QueryRecoResultForTextResponse,
    StatusResponse,
    TranslateContentParams,
    TranslateContentResponse,
)

from ....core.request import File
from ...base_api import OfficialAccountAPI


class AIAPI(OfficialAccountAPI):
    @validate_request
    def addvoicetorecofortext(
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
        return self._upload(
            "/cgi-bin/media/voice/addvoicetorecofortext",
            "media",
            media,
            maximum_bytes=1024 * 1024,
            params=parse_query(
                AddVoiceTorecoForTextParams,
                {"format": format, "voice_id": voice_id, "lang": lang},
            ),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def queryrecoresultfortext(
        self,
        voice_id: str,
        *,
        lang: Optional[str] = "zh_CN",
    ) -> AccountResponse[QueryRecoResultForTextResponse]:
        """接口英文名：queryRecoResultForText

        该接口用于根据语音任务标识查询转写结果。

        :param voice_id: 语音唯一标识。
        :type voice_id: str
        :param lang: 语言，zh_CN 或 en_US，默认中文。
        :type lang: Optional[str]
        :returns: QueryRecoResultForTextResponse 对象中的 result 表示识别结果。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryRecoResultForTextResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        请在上传语音后 10 秒内查询识别结果。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_queryrecoresultfortext.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_queryrecoresultfortext.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ai/api_queryrecoresultfortext.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ai/api_queryrecoresultfortext.md
        """
        return self._request(
            "POST",
            "/cgi-bin/media/voice/queryrecoresultfortext",
            params=parse_query(
                QueryRecoResultForTextParams, {"voice_id": voice_id, "lang": lang}
            ),
            result_processor=account_response_parser(QueryRecoResultForTextResponse),
        )

    @validate_request
    def translatecontent(
        self, lfrom: str, lto: str, content: Annotated[str, max_utf8_bytes(600)]
    ) -> AccountResponse[TranslateContentResponse]:
        """接口英文名：translateContent

        该接口用于将文本从指定源语言翻译为目标语言。

        :param lfrom: 源语言，zh_CN 或 en_US。
        :type lfrom: str
        :param lto: 目标语言，zh_CN 或 en_US。
        :type lto: str
        :param content: 源内容(utf8格式，最大600Byte)。
        :type content: Annotated[str, max_utf8_bytes(600)]
        :returns: TranslateContentResponse 对象，包含 from_content、to_content。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[TranslateContentResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        原文使用 UTF-8 编码，最多 600 字节。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_translatecontent.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_translatecontent.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ai/api_translatecontent.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ai/api_translatecontent.md
        """
        return self._request(
            "POST",
            "/cgi-bin/media/voice/translatecontent",
            params=parse_query(TranslateContentParams, {"lfrom": lfrom, "lto": lto}),
            content=content.encode("utf-8"),
            headers={"Content-Type": "text/plain; charset=utf-8"},
            result_processor=account_response_parser(TranslateContentResponse),
        )
