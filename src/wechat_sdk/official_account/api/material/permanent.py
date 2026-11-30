"""微信公众号 material/permanent 接口。"""

from typing import Optional, Union

from wechat_sdk.core.api import WECHAT_MEDIA_HOSTS
from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    media_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.material.permanent import (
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

from ....core.request import JSON, File, fields
from ...base_api import OfficialAccountAPI


class PermanentAPI(OfficialAccountAPI):
    DOWNLOAD_HOSTS = WECHAT_MEDIA_HOSTS
    DOWNLOAD_SUBDOMAINS = ("wxapp.tc.qq.com",)

    @validate_request
    def addmaterial(
        self,
        type: str,
        media: File,
        *,
        description: Optional[JSON] = None,
    ) -> AccountResponse[AddMaterialResponse]:
        """接口英文名：addMaterial

        该接口用于上传图片、语音或视频等文件，获得可重复使用的永久素材 ID。

        :param type: 媒体类型，图片（image）、语音（voice）、视频（video）和缩略图（thumb）。
        :type type: str
        :param media: 媒体文件标识。
        :type media: File
        :param description: 素材描述信息，上传视频素材时需要。

            - title（str，视频素材描述标题）
            - introduction（str，视频素材描述简介）

        :type description: Optional[JSON]
        :returns: AddMaterialResponse 对象，包含 media_id、url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddMaterialResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        视频的 description 包含 title 和 introduction，以 JSON 文本随文件提交。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_addmaterial.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_addmaterial.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_addmaterial.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_addmaterial.md
        """
        return self._upload(
            "/cgi-bin/material/add_material",
            "media",
            media,
            params=parse_query(MediaTypeParams, {"type": type}),
            data=fields(
                description=AddMaterialDescription(**description).model_dump_json()
                if description is not None
                else None
            ),
            result_processor=account_response_parser(AddMaterialResponse),
        )

    @validate_request
    def batchgetmaterial(
        self, type: str, offset: int, count: int
    ) -> AccountResponse[BatchGetMaterialResponse]:
        """接口英文名：batchGetMaterial

        该接口用于按素材类型分页查询永久素材列表。

        :param type: 素材的类型，图片（image）、视频（video）、语音 （voice）、图文（news）。
        :type type: str
        :param offset: 从全部素材的该偏移位置开始返回，0表示从第一个素材 返回。
        :type offset: int
        :param count: 返回素材的数量，取值在1到20之间。
        :type count: int
        :returns: BatchGetMaterialResponse 对象，包含 item、total_count、item_count。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BatchGetMaterialResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_batchgetmaterial.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_batchgetmaterial.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_batchgetmaterial.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_batchgetmaterial.md
        """
        return self._request(
            "POST",
            "/cgi-bin/material/batchget_material",
            json=BatchGetMaterialRequest(
                type=type, offset=offset, count=count
            ).to_payload(),
            result_processor=account_response_parser(BatchGetMaterialResponse),
        )

    @validate_request
    def delmaterial(self, media_id: str) -> StatusResponse:
        """接口英文名：delMaterial

        该接口用于根据素材 ID 删除指定的永久素材。

        :param media_id: 要删除的素材media_id。
        :type media_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_delmaterial.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_delmaterial.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_delmaterial.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_delmaterial.md
        """
        return self._request(
            "POST",
            "/cgi-bin/material/del_material",
            json=DelMaterialRequest(media_id=media_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getmaterial(
        self, media_id: str
    ) -> Union[bytes, AccountResponse[GetMaterialResponse]]:
        """接口英文名：getMaterial

        该接口用于根据素材 ID 获取永久素材的文件或详情。

        :param media_id: 要获取的素材的media_id。
        :type media_id: str
        :returns: 文件内容为原始字节。收到 JSON 时，返回 GetMaterialResponse 对象，包含 news_item、title、description、down_url。仅返回操作状态时为 StatusResponse。
        :rtype: Union[bytes, AccountResponse[GetMaterialResponse]]

        适用账号：公众号（可调用）、服务号（可调用）。
        返回文件 bytes、图文元数据模型或包含视频下载地址的模型。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterial.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterial.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_getmaterial.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_getmaterial.md
        """
        return self._request(
            "POST",
            "/cgi-bin/material/get_material",
            json=GetMaterialRequest(media_id=media_id).to_payload(),
            response_decoder=self.client.response_decoder.media,
            result_processor=self._with_download_urls(
                media_response_parser(GetMaterialResponse), "down_url"
            ),
        )

    @validate_request
    def getmaterialcount(self) -> AccountResponse[GetMaterialCountResponse]:
        """接口英文名：getMaterialCount

        该接口用于分别统计账号下各类永久素材的数量。

        :returns: GetMaterialCountResponse 对象，包含 voice_count、video_count、image_count、news_count。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetMaterialCountResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterialcount.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterialcount.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_getmaterialcount.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_getmaterialcount.md
        """
        return self._request(
            "GET",
            "/cgi-bin/material/get_materialcount",
            result_processor=account_response_parser(GetMaterialCountResponse),
        )

    @validate_request
    def uploadimage(self, media: File) -> AccountResponse[UploadImageResponse]:
        """接口英文名：uploadImage

        该接口用于上传文章或贴图中使用的图片，并返回可插入正文的图片 URL。

        :param media: 图片文件。
        :type media: File
        :returns: UploadImageResponse 对象中的 url 表示图片URL。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UploadImageResponse]

        适用账号：公众号（可调用）、服务号（可调用）。
        仅支持小于 1 MiB 的 JPEG 或 PNG。可传路径或二进制文件对象，返回含 url 的模型。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_uploadimage.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_uploadimage.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_uploadimage.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/material/permanent/api_uploadimage.md
        """
        return self._upload_article_image(
            media, result_processor=account_response_parser(UploadImageResponse)
        )
