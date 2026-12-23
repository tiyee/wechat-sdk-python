# Generated from src/pay/api/business_circle/points.py by tools/generate_aio_api.py.
"""微信支付智慧商圈积分接口."""

from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ..._resource import PayResource
from ...models.business_circle.points import (
    EmptyResponse,
    NotifyRequest,
)


class PointsAPI(PayResource):
    """微信支付智慧商圈积分接口."""

    @renamed_keywords(sub_mchid="sub_mch_id", openid="open_id")
    @validate_request
    async def notify(
        self,
        *,
        sub_mch_id: Optional[str] = None,
        transaction_id: str,
        open_id: Optional[str] = None,
        earn_points: bool,
        increased_points: int,
        points_update_time: str,
        no_points_remarks: Optional[str] = None,
        total_points: Optional[int] = None,
        shop_name: Optional[str] = None,
        point_type: Optional[str] = None,
        shop_number: Optional[str] = None,
    ) -> EmptyResponse:
        """接口英文名：POST /v3/businesscircle/points/notify.

        该接口用于商圈会员积分同步。

        Args:
            sub_mch_id (Optional[str]): 商圈商户ID。
            transaction_id (str): 微信订单号。
            open_id (Optional[str]): 顾客OpenID。
            earn_points (bool): 是否获得积分。
            increased_points (int): 订单新增积分值。
            points_update_time (str): 积分更新时间。
            no_points_remarks (Optional[str]): 未获得积分的备注信息。
            total_points (Optional[int]): 顾客积分总额。
            shop_name (Optional[str]): 门店名称。
            point_type (Optional[str]): 积分类型。
            shop_number (Optional[str]): 门店编号。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012534698.md
        """
        return await self._arequest(
            "POST",
            "/v3/businesscircle/points/notify",
            json=NotifyRequest(
                sub_mchid=sub_mch_id,
                transaction_id=transaction_id,
                appid=self.client.app_id,
                openid=open_id,
                earn_points=earn_points,
                increased_points=increased_points,
                points_update_time=points_update_time,
                no_points_remarks=no_points_remarks,
                total_points=total_points,
                shop_name=shop_name,
                point_type=point_type,
                shop_number=shop_number,
            ).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )
