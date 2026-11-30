from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.compass import (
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


class CompassAPI(StoreAPI):
    @validate_request
    def getshopfinderauthorizationlist(
        self,
    ) -> AccountResponse[GetShopFinderAuthorizationListResponse]:
        """接口英文名：getshopfinderauthorizationlist

        该接口用于获取授权视频号列表。

        :returns: GetShopFinderAuthorizationListResponse 对象中的 authorized_finder_id_list 表示授权视频号id列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopFinderAuthorizationListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderauthorizationlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/shop/finder/authorization/list/get",
            result_processor=account_response_parser(
                GetShopFinderAuthorizationListResponse
            ),
        )

    @validate_request
    def getshopfinderlist(
        self, *, ds: str, version: Optional[str] = None
    ) -> AccountResponse[GetShopFinderListResponse]:
        """接口英文名：getshopfinderlist

        该接口用于获取带货达人列表。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param version: 填'v2'会返回带货者身份的id。
        :type version: Optional[str]
        :returns: GetShopFinderListResponse 对象中的 finder_list 表示视频号列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopFinderListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/shop/finder/list/get",
            json=GetShopFinderListRequest(ds=ds, version=version).to_payload(),
            result_processor=account_response_parser(GetShopFinderListResponse),
        )

    @validate_request
    def getshopfinderoverall(
        self, *, ds: str
    ) -> AccountResponse[GetShopFinderOverallResponse]:
        """接口英文名：getshopfinderoverall

        该接口用于获取带货数据概览。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :returns: GetShopFinderOverallResponse 对象，业务结果位于 data，其中的字段有 pay_gmv、pay_sales_finder_cnt、pay_product_id_cnt。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopFinderOverallResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderoverall.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/shop/finder/overall/get",
            json=GetShopFinderOverallRequest(ds=ds).to_payload(),
            result_processor=account_response_parser(GetShopFinderOverallResponse),
        )

    @validate_request
    def getshopfinderproductlist(
        self,
        *,
        ds: str,
        finder_id: Optional[str] = None,
        talent_id: Optional[str] = None,
        mp_id: Optional[str] = None,
    ) -> AccountResponse[GetShopFinderProductListResponse]:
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
        :returns: GetShopFinderProductListResponse 对象中的 product_list 表示商品信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopFinderProductListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderproductlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/shop/finder/product/list/get",
            json=GetShopFinderProductListRequest(
                ds=ds, finder_id=finder_id, talent_id=talent_id, mp_id=mp_id
            ).to_payload(),
            result_processor=account_response_parser(GetShopFinderProductListResponse),
        )

    @validate_request
    def getshopfinderproductoverall(
        self,
        *,
        ds: str,
        finder_id: Optional[str] = None,
        talent_id: Optional[str] = None,
        mp_id: Optional[str] = None,
    ) -> AccountResponse[GetShopFinderProductOverallResponse]:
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
        :returns: GetShopFinderProductOverallResponse 对象，业务结果位于 data，其中的字段有 pay_gmv、pay_product_id_cnt、pay_uv。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopFinderProductOverallResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderproductoverall.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/shop/finder/product/overall/get",
            json=GetShopFinderProductOverallRequest(
                ds=ds, finder_id=finder_id, talent_id=talent_id, mp_id=mp_id
            ).to_payload(),
            result_processor=account_response_parser(
                GetShopFinderProductOverallResponse
            ),
        )

    @validate_request
    def getshoplivelist(
        self, *, ds: str, finder_id: str
    ) -> AccountResponse[GetShopLiveListResponse]:
        """接口英文名：getshoplivelist

        该接口用于获取店铺开播列表。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param finder_id: 视频号ID。
        :type finder_id: str
        :returns: GetShopLiveListResponse 对象中的 live_list 表示开播列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopLiveListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshoplivelist.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/shop/live/list/get",
            json=GetShopLiveListRequest(ds=ds, finder_id=finder_id).to_payload(),
            result_processor=account_response_parser(GetShopLiveListResponse),
        )

    @validate_request
    def getshopoverall(self, *, ds: str) -> AccountResponse[GetShopOverallResponse]:
        """接口英文名：getshopoverall

        该接口用于获取电商数据概览。

        :param ds: 日期，格式 YYYYMMDD。
        :type ds: str
        :returns: GetShopOverallResponse 对象，业务结果位于 data，其中的字段有 pay_gmv、pay_uv、pay_order_cnt。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopOverallResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopoverall.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/shop/overall/get",
            json=GetShopOverallRequest(ds=ds).to_payload(),
            result_processor=account_response_parser(GetShopOverallResponse),
        )

    @validate_request
    def getshopproductdata(
        self, *, ds: str, product_id: int
    ) -> AccountResponse[GetShopProductDataResponse]:
        """接口英文名：getshopproductdata

        该接口用于获取商品详细信息。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param product_id: 商品id。
        :type product_id: int
        :returns: GetShopProductDataResponse 对象中的 product_info 表示商品详细信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopProductDataResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopproductdata.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/shop/product/data/get",
            json=GetShopProductDataRequest(ds=ds, product_id=product_id).to_payload(),
            result_processor=account_response_parser(GetShopProductDataResponse),
        )

    @validate_request
    def getshopproductlist(
        self, *, ds: str, limit: Optional[int] = 10, offset: Optional[int] = None
    ) -> AccountResponse[GetShopProductListResponse]:
        """接口英文名：getshopproductlist

        该接口用于获取商品列表。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param limit: 分页参数，如果不填，默认只会返回10条商品数据。
        :type limit: Optional[int]
        :param offset: 分页参数，如果不填，默认只会返回10条商品数据。
        :type offset: Optional[int]
        :returns: GetShopProductListResponse 对象，包含 product_list、total_count。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopProductListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopproductlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/shop/product/list/get",
            json=GetShopProductListRequest(
                ds=ds, limit=limit, offset=offset
            ).to_payload(),
            result_processor=account_response_parser(GetShopProductListResponse),
        )

    @validate_request
    def getshopsaleprofiledata(
        self, *, ds: str, type: int
    ) -> AccountResponse[GetShopSaleProfileDataResponse]:
        """接口英文名：getshopsaleprofiledata

        该接口用于获取店铺人群数据。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param type: 用户类型。
        :type type: int
        :returns: GetShopSaleProfileDataResponse 对象，业务结果位于 data，其中的字段有 field_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopSaleProfileDataResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopsaleprofiledata.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/shop/sale/profile/data/get",
            json=GetShopSaleProfileDataRequest(ds=ds, type=type).to_payload(),
            result_processor=account_response_parser(GetShopSaleProfileDataResponse),
        )
