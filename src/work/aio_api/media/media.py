# Generated from src/work/api/media/media.py by tools/generate_aio_api.py.
from typing import Literal, Optional, Union, overload

from typing_extensions import Unpack

from ....core.models.account import MediaIdParams
from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.media.media import (
    GetUploadByUrlResultBody,
    GetUploadByUrlResultResponse,
    MediaDownload,
    UploadByUrlBody,
    UploadByUrlResponse,
    UploadImgResponse,
)
from ...models.multipart import MediaUploadResponse
from ...models.query import MediaTypeParams, UploadAttachmentParams
from .. import Upload, WorkAPI


class MediaAPI(WorkAPI):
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

    @validate_request
    async def get(
        self,
        *,
        media_id: str,
        byte_range: Optional[str] = None,
        with_metadata: bool = False,
    ) -> Union[bytes, MediaDownload]:
        """接口英文名：get

        该接口用于下载指定的临时素材。

        :param media_id: 微信为待下载素材分配的媒体 ID。
        :type media_id: str
        :param byte_range: 要下载的字节范围，按 HTTP Range 请求头格式填写，例如 bytes=0-1023。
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
            params=MediaIdParams(media_id=media_id).to_payload(),
            headers={"Range": byte_range} if byte_range else {},
            allow_binary=True,
            response_decoder=self.client.response_decoder.media,
            result_processor=(
                self.client.result_processor.media_download
                if with_metadata
                else self.client.result_processor.media_content
            ),
        )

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

    @renamed_keywords(type="media_type")
    @validate_request
    async def upload(self, *, media_type: str, media: Upload) -> MediaUploadResponse:
        """接口英文名：upload

        该接口用于上传临时素材。

        :param media_type: 上传素材的类型，按此接口支持的微信素材类型填写。
        :type media_type: str
        :param media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。
        :type media: Upload
        :returns: MediaUploadResponse 对象，保留微信返回的业务字段。
        :rtype: MediaUploadResponse

        https://developer.work.weixin.qq.com/document/path/90253
        """
        return await self._upload(
            "/cgi-bin/media/upload",
            params=MediaTypeParams(media_type=media_type).to_payload(),
            media=media,
            result_processor=response_parser(MediaUploadResponse),
        )

    @validate_request
    async def upload_attachment(
        self, *, media_type: str, attachment_type: int, media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload_attachment

        该接口用于上传附件资源。

        :param media_type: 上传素材的类型，按此接口支持的微信素材类型填写。
        :type media_type: str
        :param attachment_type: 附件用途，1 表示客户朋友圈，2 表示商品图册。
        :type attachment_type: int
        :param media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。
        :type media: Upload
        :returns: MediaUploadResponse 对象，保留微信返回的业务字段。
        :rtype: MediaUploadResponse

        https://developer.work.weixin.qq.com/document/path/95098
        """
        return await self._upload(
            "/cgi-bin/media/upload_attachment",
            params=UploadAttachmentParams(
                media_type=media_type, attachment_type=attachment_type
            ).to_payload(),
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

    @validate_request
    async def upload_img(self, *, media: Upload) -> UploadImgResponse:
        """接口英文名：uploadimg

        该接口用于上传图片。

        :param media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。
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
