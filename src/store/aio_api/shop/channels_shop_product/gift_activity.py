# Generated from src/store/api/shop/channels_shop_product/gift_activity.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.shop.channels_shop_product.gift_activity import (
    AddGiftActivityRequest,
    AddGiftActivityResponse,
    DeleteGiftActivityRequest,
    StatusResponse,
    StopGiftActivityRequest,
)


class GiftActivityAPI(StoreAPI):
    @validate_request
    async def add_gift_activity(
        self,
        *,
        title: str,
        start_time: int,
        end_time: int,
        detail: JSON,
        activity_id: Optional[int] = None,
    ) -> AddGiftActivityResponse:
        """接口英文名：addgiftactivity

        该接口用于创建赠品活动。

        :param title: 买赠活动标题。
        :type title: str
        :param start_time: 买赠活动开始时间(秒级时间戳)，只能取大于等于当前时间的值，且距离当前时间不得超过 30 天。
        :type start_time: int
        :param end_time: 买赠活动结束时间(秒级时间戳)。
        :type end_time: int
        :param detail: 活动详情。

            - show_scene（数值，买赠活动生效场景）
            - receive_limit（对象，限领规则）
            - main_products（对象列表，买赠活动主商品列表，至少 1 个、最多 1000 个）
            - gift_set（对象）
            - activity_type（数值，活动类型）
            - threshold_type（数值，满赠门槛类型，activity_type=2 时必填）
            - threshold_money（数值）
            - threshold_product_num（数值，满赠门槛件数）

        :type detail: JSON
        :param activity_id: 买赠活动 id ，如果不填，则自动生成。
        :type activity_id: Optional[int]
        :returns: AddGiftActivityResponse 对象中的 activity_id 表示买赠活动 ID ，创建成功后返回。
        :rtype: AddGiftActivityResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/giftactivity/api_addgiftactivity.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/activity/add",
            json=AddGiftActivityRequest(
                activity_id=activity_id,
                title=title,
                start_time=start_time,
                end_time=end_time,
                detail=detail,
            ).to_payload(),
            result_processor=response_parser(AddGiftActivityResponse),
        )

    @validate_request
    async def delete_gift_activity(self, *, activity_id: int) -> StatusResponse:
        """接口英文名：deleteGiftActivity

        该接口用于删除赠品活动。

        :param activity_id: 买赠活动 ID。
        :type activity_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/giftactivity/api_deletegiftactivity.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/activity/del",
            json=DeleteGiftActivityRequest(activity_id=activity_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def stop_gift_activity(self, *, activity_id: str) -> StatusResponse:
        """接口英文名：stopgiftactivity

        该接口用于停止赠品活动。

        :param activity_id: 买赠活动 ID。
        :type activity_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/giftactivity/api_stopgiftactivity.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/activity/stop",
            json=StopGiftActivityRequest(activity_id=activity_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
