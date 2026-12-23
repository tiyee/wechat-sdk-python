# Generated from src/store/api/shop/mini_and_store/basic.py by tools/generate_aio_api.py.
"""微信小店小程序与小店合作基础服务接口."""

from typing import Optional

from .....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from .....core.responses import response_parser
from ....models.shop.mini_and_store.basic import (
    GetDownloadUrlRequest,
    GetDownloadUrlResponse,
    UploadEcFileParams,
    UploadEcRequest,
    UploadEcResponse,
    UploadEcUrlParams,
)
from ..._api import StoreAPI, Upload


class BasicAPI(StoreAPI):
    """微信小店小程序与小店合作基础服务接口.

    Attributes:
        DOWNLOAD_HOST: 允许下载的主机名。
    """

    DOWNLOAD_HOST = "cos.tencent.com"

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_download_url(
        self, *, open_id: str, order_id: str
    ) -> GetDownloadUrlResponse:
        """接口英文名：getdownloadurl.

        该接口用于获取文件下载链接。

        Args:
            open_id (str): 下单用户openid。
            order_id (str): 用户下单的订单号。

        Returns:
            GetDownloadUrlResponse: 包含 expire_time、url。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/basic/api_getdownloadurl.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/open/get_download_url",
            json=GetDownloadUrlRequest(openid=open_id, order_id=order_id).to_payload(),
            result_processor=self._download_response_parser(
                GetDownloadUrlResponse, self.DOWNLOAD_HOST, "url"
            ),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def upload_ec(
        self,
        *,
        upload_type: int,
        open_id: str,
        file_url: Optional[str] = None,
        file: Optional[Upload] = None,
    ) -> UploadEcResponse:
        """接口英文名：uploadec.

        该接口用于上传资料。

        Args:
            upload_type (int): 上传方式。
            open_id (str): 上传资料的用户openid（upload_type=1时必填）。
            file_url (Optional[str]): 上传文件的url，支持图片、CAD、3dMax、压缩包、PDF,Excel、Word等。
            file (Optional[Upload]): 上传的资料文件内容，支持图片、CAD、3dMax、压缩包、PDF、Excel、Word等。

        Returns:
            UploadEcResponse: media_id 表示文件media_id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/basic/api_uploadec.md
        """
        if upload_type == 0 and file is not None and file_url is None:
            return await self._upload(
                "/channels/ec/open/upload",
                "file",
                file,
                params=parse_query(
                    UploadEcFileParams, {"upload_type": 0, "openid": open_id}
                ),
                result_processor=response_parser(UploadEcResponse),
            )
        if upload_type == 1 and file_url is not None and file is None:
            return await self._arequest(
                "POST",
                "/channels/ec/open/upload",
                params=parse_query(UploadEcUrlParams, {"upload_type": 1}),
                json=UploadEcRequest(openid=open_id, file_url=file_url).to_payload(),
                result_processor=response_parser(UploadEcResponse),
            )
        raise ValueError("Use file with upload_type=0 or file_url with upload_type=1")
