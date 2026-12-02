# Generated from src/store/api/shop/mini_and_store/basic.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI, Upload
from wechat_sdk.store.models.shop.mini_and_store.basic import (
    GetDownloadUrlRequest,
    GetDownloadUrlResponse,
    UploadEcFileParams,
    UploadEcRequest,
    UploadEcResponse,
    UploadEcUrlParams,
)


class BasicAPI(StoreAPI):
    DOWNLOAD_HOST = "cos.tencent.com"

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_download_url(
        self, *, open_id: str, order_id: str
    ) -> GetDownloadUrlResponse:
        """接口英文名：getdownloadurl

        该接口用于获取文件下载链接。

        :param open_id: 下单用户openid。
        :type open_id: str
        :param order_id: 用户下单的订单号。
        :type order_id: str
        :returns: GetDownloadUrlResponse 对象，包含 expire_time、url。
        :rtype: GetDownloadUrlResponse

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
        """接口英文名：uploadec

        该接口用于上传资料。

        :param upload_type: 上传方式。
        :type upload_type: int
        :param open_id: 上传资料的用户openid（upload_type=1时必填）。
        :type open_id: str
        :param file_url: 上传文件的url，支持图片、CAD、3dMax、压缩包、PDF,Excel、Word等。
        :type file_url: Optional[str]
        :param file: 上传的资料文件内容，支持图片、CAD、3dMax、压缩包、PDF、Excel、Word等。
        :type file: Optional[Upload]
        :returns: UploadEcResponse 对象中的 media_id 表示文件media_id。
        :rtype: UploadEcResponse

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
