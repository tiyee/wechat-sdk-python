from wechat_sdk.channels.api._api import ChannelsAPI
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
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)


class CompassAPI(ChannelsAPI):
    @validate_request
    def getfinderoverall(self, *, ds: str) -> AccountResponse[GetFinderOverallResponse]:
        """接口英文名：getfinderoverall

        该接口用于获取电商概览数据。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :returns: GetFinderOverallResponse 对象，业务结果位于 data，其中的字段有 pay_gmv、live_pay_gmv、feed_pay_gmv。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFinderOverallResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderoverall.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/finder/overall/get",
            json=GetFinderOverallRequest(ds=ds).to_payload(),
            result_processor=account_response_parser(GetFinderOverallResponse),
        )

    @validate_request
    def getfinderproductdata(
        self, *, ds: str
    ) -> AccountResponse[GetFinderProductDataResponse]:
        """接口英文名：getfinderproductdata

        该接口用于获取带货商品数据。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :returns: 包含 product_info 的 GetFinderProductDataResponse 对象。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFinderProductDataResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderproductdata.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/finder/product/data/get",
            json=GetFinderProductDataRequest(ds=ds).to_payload(),
            result_processor=account_response_parser(GetFinderProductDataResponse),
        )

    @validate_request
    def getfinderproductlist(
        self, *, ds: str
    ) -> AccountResponse[GetFinderProductListResponse]:
        """接口英文名：getfinderproductlist

        该接口用于获取带货商品列表。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :returns: 包含 product_list 的 GetFinderProductListResponse 对象。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFinderProductListResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderproductlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/finder/product/list/get",
            json=GetFinderProductListRequest(ds=ds).to_payload(),
            result_processor=account_response_parser(GetFinderProductListResponse),
        )

    @validate_request
    def getfindersaleprofiledata(
        self, *, ds: str, type: int
    ) -> AccountResponse[GetFinderSaleProfileDataResponse]:
        """接口英文名：getfindersaleprofiledata

        该接口用于获取带货人群数据。

        :param ds: 日期，格式YYYYMMDD。
        :type ds: str
        :param type: 用户类型，详情请参考下文。
        :type type: int
        :returns: GetFinderSaleProfileDataResponse 对象，业务结果位于 data，其中的字段有 field_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFinderSaleProfileDataResponse]

        https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfindersaleprofiledata.md
        """
        return self._request(
            "POST",
            "/channels/ec/compass/finder/sale/profile/data/get",
            json=GetFinderSaleProfileDataRequest(ds=ds, type=type).to_payload(),
            result_processor=account_response_parser(GetFinderSaleProfileDataResponse),
        )
