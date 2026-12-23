# Generated from src/store/api/shop/api_mgnt/resource.py by tools/generate_aio_api.py.
"""微信小店接口管理资源管理接口."""

from typing import Callable, List, Optional

from .....core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from .....core.responses import (
    ResultT,
    response_parser,
)
from ....models.shop.api_mgnt.resource import (
    ImgUploadParams,
    ImgUploadResponse,
    ImgUploadV2Params,
    ImgUploadV2Response,
    MediaIdParams,
    QualificationUploadResponse,
    StatusResponse,
    UploadImageRequest,
    VideoFinishUploadRequest,
    VideoGetPlayInfoParams,
    VideoGetPlayInfoResponse,
    VideoInitUploadRequest,
    VideoInitUploadResponse,
    VideoUploadPartParams,
    VideoUploadPartResponse,
)
from ..._api import StoreAPI, Upload


class ResourceAPI(StoreAPI):
    """微信小店接口管理资源管理接口.

    Attributes:
        VIDEO_HOST: 视频上传域名。
    """

    VIDEO_HOST = "wxapp.tc.qq.com"

    @validate_request
    async def img_upload(
        self,
        *,
        upload_type: int,
        resp_type: int,
        height: Optional[int] = None,
        width: Optional[int] = None,
        img_url: Optional[str] = None,
        media: Optional[Upload] = None,
    ) -> ImgUploadResponse:
        """接口英文名：img_upload.

        该接口用于上传图片。

        Args:
            upload_type (int): 传类型。0:二进制流；1:图片url（不支持301/302跳转），该参数为 URL 参数。
            resp_type (int): 返回数据类型。
            height (Optional[int]): upload_type=0时必填，图片的高，单位：像素，该参数为 URL 参数。
            width (Optional[int]): upload_type=0时必填，图片的宽，单位：像素，该参数为 URL 参数。
            img_url (Optional[str]): upload_type=1时必填，图片url，该参数为 POST包请求参数。
            media (Optional[Upload]): upload_type=0时必填，图片文件buffer。

        Returns:
            ImgUploadResponse: pic_file 表示图片信息。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_img_upload.md
        """
        params = {
            "upload_type": upload_type,
            "resp_type": resp_type,
            "height": height,
            "width": width,
        }
        if upload_type == 0 and (height is None or width is None):
            raise ValueError("Binary image uploads require height and width")
        return await self._upload_image(
            "/shop/ec/basics/img/upload",
            params=parse_query(ImgUploadParams, params),
            upload_type=upload_type,
            media=media,
            img_url=img_url,
            result_processor=response_parser(ImgUploadResponse),
        )

    @validate_request
    async def get_data_by_media_id(self, *, media_id: str) -> bytes:
        """接口英文名：getdatabymediaid.

        该接口用于根据 media_id 获取素材文件内容。

        Args:
            media_id (str): 售后单，纠纷单等接口返回的媒体 id。

        Returns:
            bytes: 返回下载文件的原始字节。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_getdatabymediaid.md
        """
        return await self._arequest(
            "GET",
            "/channels/ec/basics/media/get",
            params=parse_query(MediaIdParams, {"media_id": media_id}),
            response_decoder=self.client.response_decoder.media,
            result_processor=self.client.result_processor.binary,
        )

    @validate_request
    async def qualification_upload(
        self, *, media: Upload
    ) -> QualificationUploadResponse:
        """接口英文名：qualificationupload.

        该接口用于上传资质图片。

        Args:
            media (Upload): 资质图片文件file。

        Returns:
            QualificationUploadResponse: 业务结果位于 data，其中的字段有 file_id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_qualificationupload.md
        """
        return await self._upload(
            "/shop/ec/basics/qualification/upload",
            "media",
            media,
            result_processor=response_parser(QualificationUploadResponse),
        )

    @validate_request
    async def img_upload_v2(
        self,
        *,
        scene_type: int,
        upload_type: int,
        img_url: Optional[str] = None,
        media: Optional[Upload] = None,
    ) -> ImgUploadV2Response:
        """接口英文名：img_uploadv2.

        该接口用于按使用场景上传小店图片。

        Args:
            scene_type (int): 场景类型。
            upload_type (int): 上传类型。
            img_url (Optional[str]): upload_type=1时必填，图片url。
            media (Optional[Upload]): upload_type=0时必填，图片文件buffer。

        Returns:
            ImgUploadV2Response: 包含 img_info 的 ImgUploadV2Response 对象。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_img_uploadv2.md
        """
        params = {"scene_type": scene_type, "upload_type": upload_type}
        return await self._upload_image(
            "/shop/ec/basics/img/uploadv2",
            params=parse_query(ImgUploadV2Params, params),
            upload_type=upload_type,
            media=media,
            img_url=img_url,
            result_processor=response_parser(ImgUploadV2Response),
        )

    @validate_request
    async def video_init_upload(
        self, *, scene_type: int, file_type: str, file_size: int
    ) -> VideoInitUploadResponse:
        """接口英文名：video_initupload.

        该接口用于申请上传视频。

        Args:
            scene_type (int): 上传场景类型。
            file_type (str): 文件类型。
            file_size (int): 文件大小，单位：字节。

        Returns:
            VideoInitUploadResponse: 业务结果位于 data，其中的字段有 video_upload_key。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_initupload.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/basics/video/initupload",
            json=VideoInitUploadRequest(
                scene_type=scene_type, file_type=file_type, file_size=file_size
            ).to_payload(),
            result_processor=response_parser(VideoInitUploadResponse),
        )

    @renamed_keywords(partnum="part_num")
    @validate_request
    async def video_upload_part(
        self, *, video_upload_key: str, part_num: int, media: Upload
    ) -> VideoUploadPartResponse:
        """接口英文名：video_uploadpart.

        该接口用于上传视频数据分块。

        Args:
            video_upload_key (str): 通过video_initupload接口获取。
            part_num (int): 块编号最大10000，从1开始。
            media (Upload): 视频文件分块buffer。

        Returns:
            VideoUploadPartResponse: 业务结果位于 data，其中的字段有 part_sha。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_uploadpart.md
        """
        return await self._upload(
            "/shop/ec/basics/video/uploadpart",
            "media",
            media,
            params=parse_query(
                VideoUploadPartParams,
                {"video_upload_key": video_upload_key, "partnum": part_num},
            ),
            result_processor=response_parser(VideoUploadPartResponse),
        )

    @validate_request
    async def video_finish_upload(
        self, *, video_upload_key: str, finish_parts: List[JSON]
    ) -> StatusResponse:
        """接口英文名：video_finishupload.

        该接口用于完成视频上传。

        Args:
            video_upload_key (str): 通过video_initupload接口获取。
            finish_parts (List[JSON]): 文件分片列表，按分块偏移从小到大排列，并且上传块编号连续。
                每个元素使用以下字段。

                - partnum（数值，分块编号，从1开始）
                - part_sha（str）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_finishupload.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/basics/video/finishupload",
            json=VideoFinishUploadRequest(
                video_upload_key=video_upload_key, finish_parts=finish_parts
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def video_get_play_info(
        self, *, video_upload_key: str
    ) -> VideoGetPlayInfoResponse:
        """接口英文名：video_getplayinfo.

        该接口用于获取上传后的视频临时URL。

        Args:
            video_upload_key (str): 通过video_initupload接口获取。

        Returns:
            VideoGetPlayInfoResponse: 业务结果位于 data，其中的字段有 url。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_getplayinfo.md
        """
        return await self._arequest(
            "GET",
            "/shop/ec/basics/video/getplayinfo",
            params=parse_query(
                VideoGetPlayInfoParams, {"video_upload_key": video_upload_key}
            ),
            result_processor=self._download_response_parser(
                VideoGetPlayInfoResponse,
                self.VIDEO_HOST,
                "data",
                "url",
                subdomains=True,
            ),
        )

    async def _upload_image(
        self,
        path: str,
        *,
        params: JSON,
        upload_type: int,
        media: Optional[Upload],
        img_url: Optional[str],
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        """上传微信支付所需图片.

        Args:
            path (str): 接口相对路径。
            params (JSON): URL 查询参数。
            upload_type (int): 上传文件类型。
            media (Optional[Upload]): 素材文件或可读数据流。
            img_url (Optional[str]): 图片地址。
            result_processor (Callable[[JSON], ResultT]): 协议校验成功后调用的结果处理器。

        Returns:
            ResultT: 处理器转换后的业务结果。
        """
        if upload_type == 0 and media is not None and img_url is None:
            return await self._upload(
                path,
                "media",
                media,
                params=params,
                result_processor=result_processor,
            )
        if upload_type == 1 and img_url is not None and media is None:
            return await self._arequest(
                "POST",
                path,
                params=params,
                json=UploadImageRequest(img_url=img_url).to_payload(),
                result_processor=result_processor,
            )
        raise ValueError("Use media with upload_type=0 or img_url with upload_type=1")
