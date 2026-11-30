from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI, Upload
from wechat_sdk.store.models.shop.miniandstore.basic import (
    GetDownLoadUrlRequest,
    GetDownLoadUrlResponse,
    UploadEcFileParams,
    UploadEcRequest,
    UploadEcResponse,
    UploadEcUrlParams,
)


class BasicAPI(StoreAPI):
    DOWNLOAD_HOST = "cos.tencent.com"

    @validate_request
    def getdownloadurl(
        self, *, openid: str, order_id: str
    ) -> AccountResponse[GetDownLoadUrlResponse]:
        """接口英文名：getdownloadurl

        该接口用于获取文件下载链接。

        :param openid: 下单用户openid。
        :type openid: str
        :param order_id: 用户下单的订单号。
        :type order_id: str
        :returns: GetDownLoadUrlResponse 对象，包含 expire_time、url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetDownLoadUrlResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/basic/api_getdownloadurl.md
        """
        return self._request(
            "POST",
            "/channels/ec/open/get_download_url",
            json=GetDownLoadUrlRequest(openid=openid, order_id=order_id).to_payload(),
            result_processor=self._download_response_parser(
                GetDownLoadUrlResponse, self.DOWNLOAD_HOST, "url"
            ),
        )

    @validate_request
    def uploadec(
        self,
        *,
        upload_type: int,
        openid: str,
        file_url: Optional[str] = None,
        file: Optional[Upload] = None,
    ) -> AccountResponse[UploadEcResponse]:
        """接口英文名：uploadec

        该接口用于上传资料。

        :param upload_type: 上传方式。
        :type upload_type: int
        :param openid: 上传资料的用户openid（upload_type=1时必填）。
        :type openid: str
        :param file_url: 上传文件的url，支持图片、CAD、3dMax、压缩包、PDF,Excel、Word等。
        :type file_url: Optional[str]
        :param file: 上传的资料文件内容，支持图片、CAD、3dMax、压缩包、PDF、Excel、Word等。
        :type file: Optional[Upload]
        :returns: UploadEcResponse 对象中的 media_id 表示文件media_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UploadEcResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/basic/api_uploadec.md
        """
        if upload_type == 0 and file is not None and file_url is None:
            return self._upload(
                "/channels/ec/open/upload",
                "file",
                file,
                params=parse_query(
                    UploadEcFileParams, {"upload_type": 0, "openid": openid}
                ),
                result_processor=account_response_parser(UploadEcResponse),
            )
        if upload_type == 1 and file_url is not None and file is None:
            return self._request(
                "POST",
                "/channels/ec/open/upload",
                params=parse_query(UploadEcUrlParams, {"upload_type": 1}),
                json=UploadEcRequest(openid=openid, file_url=file_url).to_payload(),
                result_processor=account_response_parser(UploadEcResponse),
            )
        raise ValueError("Use file with upload_type=0 or file_url with upload_type=1")
