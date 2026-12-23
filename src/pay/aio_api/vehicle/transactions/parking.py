# Generated from src/pay/api/vehicle/transactions/parking.py by tools/generate_aio_api.py.
"""微信支付停车扣费接口."""

from typing import Optional

from .....core.request import validate_request
from .....core.responses import response_parser
from ...._resource import JSON, PayResource
from ....models.vehicle.transactions.parking import (
    DeductRequest,
    DeductResponse,
)


class ParkingAPI(PayResource):
    """微信支付停车扣费接口."""

    @validate_request
    async def deduct(
        self,
        *,
        description: str,
        attach: Optional[str] = None,
        out_trade_no: str,
        trade_scene: str,
        goods_tag: Optional[str] = None,
        notify_url: str,
        profit_sharing: Optional[str] = None,
        amount: JSON,
        parking_info: Optional[JSON] = None,
    ) -> DeductResponse:
        """接口英文名：POST /v3/vehicle/transactions/parking.

        该接口用于提交停车订单的扣费申请。

        Args:
            description (str): 服务描述。
            attach (Optional[str]): 附加数据。
            out_trade_no (str): 商户订单号。
            trade_scene (str): 交易场景。
            goods_tag (Optional[str]): 订单优惠标记。
            notify_url (str): 回调通知URL。
            profit_sharing (Optional[str]): 分账标识。
            amount (JSON): 订单金额。

                - total（int，订单金额）
                - currency（str，货币类型）
            parking_info (Optional[JSON]): 停车场景信息。

                - parking_id（str，入场ID）
                - plate_number（str，车牌号）
                - plate_color（str，车牌颜色）
                - start_time（str，入场时间）
                - end_time（str，出场时间）
                - parking_name（str，停车场名称）
                - charging_duration（int，计费时长）
                - device_id（str，停车场设备ID）

        Returns:
            DeductResponse: 包含 sp_mch_id、description、create_time、out_trade_no 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012534352.md
        """
        return await self._arequest(
            "POST",
            "/v3/vehicle/transactions/parking",
            json=DeductRequest(
                appid=self.client._require_credential("app_id"),
                description=description,
                attach=attach,
                out_trade_no=out_trade_no,
                trade_scene=trade_scene,
                goods_tag=goods_tag,
                notify_url=notify_url,
                profit_sharing=profit_sharing,
                amount=amount,
                parking_info=parking_info,
            ).to_payload(),
            result_processor=response_parser(DeductResponse),
        )
