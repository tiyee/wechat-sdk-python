# Generated from src/pay/api/vehicle/parking/services.py by tools/generate_aio_api.py.
"""微信支付停车服务管理接口."""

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
    """微信支付停车服务管理接口."""

    @renamed_keywords(openid="open_id")
    @validate_request
    async def find(
        self, *, plate_number: str, open_id: str, plate_color: str
    ) -> FindResponse:
        """接口英文名：GET /v3/vehicle/parking/services/find.

        该接口用于查询车牌服务开通信息。

        Args:
            plate_number (str): 车牌号。
            open_id (str): 用户标识。
            plate_color (str): 车牌颜色。

        Returns:
            FindResponse: 包含 plate_number、plate_color、service_open_time、open_id 等字段。

        Notes:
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
