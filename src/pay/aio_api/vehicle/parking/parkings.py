# Generated from src/pay/api/vehicle/parking/parkings.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource
from wechat_sdk.pay.models.vehicle.parking.parkings import (
    CreateParkingRequest,
    CreateParkingResponse,
)


class ParkingsAPI(PayResource):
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
        """接口英文名：POST /v3/vehicle/parking/parkings

        该接口用于创建停车入场。

        :param out_parking_no: 商户入场ID。
        :type out_parking_no: str
        :param plate_number: 车牌号。
        :type plate_number: str
        :param plate_color: 车牌颜色。
        :type plate_color: str
        :param notify_url: 回调通知URL。
        :type notify_url: str
        :param start_time: 入场时间。
        :type start_time: str
        :param parking_name: 停车场名称。
        :type parking_name: str
        :param free_duration: 免费时长，单位为秒。
        :type free_duration: int
        :returns: CreateParkingResponse 对象，包含 id、out_parking_no、plate_number、plate_color 等字段。
        :rtype: CreateParkingResponse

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
