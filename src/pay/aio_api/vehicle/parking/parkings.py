# Generated from src/pay/api/vehicle/parking/parkings.py by tools/generate_aio_api.py.
"""微信支付车主服务停车接口."""

from .....core.request import validate_request
from .....core.responses import response_parser
from ...._resource import PayResource
from ....models.vehicle.parking.parkings import (
    CreateParkingRequest,
    CreateParkingResponse,
)


class ParkingsAPI(PayResource):
    """微信支付车主服务停车接口."""

    @validate_request
    async def create_parking(
        self,
        *,
        out_parking_no: str,
        plate_number: str,
        plate_color: str,
        notify_url: str,
        start_time: str,
        parking_name: str,
        free_duration: int,
    ) -> CreateParkingResponse:
        """接口英文名：POST /v3/vehicle/parking/parkings.

        该接口用于创建停车入场。

        Args:
            out_parking_no (str): 商户入场ID。
            plate_number (str): 车牌号。
            plate_color (str): 车牌颜色。
            notify_url (str): 回调通知URL。
            start_time (str): 入场时间。
            parking_name (str): 停车场名称。
            free_duration (int): 免费时长，单位为秒。

        Returns:
            CreateParkingResponse: 包含 id、out_parking_no、plate_number、plate_color 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012533937.md
        """
        return await self._arequest(
            "POST",
            "/v3/vehicle/parking/parkings",
            json=CreateParkingRequest(
                out_parking_no=out_parking_no,
                plate_number=plate_number,
                plate_color=plate_color,
                notify_url=notify_url,
                start_time=start_time,
                parking_name=parking_name,
                free_duration=free_duration,
            ).to_payload(),
            result_processor=response_parser(CreateParkingResponse),
        )
