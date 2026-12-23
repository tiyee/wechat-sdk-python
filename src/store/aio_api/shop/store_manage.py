# Generated from src/store/api/shop/store_manage.py by tools/generate_aio_api.py.
"""微信小店店铺管理接口."""

from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.shop.store_manage import (
    GetShopH5UrlRequest,
    GetShopH5UrlResponse,
    GetShopQrCodeRequest,
    GetShopQrCodeResponse,
    GetShopTagLinkRequest,
    GetShopTagLinkResponse,
    MmecApiBasicInfoResponse,
)
from .._api import StoreAPI


class StoreManageAPI(StoreAPI):
    """微信小店店铺管理接口."""

    @validate_request
    async def mmec_api_basic_info(self) -> MmecApiBasicInfoResponse:
        """接口英文名：mmecapi_basicinfo.

        该接口用于获取店铺基本信息。

        Returns:
            MmecApiBasicInfoResponse: info 表示店铺信息。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_mmecapi_basicinfo.md
        """
        return await self._arequest(
            "GET",
            "/channels/ec/basics/info/get",
            result_processor=response_parser(MmecApiBasicInfoResponse),
        )

    @validate_request
    async def get_shop_h5_url(
        self,
        *,
        wecom_corp_id: Optional[str] = None,
        wecom_user_id: Optional[str] = None,
    ) -> GetShopH5UrlResponse:
        """接口英文名：getshoph5url.

        该接口用于获取店铺H5链接。

        Args:
            wecom_corp_id (Optional[str]): 小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。
            wecom_user_id (Optional[str]): 小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。

        Returns:
            GetShopH5UrlResponse: shop_h5_url 表示店铺h5链接。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshoph5url.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/basics/shop/h5url/get",
            json=GetShopH5UrlRequest(
                wecom_corp_id=wecom_corp_id, wecom_user_id=wecom_user_id
            ).to_payload(),
            result_processor=response_parser(GetShopH5UrlResponse),
        )

    @renamed_keywords(qrcode_type="qr_code_type")
    @validate_request
    async def get_shop_qr_code(
        self,
        *,
        qr_code_type: int,
        wecom_corp_id: Optional[str] = None,
        wecom_user_id: Optional[str] = None,
    ) -> GetShopQrCodeResponse:
        """接口英文名：getshopqrcode.

        该接口用于获取店铺二维码。

        Args:
            qr_code_type (int): 二维码类型。
            wecom_corp_id (Optional[str]): 小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。
            wecom_user_id (Optional[str]): 小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。

        Returns:
            GetShopQrCodeResponse: shop_qr_code 表示店铺二维码链接。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshopqrcode.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/basics/shop/qrcode/get",
            json=GetShopQrCodeRequest(
                wecom_corp_id=wecom_corp_id,
                wecom_user_id=wecom_user_id,
                qrcode_type=qr_code_type,
            ).to_payload(),
            result_processor=response_parser(GetShopQrCodeResponse),
        )

    @validate_request
    async def get_shop_tag_link(
        self,
        *,
        wecom_corp_id: Optional[str] = None,
        wecom_user_id: Optional[str] = None,
    ) -> GetShopTagLinkResponse:
        """接口英文名：getshoptaglink.

        该接口用于获取店铺口令。

        Args:
            wecom_corp_id (Optional[str]): 小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。
            wecom_user_id (Optional[str]): 小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。

        Returns:
            GetShopTagLinkResponse: shop_tag_link 表示店铺微信口令。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshoptaglink.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/basics/shop/taglink/get",
            json=GetShopTagLinkRequest(
                wecom_corp_id=wecom_corp_id, wecom_user_id=wecom_user_id
            ).to_payload(),
            result_processor=response_parser(GetShopTagLinkResponse),
        )
