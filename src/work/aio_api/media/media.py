# Generated from src/work/api/media/media.py by tools/generate_aio_api.py.
"""企业微信素材接口."""

from typing import Literal, Optional, Union, overload

from typing_extensions import Unpack

from ....core.models import IntOption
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
    """企业微信素材接口."""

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
        """接口英文名：get.

        该接口用于下载指定的临时素材。

        Args:
            media_id (str): 微信为待下载素材分配的媒体 ID。
            byte_range (Optional[str]): 要下载的字节范围，按 HTTP Range 请求头格式填写，例如 bytes=0-1023。
            with_metadata (bool): 传 True 时同时返回 HTTP 状态码与响应头，可读取 Content-Range。

        Returns:
            Union[bytes, MediaDownload]: 下载文件的原始字节，或带响应信息的 MediaDownload。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
        """接口英文名：get_upload_by_url_result.

        该接口用于查询异步任务结果。

        Args:
            **fields (Unpack[GetUploadByUrlResultBody]): GetUploadByUrlResultBody 定义的关键字参数。
                job_id: 必填。任务id。可通过此jobid查询结果，协议字段 jobid。

        Returns:
            GetUploadByUrlResultResponse: 包含 status、detail。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
    async def upload(
        self, *, media_type: Literal["image", "voice", "video", "file"], media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload.

        该接口用于上传临时素材。

        Args:
            media_type (Literal['image', 'voice', 'video', 'file']): 上传素材的类型，按此接口支持的微信素材类型填写。
            media (Upload): 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            MediaUploadResponse: 保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
        self,
        *,
        media_type: Literal["image", "video", "file"],
        attachment_type: IntOption[Literal[1, 2]],
        media: Upload,
    ) -> MediaUploadResponse:
        """接口英文名：upload_attachment.

        该接口用于上传附件资源。

        Args:
            media_type (Literal['image', 'video', 'file']): 上传素材的类型，按此接口支持的微信素材类型填写。
            attachment_type (IntOption[Literal[1, 2]]): 附件用途，1 表示客户朋友圈，2 表示商品图册。
            media (Upload): 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            MediaUploadResponse: 保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
        """接口英文名：upload_by_url.

        该接口用于生成异步上传任务。

        Args:
            **fields (Unpack[UploadByUrlBody]): UploadByUrlBody 定义的关键字参数。
                scene: 必填。传 1 上传客户联系入群欢迎语素材。
                type: 必填。媒体类型，video 表示视频，file 表示普通文件。
                file_name: 必填。文件名，标识文件展示的名称。比如，使用该media_id发消息时，展示的文件名由该字段控制。
                    不超过128字节，协议字段 filename。
                url: 必填。目标资源地址。
                md5: 必填。文件md5。对比从url下载下来的文件md5是否一致。不超过32字节。

        Returns:
            UploadByUrlResponse: 包含 job_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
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
        """接口英文名：uploadimg.

        该接口用于上传图片。

        Args:
            media (Upload): 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            UploadImgResponse: 包含 url。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90256
        """
        return await self._upload(
            "/cgi-bin/media/uploadimg",
            media=media,
            result_processor=response_parser(UploadImgResponse),
        )

    uploadimg = upload_img
