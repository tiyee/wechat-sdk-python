# Generated from src/official_account/api/material/temporary.py by tools/generate_aio_api.py.
"""微信公众号 material/temporary 接口。"""

from typing import Union

from wechat_sdk.core.api import WECHAT_MEDIA_HOSTS
from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    media_response_parser,
    response_parser,
)
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.material.temporary import (
    GetMediaResponse,
    MediaIdParams,
    MediaTypeParams,
    UploadTempMediaResponse,
)

from ....core.request import File


class TemporaryAPI(OfficialAccountAPI):
    DOWNLOAD_HOSTS = WECHAT_MEDIA_HOSTS
    DOWNLOAD_SUBDOMAINS = ("wxapp.tc.qq.com",)

    @validate_request
    async def get_hd_voice(self, media_id: str) -> Union[bytes, GetMediaResponse]:
        """接口英文名：getHDVoice

        该接口用于下载通过微信 JS-SDK 上传的高清语音素材。

        :param media_id: uploadVoice接口返回的serverID。
        :type media_id: str
        :returns: 返回文件字节或包含素材下载地址的 GetMediaResponse 对象。
        :rtype: Union[bytes, GetMediaResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        返回 Speex 音频 bytes。JSON 响应沿用统一的响应模型与错误码处理。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_gethdvoice.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_gethdvoice.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/material/temporary/api_gethdvoice.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/temporary/api_gethdvoice.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/media/get/jssdk",
            params=parse_query(MediaIdParams, {"media_id": media_id}),
            response_decoder=self.client.response_decoder.media,
            result_processor=self._with_download_urls(
                media_response_parser(GetMediaResponse), "video_url"
            ),
        )

    @validate_request
    async def get_media(self, media_id: str) -> Union[bytes, GetMediaResponse]:
        """接口英文名：getMedia

        该接口用于根据素材 ID 下载临时多媒体素材或获取其下载地址。

        :param media_id: 媒体文件ID。
        :type media_id: str
        :returns: 文件内容为原始字节。收到 JSON 时，GetMediaResponse 对象中的 video_url 表示视频消息素材下载地址。
        :rtype: Union[bytes, GetMediaResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        返回文件 bytes 或包含视频下载地址的模型。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_getmedia.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_getmedia.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/material/temporary/api_getmedia.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/temporary/api_getmedia.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/media/get",
            params=parse_query(MediaIdParams, {"media_id": media_id}),
            response_decoder=self.client.response_decoder.media,
            result_processor=self._with_download_urls(
                media_response_parser(GetMediaResponse), "video_url"
            ),
        )

    @validate_request
    async def upload_temp_media(
        self, type: str, media: File
    ) -> UploadTempMediaResponse:
        """接口英文名：uploadTempMedia

        该接口用于上传临时多媒体素材并获取素材 ID。

        :param type: 媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb）。
        :type type: str
        :param media: form-data 中媒体文件标识，有filename、filelength、content-type等信息。
        :type media: File
        :returns: UploadTempMediaResponse 对象，包含 type、media_id、created_at。
        :rtype: UploadTempMediaResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_uploadtempmedia.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_uploadtempmedia.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/material/temporary/api_uploadtempmedia.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/temporary/api_uploadtempmedia.md
        """
        return await self._upload(
            "/cgi-bin/media/upload",
            "media",
            media,
            params=parse_query(MediaTypeParams, {"type": type}),
            result_processor=response_parser(UploadTempMediaResponse),
        )
