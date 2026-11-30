from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.wxamember.shop import V3GetWxaInfoResponse


class ShopAPI(StoreAPI):
    @validate_request
    def v3_getwxainfo(self) -> AccountResponse[V3GetWxaInfoResponse]:
        """接口英文名：v3_getwxainfo

        该接口用于小店获取关联小程序信息。

        :returns: V3GetWxaInfoResponse 对象，包含 wxa_appid、info、state。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[V3GetWxaInfoResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/wxamember/shop/api_v3_getwxainfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/vip/v3/wxa/info/get",
            result_processor=account_response_parser(V3GetWxaInfoResponse),
        )
