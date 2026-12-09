# Generated from src/work/api/media/get.py by tools/generate_aio_api.py.
from ....core.models.account import MediaIdParams
from .. import WorkAPI


class GetAPI(WorkAPI):
    async def js_sdk(self, *, media_id: str) -> bytes:
        """接口英文名：jssdk

        该接口用于获取高清语音素材。

        :param media_id: 微信为待下载素材分配的媒体 ID。
        :type media_id: str
        :returns: 下载文件的原始字节。
        :rtype: bytes

        https://developer.work.weixin.qq.com/document/path/90255
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/media/get/jssdk",
            params=MediaIdParams(media_id=media_id).to_payload(),
            allow_binary=True,
            response_decoder=self.client.response_decoder.media,
            result_processor=self.client.result_processor.media_content,
        )

    jssdk = js_sdk
