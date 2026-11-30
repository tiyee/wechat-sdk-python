from typing import Callable, List, Optional, Union

from wechat_sdk.core.request import (
    JSON,
    parse_query,
    validate_request,
)
from wechat_sdk.core.responses import (
    AccountResponse,
    ResultT,
    account_response_parser,
    media_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI, Upload
from wechat_sdk.store.models.shop.apimgnt.resource import (
    ImgUploadParams,
    ImgUploadResponse,
    ImgUploadV2Params,
    ImgUploadv2Response,
    MediaIdParams,
    QualificationUploadResponse,
    StatusResponse,
    UploadImageRequest,
    VideoFinishuploadRequest,
    VideoGetPlayInfoParams,
    VideoGetPlayinfoResponse,
    VideoInituploadRequest,
    VideoInituploadResponse,
    VideoUploadPartParams,
    VideoUploadPartResponse,
)


class ResourceAPI(StoreAPI):
    VIDEO_HOST = "wxapp.tc.qq.com"

    @validate_request
    def img_upload(
        self,
        *,
        upload_type: int,
        resp_type: int,
        height: Optional[int] = None,
        width: Optional[int] = None,
        img_url: Optional[str] = None,
        media: Optional[Upload] = None,
    ) -> AccountResponse[ImgUploadResponse]:
        """接口英文名：img_upload

        该接口用于上传图片。

        :param upload_type: 传类型。0:二进制流；1:图片url（不支持301/302跳转），该参数为 URL 参数。
        :type upload_type: int
        :param resp_type: 返回数据类型。
        :type resp_type: int
        :param height: upload_type=0时必填，图片的高，单位：像素，该参数为 URL 参数。
        :type height: Optional[int]
        :param width: upload_type=0时必填，图片的宽，单位：像素，该参数为 URL 参数。
        :type width: Optional[int]
        :param img_url: upload_type=1时必填，图片url，该参数为 POST包请求参数。
        :type img_url: Optional[str]
        :param media: upload_type=0时必填，图片文件buffer。
        :type media: Optional[Upload]
        :returns: ImgUploadResponse 对象中的 pic_file 表示图片信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ImgUploadResponse]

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
        return self._upload_image(
            "/shop/ec/basics/img/upload",
            params=parse_query(ImgUploadParams, params),
            upload_type=upload_type,
            media=media,
            img_url=img_url,
            result_processor=account_response_parser(ImgUploadResponse),
        )

    @validate_request
    def getdatabymediaid(self, *, media_id: str) -> Union[bytes, StatusResponse]:
        """接口英文名：getdatabymediaid

        该接口用于根据 media_id 获取素材文件内容。

        :param media_id: 售后单，纠纷单等接口返回的媒体 id。
        :type media_id: str
        :returns: 成功下载时返回文件字节。若微信返回 JSON，则返回通过错误码校验的 StatusResponse 对象。
        :rtype: Union[bytes, StatusResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_getdatabymediaid.md
        """
        return self._request(
            "GET",
            "/channels/ec/basics/media/get",
            params=parse_query(MediaIdParams, {"media_id": media_id}),
            response_decoder=self.client.response_decoder.media,
            result_processor=media_response_parser(StatusResponse),
        )

    @validate_request
    def qualificationupload(
        self, *, media: Upload
    ) -> AccountResponse[QualificationUploadResponse]:
        """接口英文名：qualificationupload

        该接口用于上传资质图片。

        :param media: 资质图片文件file。
        :type media: Upload
        :returns: QualificationUploadResponse 对象，业务结果位于 data，其中的字段有 file_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QualificationUploadResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_qualificationupload.md
        """
        return self._upload(
            "/shop/ec/basics/qualification/upload",
            "media",
            media,
            result_processor=account_response_parser(QualificationUploadResponse),
        )

    @validate_request
    def img_uploadv2(
        self,
        *,
        scene_type: int,
        upload_type: int,
        img_url: Optional[str] = None,
        media: Optional[Upload] = None,
    ) -> AccountResponse[ImgUploadv2Response]:
        """接口英文名：img_uploadv2

        该接口用于按使用场景上传小店图片。

        :param scene_type: 场景类型。
        :type scene_type: int
        :param upload_type: 上传类型。
        :type upload_type: int
        :param img_url: upload_type=1时必填，图片url。
        :type img_url: Optional[str]
        :param media: upload_type=0时必填，图片文件buffer。
        :type media: Optional[Upload]
        :returns: 包含 img_info 的 ImgUploadv2Response 对象。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ImgUploadv2Response]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_img_uploadv2.md
        """
        params = {"scene_type": scene_type, "upload_type": upload_type}
        return self._upload_image(
            "/shop/ec/basics/img/uploadv2",
            params=parse_query(ImgUploadV2Params, params),
            upload_type=upload_type,
            media=media,
            img_url=img_url,
            result_processor=account_response_parser(ImgUploadv2Response),
        )

    @validate_request
    def video_initupload(
        self, *, scene_type: int, file_type: str, file_size: int
    ) -> AccountResponse[VideoInituploadResponse]:
        """接口英文名：video_initupload

        该接口用于申请上传视频。

        :param scene_type: 上传场景类型。
        :type scene_type: int
        :param file_type: 文件类型。
        :type file_type: str
        :param file_size: 文件大小，单位：字节。
        :type file_size: int
        :returns: VideoInituploadResponse 对象，业务结果位于 data，其中的字段有 video_upload_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[VideoInituploadResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_initupload.md
        """
        return self._request(
            "POST",
            "/shop/ec/basics/video/initupload",
            json=VideoInituploadRequest(
                scene_type=scene_type, file_type=file_type, file_size=file_size
            ).to_payload(),
            result_processor=account_response_parser(VideoInituploadResponse),
        )

    @validate_request
    def video_uploadpart(
        self, *, video_upload_key: str, partnum: int, media: Upload
    ) -> AccountResponse[VideoUploadPartResponse]:
        """接口英文名：video_uploadpart

        该接口用于上传视频数据分块。

        :param video_upload_key: 通过video_initupload接口获取。
        :type video_upload_key: str
        :param partnum: 块编号最大10000，从1开始。
        :type partnum: int
        :param media: 视频文件分块buffer。
        :type media: Upload
        :returns: VideoUploadPartResponse 对象，业务结果位于 data，其中的字段有 part_sha。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[VideoUploadPartResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_uploadpart.md
        """
        return self._upload(
            "/shop/ec/basics/video/uploadpart",
            "media",
            media,
            params=parse_query(
                VideoUploadPartParams,
                {"video_upload_key": video_upload_key, "partnum": partnum},
            ),
            result_processor=account_response_parser(VideoUploadPartResponse),
        )

    @validate_request
    def video_finishupload(
        self, *, video_upload_key: str, finish_parts: List[JSON]
    ) -> StatusResponse:
        """接口英文名：video_finishupload

        该接口用于完成视频上传。

        :param video_upload_key: 通过video_initupload接口获取。
        :type video_upload_key: str
        :param finish_parts: 文件分片列表，按分块偏移从小到大排列，并且上传块编号连续。
            每个元素使用以下字段。

            - partnum（数值，分块编号，从1开始）
            - part_sha（str）

        :type finish_parts: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_finishupload.md
        """
        return self._request(
            "POST",
            "/shop/ec/basics/video/finishupload",
            json=VideoFinishuploadRequest(
                video_upload_key=video_upload_key, finish_parts=finish_parts
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def video_getplayinfo(
        self, *, video_upload_key: str
    ) -> AccountResponse[VideoGetPlayinfoResponse]:
        """接口英文名：video_getplayinfo

        该接口用于获取上传后的视频临时URL。

        :param video_upload_key: 通过video_initupload接口获取。
        :type video_upload_key: str
        :returns: VideoGetPlayinfoResponse 对象，业务结果位于 data，其中的字段有 url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[VideoGetPlayinfoResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_getplayinfo.md
        """
        return self._request(
            "GET",
            "/shop/ec/basics/video/getplayinfo",
            params=parse_query(
                VideoGetPlayInfoParams, {"video_upload_key": video_upload_key}
            ),
            result_processor=self._download_response_parser(
                VideoGetPlayinfoResponse,
                self.VIDEO_HOST,
                "data",
                "url",
                subdomains=True,
            ),
        )

    def _upload_image(
        self,
        path: str,
        *,
        params: JSON,
        upload_type: int,
        media: Optional[Upload],
        img_url: Optional[str],
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        if upload_type == 0 and media is not None and img_url is None:
            return self._upload(
                path,
                "media",
                media,
                params=params,
                result_processor=result_processor,
            )
        if upload_type == 1 and img_url is not None and media is None:
            return self._request(
                "POST",
                path,
                params=params,
                json=UploadImageRequest(img_url=img_url).to_payload(),
                result_processor=result_processor,
            )
        raise ValueError("Use media with upload_type=0 or img_url with upload_type=1")
