# Generated from src/official_account/api/qr_code/shorten.py by tools/generate_aio_api.py.
"""公众号二维码短链接接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.qr_code.shorten import (
    FetchShortenRequest,
    FetchShortenResponse,
    GenShortKeyRequest,
    GenShortKeyResponse,
)
from .._base import OfficialAccountAPI


class ShortenAPI(OfficialAccountAPI):
    """公众号二维码短链接接口."""

    @validate_request
    async def fetch_shorten(self, short_key: str) -> FetchShortenResponse:
        """接口英文名：fetchShorten.

        该接口用于根据短 key 取回此前托管的原始长信息。

        Args:
            short_key (str): 短key。

        Returns:
            FetchShortenResponse: 包含 long_data、create_time、expire_seconds。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/qrcode/shorten/api_fetchshorten.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/qrcode/shorten/api_fetchshorten.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/shorten/fetch",
            json=FetchShortenRequest(short_key=short_key).to_payload(),
            result_processor=response_parser(FetchShortenResponse),
        )

    @validate_request
    async def gen_short_key(
        self, long_data: str, expire_seconds: int = 2592000
    ) -> GenShortKeyResponse:
        """接口英文名：genShortKey.

        该接口用于将长信息保存到微信并生成对应的短 key。

        Args:
            long_data (str): 需要转换的长信息，不超过4KB。
            expire_seconds (int): 过期秒数，最大值为2592000（即30天），默认为2592000。

        Returns:
            GenShortKeyResponse: short_key 表示短key，15字节，base62编码(0-9/a-z/A-Z)。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/qrcode/shorten/api_genshortkey.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/qrcode/shorten/api_genshortkey.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/shorten/gen",
            json=GenShortKeyRequest(
                long_data=long_data, expire_seconds=expire_seconds
            ).to_payload(),
            result_processor=response_parser(GenShortKeyResponse),
        )
