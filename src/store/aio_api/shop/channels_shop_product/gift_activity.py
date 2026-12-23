# Generated from src/store/api/shop/channels_shop_product/gift_activity.py by tools/generate_aio_api.py.
"""微信小店商品送礼活动接口."""

from typing import Optional

from .....core.request import JSON, validate_request
from .....core.responses import response_parser
from ....models.shop.channels_shop_product.gift_activity import (
    AddGiftActivityRequest,
    AddGiftActivityResponse,
    DeleteGiftActivityRequest,
    StatusResponse,
    StopGiftActivityRequest,
)
from ..._api import StoreAPI


class GiftActivityAPI(StoreAPI):
    """微信小店商品送礼活动接口."""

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
        """接口英文名：addgiftactivity.

        该接口用于创建赠品活动。

        Args:
            title (str): 买赠活动标题。
            start_time (int): 买赠活动开始时间(秒级时间戳)，只能取大于等于当前时间的值，且距离当前时间不得超过 30 天。
            end_time (int): 买赠活动结束时间(秒级时间戳)。
            detail (JSON): 活动详情。

                - show_scene（数值，买赠活动生效场景）
                - receive_limit（对象，限领规则）
                - main_products（对象列表，买赠活动主商品列表，至少 1 个、最多 1000 个）
                - gift_set（对象）
                - activity_type（数值，活动类型）
                - threshold_type（数值，满赠门槛类型，activity_type=2 时必填）
                - threshold_money（数值）
                - threshold_product_num（数值，满赠门槛件数）
            activity_id (Optional[int]): 买赠活动 id ，如果不填，则自动生成。

        Returns:
            AddGiftActivityResponse: activity_id 表示买赠活动 ID ，创建成功后返回。

        Notes:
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
        """接口英文名：deleteGiftActivity.

        该接口用于删除赠品活动。

        Args:
            activity_id (int): 买赠活动 ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：stopgiftactivity.

        该接口用于停止赠品活动。

        Args:
            activity_id (str): 买赠活动 ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/giftactivity/api_stopgiftactivity.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/activity/stop",
            json=StopGiftActivityRequest(activity_id=activity_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
