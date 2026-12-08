# Generated from src/store/api/shop/compass.py by tools/generate_aio_api.py.
from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.shop.compass import (
    GetShopFinderAuthorizationListResponse,
    GetShopFinderListRequest,
    GetShopFinderListResponse,
    GetShopFinderOverallRequest,
    GetShopFinderOverallResponse,
    GetShopFinderProductListRequest,
    GetShopFinderProductListResponse,
    GetShopFinderProductOverallRequest,
    GetShopFinderProductOverallResponse,
    GetShopLiveListRequest,
    GetShopLiveListResponse,
    GetShopOverallRequest,
    GetShopOverallResponse,
    GetShopProductDataRequest,
    GetShopProductDataResponse,
    GetShopProductListRequest,
    GetShopProductListResponse,
    GetShopSaleProfileDataRequest,
    GetShopSaleProfileDataResponse,
)
from .._api import StoreAPI


class CompassAPI(StoreAPI):
    @validate_request
    async def get_shop_finder_authorization_list(
        self,
    ) -> GetShopFinderAuthorizationListResponse:
        """接口英文名：getshopfinderauthorizationlist

        该接口用于获取授权视频号列表。

        :returns: GetShopFinderAuthorizationListResponse 对象中的 authorized_finder_id_list 表示授权视频号id列表。
        :rtype: GetShopFinderAuthorizationListResponse

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderauthorizationlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/shop/finder/authorization/list/get",
            result_processor=response_parser(GetShopFinderAuthorizationListResponse),
        )

    @validate_request
    async def get_shop_finder_list(
        self, *, ds: str, version: Optional[str] = None
    ) -> GetShopFinderListResponse:
        """接口英文名：getshopfinderlist

        该接口用于获取带货达人列表。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param version: 填'v2'会返回带货者身份的id。
        :type version: Optional[str]
        :returns: GetShopFinderListResponse 对象中的 finder_list 表示视频号列表。
        :rtype: GetShopFinderListResponse

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/shop/finder/list/get",
            json=GetShopFinderListRequest(ds=ds, version=version).to_payload(),
            result_processor=response_parser(GetShopFinderListResponse),
        )

    @validate_request
    async def get_shop_finder_overall(self, *, ds: str) -> GetShopFinderOverallResponse:
        """接口英文名：getshopfinderoverall

        该接口用于获取带货数据概览。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :returns: GetShopFinderOverallResponse 对象，业务结果位于 data，其中的字段有 pay_gmv、pay_sales_finder_cnt、pay_product_id_cnt。
        :rtype: GetShopFinderOverallResponse

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderoverall.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/shop/finder/overall/get",
            json=GetShopFinderOverallRequest(ds=ds).to_payload(),
            result_processor=response_parser(GetShopFinderOverallResponse),
        )

    @validate_request
    async def get_shop_finder_product_list(
        self,
        *,
        ds: str,
        finder_id: Optional[str] = None,
        talent_id: Optional[str] = None,
        mp_id: Optional[str] = None,
    ) -> GetShopFinderProductListResponse:
        """接口英文名：getshopfinderproductlist

        该接口用于获取带货达人商品列表。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param finder_id: 视频号ID（finder_id、talent_id、mp_id三者必填其一）。
        :type finder_id: Optional[str]
        :param talent_id: 达人号ID（finder_id、talent_id、mp_id三者必填其一）。
        :type talent_id: Optional[str]
        :param mp_id: 公众号ID（finder_id、talent_id、mp_id三者必填其一）。
        :type mp_id: Optional[str]
        :returns: GetShopFinderProductListResponse 对象中的 product_list 表示商品信息。
        :rtype: GetShopFinderProductListResponse

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/shop/finder/product/list/get",
            json=GetShopFinderProductListRequest(
                ds=ds, finder_id=finder_id, talent_id=talent_id, mp_id=mp_id
            ).to_payload(),
            result_processor=response_parser(GetShopFinderProductListResponse),
        )

    @validate_request
    async def get_shop_finder_product_overall(
        self,
        *,
        ds: str,
        finder_id: Optional[str] = None,
        talent_id: Optional[str] = None,
        mp_id: Optional[str] = None,
    ) -> GetShopFinderProductOverallResponse:
        """接口英文名：getshopfinderproductoverall

        该接口用于获取带货达人详情。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param finder_id: 视频号id（finder_id、talent_id、mp_id三者必填其一）。
        :type finder_id: Optional[str]
        :param talent_id: 达人号ID（finder_id、talent_id、mp_id三者必填其一）。
        :type talent_id: Optional[str]
        :param mp_id: 公众号ID（finder_id、talent_id、mp_id三者必填其一）。
        :type mp_id: Optional[str]
        :returns: GetShopFinderProductOverallResponse 对象，业务结果位于 data，其中的字段有 pay_gmv、pay_product_id_cnt、pay_uv。
        :rtype: GetShopFinderProductOverallResponse

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderproductoverall.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/shop/finder/product/overall/get",
            json=GetShopFinderProductOverallRequest(
                ds=ds, finder_id=finder_id, talent_id=talent_id, mp_id=mp_id
            ).to_payload(),
            result_processor=response_parser(GetShopFinderProductOverallResponse),
        )

    @validate_request
    async def get_shop_live_list(
        self, *, ds: str, finder_id: str
    ) -> GetShopLiveListResponse:
        """接口英文名：getshoplivelist

        该接口用于获取店铺开播列表。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param finder_id: 视频号ID。
        :type finder_id: str
        :returns: GetShopLiveListResponse 对象中的 live_list 表示开播列表。
        :rtype: GetShopLiveListResponse

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshoplivelist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/shop/live/list/get",
            json=GetShopLiveListRequest(ds=ds, finder_id=finder_id).to_payload(),
            result_processor=response_parser(GetShopLiveListResponse),
        )

    @validate_request
    async def get_shop_overall(self, *, ds: str) -> GetShopOverallResponse:
        """接口英文名：getshopoverall

        该接口用于获取电商数据概览。

        :param ds: 日期，格式 YYYYMMDD。
        :type ds: str
        :returns: GetShopOverallResponse 对象，业务结果位于 data，其中的字段有 pay_gmv、pay_uv、pay_order_cnt。
        :rtype: GetShopOverallResponse

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopoverall.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/shop/overall/get",
            json=GetShopOverallRequest(ds=ds).to_payload(),
            result_processor=response_parser(GetShopOverallResponse),
        )

    @validate_request
    async def get_shop_product_data(
        self, *, ds: str, product_id: int
    ) -> GetShopProductDataResponse:
        """接口英文名：getshopproductdata

        该接口用于获取商品详细信息。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param product_id: 商品id。
        :type product_id: int
        :returns: GetShopProductDataResponse 对象中的 product_info 表示商品详细信息。
        :rtype: GetShopProductDataResponse

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopproductdata.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/shop/product/data/get",
            json=GetShopProductDataRequest(ds=ds, product_id=product_id).to_payload(),
            result_processor=response_parser(GetShopProductDataResponse),
        )

    @validate_request
    async def get_shop_product_list(
        self, *, ds: str, limit: Optional[int] = 10, offset: Optional[int] = None
    ) -> GetShopProductListResponse:
        """接口英文名：getshopproductlist

        该接口用于获取商品列表。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param limit: 分页参数，如果不填，默认只会返回10条商品数据。
        :type limit: Optional[int]
        :param offset: 分页参数，如果不填，默认只会返回10条商品数据。
        :type offset: Optional[int]
        :returns: GetShopProductListResponse 对象，包含 product_list、total_count。
        :rtype: GetShopProductListResponse

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/shop/product/list/get",
            json=GetShopProductListRequest(
                ds=ds, limit=limit, offset=offset
            ).to_payload(),
            result_processor=response_parser(GetShopProductListResponse),
        )

    @renamed_keywords(type="user_type")
    @validate_request
    async def get_shop_sale_profile_data(
        self, *, ds: str, user_type: int
    ) -> GetShopSaleProfileDataResponse:
        """接口英文名：getshopsaleprofiledata

        该接口用于获取店铺人群数据。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param user_type: 用户类型。
        :type user_type: int
        :returns: GetShopSaleProfileDataResponse 对象，业务结果位于 data，其中的字段有 field_list。
        :rtype: GetShopSaleProfileDataResponse

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopsaleprofiledata.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/shop/sale/profile/data/get",
            json=GetShopSaleProfileDataRequest(ds=ds, type=user_type).to_payload(),
            result_processor=response_parser(GetShopSaleProfileDataResponse),
        )
