# Generated from src/pay/api/business_circle/points.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource
from wechat_sdk.pay.models.business_circle.points import EmptyResponse, NotifyRequest


class PointsAPI(PayResource):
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
        """接口英文名：POST /v3/businesscircle/points/notify

        该接口用于商圈会员积分同步。

        :param sub_mch_id: 商圈商户ID。
        :type sub_mch_id: Optional[str]
        :param transaction_id: 微信订单号。
        :type transaction_id: str
        :param open_id: 顾客OpenID。
        :type open_id: Optional[str]
        :param earn_points: 是否获得积分。
        :type earn_points: bool
        :param increased_points: 订单新增积分值。
        :type increased_points: int
        :param points_update_time: 积分更新时间。
        :type points_update_time: str
        :param no_points_remarks: 未获得积分的备注信息。
        :type no_points_remarks: Optional[str]
        :param total_points: 顾客积分总额。
        :type total_points: Optional[int]
        :param shop_name: 门店名称。
        :type shop_name: Optional[str]
        :param point_type: 积分类型。
        :type point_type: Optional[str]
        :param shop_number: 门店编号。
        :type shop_number: Optional[str]
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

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
