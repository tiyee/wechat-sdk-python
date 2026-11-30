from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.wecom import (
    ShopGetWecomOpenIDRequest,
    ShopGetWecomOpenIDResponse,
)


class WecomAPI(StoreAPI):
    @validate_request
    def shop_get_wecom_openid(
        self, *, corp_id: str, user_id: Optional[str] = None
    ) -> AccountResponse[ShopGetWecomOpenIDResponse]:
        """接口英文名：shop_get_wecom_openid

        该接口用于获取关联账号企微id。

        :param corp_id: 见企微文档基本概念介绍corpid小节。
        :type corp_id: str
        :param user_id: 见企微文档基本概念介绍userid小节, 需要保证user_id属于corp_id。
        :type user_id: Optional[str]
        :returns: ShopGetWecomOpenIDResponse 对象，业务结果位于 data，其中的字段有 wecom_corp_id、wecom_user_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ShopGetWecomOpenIDResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/wecom/api_shop_get_wecom_openid.md
        """
        return self._request(
            "POST",
            "/channels/ec/wecom/get_wecom_id",
            json=ShopGetWecomOpenIDRequest(
                corp_id=corp_id, user_id=user_id
            ).to_payload(),
            result_processor=account_response_parser(ShopGetWecomOpenIDResponse),
        )
