# Generated from src/pay/api/vehicle/parking/services.py by tools/generate_aio_api.py.
from .....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from .....core.responses import response_parser
from ...._resource import PayResource
from ....models.vehicle.parking.services import (
    FindParams,
    FindResponse,
)


class ServicesAPI(PayResource):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def find(
        self, *, plate_number: str, open_id: str, plate_color: str
    ) -> FindResponse:
        """接口英文名：GET /v3/vehicle/parking/services/find

        该接口用于查询车牌服务开通信息。

        :param plate_number: 车牌号。
        :type plate_number: str
        :param open_id: 用户标识。
        :type open_id: str
        :param plate_color: 车牌颜色。
        :type plate_color: str
        :returns: FindResponse 对象，包含 plate_number、plate_color、service_open_time、open_id 等字段。
        :rtype: FindResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012534043.md
        """
        return await self._arequest(
            "GET",
            "/v3/vehicle/parking/services/find",
            params=parse_query(
                FindParams,
                {
                    "appid": self.client._require_credential("app_id"),
                    "plate_number": plate_number,
                    "openid": open_id,
                    "plate_color": plate_color,
                },
            ),
            result_processor=response_parser(FindResponse),
        )
