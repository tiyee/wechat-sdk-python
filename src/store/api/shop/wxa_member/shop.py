from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.wxa_member.shop import V3GetWxaInfoResponse


class ShopAPI(StoreAPI):
    @validate_request
    def v3_get_wxa_info(self) -> V3GetWxaInfoResponse:
        """接口英文名：v3_getwxainfo

        该接口用于小店获取关联小程序信息。

        :returns: V3GetWxaInfoResponse 对象，包含 wxa_app_id、info、state。
        :rtype: V3GetWxaInfoResponse

        https://developers.weixin.qq.com/doc/store/shop/API/wxamember/shop/api_v3_getwxainfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/vip/v3/wxa/info/get",
            result_processor=response_parser(V3GetWxaInfoResponse),
        )
