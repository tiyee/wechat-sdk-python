# Generated from src/channels/api/compass.py by tools/generate_aio_api.py.
from wechat_sdk.channels.aio_api._api import ChannelsAPI
from wechat_sdk.channels.models.compass import (
    GetFinderOverallRequest,
    GetFinderOverallResponse,
    GetFinderProductDataRequest,
    GetFinderProductDataResponse,
    GetFinderProductListRequest,
    GetFinderProductListResponse,
    GetFinderSaleProfileDataRequest,
    GetFinderSaleProfileDataResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser


class CompassAPI(ChannelsAPI):
    @validate_request
    async def get_finder_overall(self, *, ds: str) -> GetFinderOverallResponse:
        """接口英文名：getfinderoverall

        该接口用于获取电商概览数据。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :returns: GetFinderOverallResponse 对象，业务结果位于 data，其中的字段有 pay_gmv、live_pay_gmv、feed_pay_gmv。
        :rtype: GetFinderOverallResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderoverall.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/finder/overall/get",
            json=GetFinderOverallRequest(ds=ds).to_payload(),
            result_processor=response_parser(GetFinderOverallResponse),
        )

    @validate_request
    async def get_finder_product_data(self, *, ds: str) -> GetFinderProductDataResponse:
        """接口英文名：getfinderproductdata

        该接口用于获取带货商品数据。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :returns: 包含 product_info 的 GetFinderProductDataResponse 对象。
        :rtype: GetFinderProductDataResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderproductdata.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/finder/product/data/get",
            json=GetFinderProductDataRequest(ds=ds).to_payload(),
            result_processor=response_parser(GetFinderProductDataResponse),
        )

    @validate_request
    async def get_finder_product_list(self, *, ds: str) -> GetFinderProductListResponse:
        """接口英文名：getfinderproductlist

        该接口用于获取带货商品列表。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :returns: 包含 product_list 的 GetFinderProductListResponse 对象。
        :rtype: GetFinderProductListResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/finder/product/list/get",
            json=GetFinderProductListRequest(ds=ds).to_payload(),
            result_processor=response_parser(GetFinderProductListResponse),
        )

    @validate_request
    async def get_finder_sale_profile_data(
        self, *, ds: str, type: int
    ) -> GetFinderSaleProfileDataResponse:
        """接口英文名：getfindersaleprofiledata

        该接口用于获取带货人群数据。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param type: 用户类型，详情请参考下文。
        :type type: int
        :returns: GetFinderSaleProfileDataResponse 对象，业务结果位于 data，其中的字段有 field_list。
        :rtype: GetFinderSaleProfileDataResponse

        https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfindersaleprofiledata.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/compass/finder/sale/profile/data/get",
            json=GetFinderSaleProfileDataRequest(ds=ds, type=type).to_payload(),
            result_processor=response_parser(GetFinderSaleProfileDataResponse),
        )
