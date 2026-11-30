from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.storemanage import (
    GetShoph5UrlRequest,
    GetShoph5UrlResponse,
    GetShopQrCodeRequest,
    GetShopQrCodeResponse,
    GetShopTagLinkRequest,
    GetShopTagLinkResponse,
    MmecapiBasicInfoResponse,
)


class StoremanageAPI(StoreAPI):
    @validate_request
    def mmecapi_basicinfo(self) -> AccountResponse[MmecapiBasicInfoResponse]:
        """接口英文名：mmecapi_basicinfo

        该接口用于获取店铺基本信息。

        :returns: MmecapiBasicInfoResponse 对象中的 info 表示店铺信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[MmecapiBasicInfoResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_mmecapi_basicinfo.md
        """
        return self._request(
            "GET",
            "/channels/ec/basics/info/get",
            result_processor=account_response_parser(MmecapiBasicInfoResponse),
        )

    @validate_request
    def getshoph5url(
        self,
        *,
        wecom_corp_id: Optional[str] = None,
        wecom_user_id: Optional[str] = None,
    ) -> AccountResponse[GetShoph5UrlResponse]:
        """接口英文名：getshoph5url

        该接口用于获取店铺H5链接。

        :param wecom_corp_id: 小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。
        :type wecom_corp_id: Optional[str]
        :param wecom_user_id: 小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。
        :type wecom_user_id: Optional[str]
        :returns: GetShoph5UrlResponse 对象中的 shop_h5url 表示店铺h5链接。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShoph5UrlResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshoph5url.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/shop/h5url/get",
            json=GetShoph5UrlRequest(
                wecom_corp_id=wecom_corp_id, wecom_user_id=wecom_user_id
            ).to_payload(),
            result_processor=account_response_parser(GetShoph5UrlResponse),
        )

    @validate_request
    def getshopqrcode(
        self,
        *,
        qrcode_type: int,
        wecom_corp_id: Optional[str] = None,
        wecom_user_id: Optional[str] = None,
    ) -> AccountResponse[GetShopQrCodeResponse]:
        """接口英文名：getshopqrcode

        该接口用于获取店铺二维码。

        :param qrcode_type: 二维码类型。
        :type qrcode_type: int
        :param wecom_corp_id: 小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。
        :type wecom_corp_id: Optional[str]
        :param wecom_user_id: 小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。
        :type wecom_user_id: Optional[str]
        :returns: GetShopQrCodeResponse 对象中的 shop_qrcode 表示店铺二维码链接。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopQrCodeResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshopqrcode.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/shop/qrcode/get",
            json=GetShopQrCodeRequest(
                wecom_corp_id=wecom_corp_id,
                wecom_user_id=wecom_user_id,
                qrcode_type=qrcode_type,
            ).to_payload(),
            result_processor=account_response_parser(GetShopQrCodeResponse),
        )

    @validate_request
    def getshoptaglink(
        self,
        *,
        wecom_corp_id: Optional[str] = None,
        wecom_user_id: Optional[str] = None,
    ) -> AccountResponse[GetShopTagLinkResponse]:
        """接口英文名：getshoptaglink

        该接口用于获取店铺口令。

        :param wecom_corp_id: 小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。
        :type wecom_corp_id: Optional[str]
        :param wecom_user_id: 小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。
        :type wecom_user_id: Optional[str]
        :returns: GetShopTagLinkResponse 对象中的 shop_taglink 表示店铺微信口令。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopTagLinkResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshoptaglink.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/shop/taglink/get",
            json=GetShopTagLinkRequest(
                wecom_corp_id=wecom_corp_id, wecom_user_id=wecom_user_id
            ).to_payload(),
            result_processor=account_response_parser(GetShopTagLinkResponse),
        )
