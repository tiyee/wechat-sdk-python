"""微信公众号 qrcode/shorten 接口。"""

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.qrcode.shorten import (
    FetchShortenRequest,
    FetchShortenResponse,
    GenShortKeyRequest,
    GenShortKeyResponse,
)

from ...base_api import OfficialAccountAPI


class ShortenAPI(OfficialAccountAPI):
    @validate_request
    def fetchshorten(self, short_key: str) -> AccountResponse[FetchShortenResponse]:
        """接口英文名：fetchShorten

        该接口用于根据短 key 取回此前托管的原始长信息。

        :param short_key: 短key。
        :type short_key: str
        :returns: FetchShortenResponse 对象，包含 long_data、create_time、expire_seconds。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[FetchShortenResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/qrcode/shorten/api_fetchshorten.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/qrcode/shorten/api_fetchshorten.md
        """
        return self._request(
            "POST",
            "/cgi-bin/shorten/fetch",
            json=FetchShortenRequest(short_key=short_key).to_payload(),
            result_processor=account_response_parser(FetchShortenResponse),
        )

    @validate_request
    def genshortkey(
        self, long_data: str, expire_seconds: int = 2592000
    ) -> AccountResponse[GenShortKeyResponse]:
        """接口英文名：genShortKey

        该接口用于将长信息保存到微信并生成对应的短 key。

        :param long_data: 需要转换的长信息，不超过4KB。
        :type long_data: str
        :param expire_seconds: 过期秒数，最大值为2592000（即30天），默认为2592000。
        :type expire_seconds: int
        :returns: GenShortKeyResponse 对象中的 short_key 表示短key，15字节，base62编码(0-9/a-z/A-Z)。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GenShortKeyResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/qrcode/shorten/api_genshortkey.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/qrcode/shorten/api_genshortkey.md
        """
        return self._request(
            "POST",
            "/cgi-bin/shorten/gen",
            json=GenShortKeyRequest(
                long_data=long_data, expire_seconds=expire_seconds
            ).to_payload(),
            result_processor=account_response_parser(GenShortKeyResponse),
        )
