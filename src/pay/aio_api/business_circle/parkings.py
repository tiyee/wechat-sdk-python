# Generated from src/pay/api/business_circle/parkings.py by tools/generate_aio_api.py.
"""微信支付智慧商圈停车接口."""

from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ..._resource import PayResource
from ...models.business_circle.parkings import (
    EmptyResponse,
    SyncRequest,
)


class ParkingsAPI(PayResource):
    """微信支付智慧商圈停车接口."""

    @renamed_keywords(
        time="event_time", sub_mchid="sub_mch_id", brandid="brand_id", openid="open_id"
    )
    @validate_request
    async def sync(
        self,
        *,
        sub_mch_id: Optional[str] = None,
        brand_id: int,
        open_id: str,
        plate_number: str,
        state: str,
        event_time: str,
    ) -> EmptyResponse:
        """接口英文名：POST /v3/businesscircle/parkings.

        该接口用于商圈会员停车状态同步。

        Args:
            sub_mch_id (Optional[str]): 子商户号。
            brand_id (int): 品牌ID。
            open_id (str): 用户标识。
            plate_number (str): 车牌号。
            state (str): 状态。
            event_time (str): 时间。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012535502.md
        """
        return await self._arequest(
            "POST",
            "/v3/businesscircle/parkings",
            json=SyncRequest(
                sub_mchid=sub_mch_id,
                brandid=brand_id,
                appid=self.client._require_credential("app_id"),
                openid=open_id,
                plate_number=plate_number,
                state=state,
                time=event_time,
            ).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )
