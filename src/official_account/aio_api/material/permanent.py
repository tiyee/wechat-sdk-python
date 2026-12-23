# Generated from src/official_account/api/material/permanent.py by tools/generate_aio_api.py.
"""公众号永久素材接口."""

from typing import Optional, Union

from ....core.api import WECHAT_MEDIA_HOSTS
from ....core.request import (
    JSON,
    File,
    fields,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import (
    media_response_parser,
    response_parser,
)
from ...models.material.permanent import (
    AddMaterialDescription,
    AddMaterialResponse,
    BatchGetMaterialRequest,
    BatchGetMaterialResponse,
    DelMaterialRequest,
    GetMaterialCountResponse,
    GetMaterialRequest,
    GetMaterialResponse,
    MediaTypeParams,
    StatusResponse,
    UploadImageResponse,
)
from .._base import OfficialAccountAPI


class PermanentAPI(OfficialAccountAPI):
    """公众号永久素材接口.

    Attributes:
        DOWNLOAD_HOSTS: 允许下载的主机名。
        DOWNLOAD_SUBDOMAINS: 允许下载的子域后缀。
    """

    DOWNLOAD_HOSTS = WECHAT_MEDIA_HOSTS
    DOWNLOAD_SUBDOMAINS = ("wxapp.tc.qq.com",)

    @renamed_keywords(type="media_type")
    @validate_request
    async def add_material(
        self,
        media_type: str,
        media: File,
        *,
        description: Optional[JSON] = None,
    ) -> AddMaterialResponse:
        """接口英文名：addMaterial.

        该接口用于上传图片、语音或视频等文件，获得可重复使用的永久素材 ID。

        Args:
            media_type (str): 媒体类型，图片（image）、语音（voice）、视频（video）和缩略图（thumb）。
            media (File): 媒体文件标识。
            description (Optional[JSON]): 素材描述信息，上传视频素材时需要。

                - title（str，视频素材描述标题）
                - introduction（str，视频素材描述简介）

        Returns:
            AddMaterialResponse: 包含 media_id、url。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            视频的 description 包含 title 和 introduction，以 JSON 文本随文件提交。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_addmaterial.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_addmaterial.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_addmaterial.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_addmaterial.md
        """
        return await self._upload(
            "/cgi-bin/material/add_material",
            "media",
            media,
            params=parse_query(MediaTypeParams, {"type": media_type}),
            data=fields(
                description=AddMaterialDescription(**description).model_dump_json()
                if description is not None
                else None
            ),
            result_processor=response_parser(AddMaterialResponse),
        )

    @renamed_keywords(type="media_type")
    @validate_request
    async def batch_get_material(
        self, media_type: str, offset: int, count: int
    ) -> BatchGetMaterialResponse:
        """接口英文名：batchGetMaterial.

        该接口用于按素材类型分页查询永久素材列表。

        Args:
            media_type (str): 素材的类型，图片（image）、视频（video）、语音 （voice）、图文（news）。
            offset (int): 从全部素材的该偏移位置开始返回，0表示从第一个素材 返回。
            count (int): 返回素材的数量，取值在1到20之间。

        Returns:
            BatchGetMaterialResponse: 包含 item、total_count、item_count。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_batchgetmaterial.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_batchgetmaterial.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_batchgetmaterial.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_batchgetmaterial.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/material/batchget_material",
            json=BatchGetMaterialRequest(
                type=media_type, offset=offset, count=count
            ).to_payload(),
            result_processor=response_parser(BatchGetMaterialResponse),
        )

    @validate_request
    async def del_material(self, media_id: str) -> StatusResponse:
        """接口英文名：delMaterial.

        该接口用于根据素材 ID 删除指定的永久素材。

        Args:
            media_id (str): 要删除的素材media_id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_delmaterial.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_delmaterial.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_delmaterial.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_delmaterial.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/material/del_material",
            json=DelMaterialRequest(media_id=media_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_material(self, media_id: str) -> Union[bytes, GetMaterialResponse]:
        """接口英文名：getMaterial.

        该接口用于根据素材 ID 获取永久素材的文件或详情。

        Args:
            media_id (str): 要获取的素材的media_id。

        Returns:
            Union[bytes, GetMaterialResponse]: 文件内容为原始字节。收到 JSON 时，返回 GetMaterialResponse 对象，包含 news_item、title、description、down_url。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            返回文件 bytes、图文元数据模型或包含视频下载地址的模型。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterial.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterial.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_getmaterial.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_getmaterial.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/material/get_material",
            json=GetMaterialRequest(media_id=media_id).to_payload(),
            response_decoder=self.client.response_decoder.media,
            result_processor=self._with_download_urls(
                media_response_parser(GetMaterialResponse), "down_url"
            ),
        )

    @validate_request
    async def get_material_count(self) -> GetMaterialCountResponse:
        """接口英文名：getMaterialCount.

        该接口用于分别统计账号下各类永久素材的数量。

        Returns:
            GetMaterialCountResponse: 包含 voice_count、video_count、image_count、news_count。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterialcount.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterialcount.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_getmaterialcount.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_getmaterialcount.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/material/get_materialcount",
            result_processor=response_parser(GetMaterialCountResponse),
        )

    @validate_request
    async def upload_image(self, media: File) -> UploadImageResponse:
        """接口英文名：uploadImage.

        该接口用于上传文章或贴图中使用的图片，并返回可插入正文的图片 URL。

        Args:
            media (File): 图片文件。

        Returns:
            UploadImageResponse: url 表示图片URL。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            仅支持小于 1 MiB 的 JPEG 或 PNG。可传路径或二进制文件对象，返回含 url 的模型。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_uploadimage.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_uploadimage.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_uploadimage.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_uploadimage.md
        """
        return await self._upload_article_image(
            media, result_processor=response_parser(UploadImageResponse)
        )
