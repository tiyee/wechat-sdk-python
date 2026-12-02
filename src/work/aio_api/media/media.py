# Generated from src/work/api/media/media.py by tools/generate_aio_api.py.
from typing import Literal, Optional, Union, overload

from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import Upload, WorkAPI
from wechat_sdk.work.aio_api.media.get import GetAPI
from wechat_sdk.work.models.media.media import (
    GetUploadByUrlResultBody,
    GetUploadByUrlResultResponse,
    MediaDownload,
    UploadByUrlBody,
    UploadByUrlResponse,
    UploadImgResponse,
)
from wechat_sdk.work.models.multipart import MediaUploadResponse


class MediaDownloadAPI(GetAPI):
    @overload
    async def get(
        self,
        *,
        media_id: str,
        byte_range: Optional[str] = None,
        with_metadata: Literal[False] = False,
    ) -> bytes: ...

    @overload
    async def get(
        self,
        *,
        media_id: str,
        byte_range: Optional[str] = None,
        with_metadata: Literal[True],
    ) -> MediaDownload: ...

    @overload
    async def get(
        self, *, media_id: str, byte_range: Optional[str] = None, with_metadata: bool
    ) -> Union[bytes, MediaDownload]: ...

    async def get(
        self,
        *,
        media_id: str,
        byte_range: Optional[str] = None,
        with_metadata: bool = False,
    ) -> Union[bytes, MediaDownload]:
        """接口英文名：get

        该接口用于下载指定的临时素材。

        :type media_id: str
        :type byte_range: Optional[str]
        :param with_metadata: 传 True 时同时返回 HTTP 状态码与响应头，可读取 Content-Range。
        :type with_metadata: bool
        :returns: 下载文件的原始字节，或带响应信息的 MediaDownload。
        :rtype: Union[bytes, MediaDownload]

        https://developer.work.weixin.qq.com/document/path/90254
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/media/get",
            params={"media_id": media_id},
            headers={"Range": byte_range} if byte_range else {},
            allow_binary=True,
            response_decoder=self.client.response_decoder.media,
            result_processor=(
                self.client.result_processor.media_download
                if with_metadata
                else self.client.result_processor.media_content
            ),
        )

    __call__ = get


class MediaAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.get = MediaDownloadAPI(client)

    async def get_upload_by_url_result(
        self, **fields: Unpack[GetUploadByUrlResultBody]
    ) -> GetUploadByUrlResultResponse:
        """接口英文名：get_upload_by_url_result

        该接口用于查询异步任务结果。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUploadByUrlResultBody]
        :returns: GetUploadByUrlResultResponse 对象，保留微信返回的业务字段。
        :rtype: GetUploadByUrlResultResponse

        https://developer.work.weixin.qq.com/document/path/96219
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/media/get_upload_by_url_result",
            json=self._checked_body(GetUploadByUrlResultBody, fields),
            result_processor=response_parser(GetUploadByUrlResultResponse),
        )

    async def upload(self, *, type: str, media: Upload) -> MediaUploadResponse:
        """接口英文名：upload

        该接口用于上传临时素材。

        :type type: str
        :type media: Upload
        :returns: MediaUploadResponse 对象，保留微信返回的业务字段。
        :rtype: MediaUploadResponse

        https://developer.work.weixin.qq.com/document/path/90253
        """
        return await self._upload(
            "/cgi-bin/media/upload",
            params={"type": type},
            media=media,
            result_processor=response_parser(MediaUploadResponse),
        )

    async def upload_attachment(
        self, *, media_type: str, attachment_type: int, media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload_attachment

        该接口用于上传附件资源。

        :type media_type: str
        :type attachment_type: int
        :type media: Upload
        :returns: MediaUploadResponse 对象，保留微信返回的业务字段。
        :rtype: MediaUploadResponse

        https://developer.work.weixin.qq.com/document/path/95098
        """
        return await self._upload(
            "/cgi-bin/media/upload_attachment",
            params={"media_type": media_type, "attachment_type": attachment_type},
            media=media,
            result_processor=response_parser(MediaUploadResponse),
        )

    async def upload_by_url(
        self, **fields: Unpack[UploadByUrlBody]
    ) -> UploadByUrlResponse:
        """接口英文名：upload_by_url

        该接口用于生成异步上传任务。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UploadByUrlBody]
        :returns: UploadByUrlResponse 对象，保留微信返回的业务字段。
        :rtype: UploadByUrlResponse

        https://developer.work.weixin.qq.com/document/path/96219
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/media/upload_by_url",
            json=self._checked_body(UploadByUrlBody, fields),
            result_processor=response_parser(UploadByUrlResponse),
        )

    async def upload_img(self, *, media: Upload) -> UploadImgResponse:
        """接口英文名：uploadimg

        该接口用于上传图片。

        :type media: Upload
        :returns: UploadImgResponse 对象，保留微信返回的业务字段。
        :rtype: UploadImgResponse

        https://developer.work.weixin.qq.com/document/path/90256
        """
        return await self._upload(
            "/cgi-bin/media/uploadimg",
            media=media,
            result_processor=response_parser(UploadImgResponse),
        )

    uploadimg = upload_img
