# Generated from src/store/api/shop/wecom.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.shop.wecom import (
    ShopGetWeComOpenIDRequest,
    ShopGetWeComOpenIDResponse,
)


class WeComAPI(StoreAPI):
    @validate_request
    async def shop_get_wecom_open_id(
        self, *, corp_id: str, user_id: Optional[str] = None
    ) -> ShopGetWeComOpenIDResponse:
        """接口英文名：shop_get_wecom_openid

        该接口用于获取关联账号企微id。

        :param corp_id: 见企微文档基本概念介绍corpid小节。
        :type corp_id: str
        :param user_id: 见企微文档基本概念介绍userid小节, 需要保证user_id属于corp_id。
        :type user_id: Optional[str]
        :returns: ShopGetWeComOpenIDResponse 对象，业务结果位于 data，其中的字段有 wecom_corp_id、wecom_user_id。
        :rtype: ShopGetWeComOpenIDResponse

        https://developers.weixin.qq.com/doc/store/shop/API/wecom/api_shop_get_wecom_openid.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/wecom/get_wecom_id",
            json=ShopGetWeComOpenIDRequest(
                corp_id=corp_id, user_id=user_id
            ).to_payload(),
            result_processor=response_parser(ShopGetWeComOpenIDResponse),
        )

    shop_get_wecom_openid = shop_get_wecom_open_id
