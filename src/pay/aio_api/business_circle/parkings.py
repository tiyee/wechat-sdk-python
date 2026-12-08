# Generated from src/pay/api/business_circle/parkings.py by tools/generate_aio_api.py.
from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ..._resource import PayResource
from ...models.business_circle.parkings import (
    EmptyResponse,
    SyncRequest,
)


class ParkingsAPI(PayResource):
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
        """接口英文名：POST /v3/businesscircle/parkings

        该接口用于商圈会员停车状态同步。

        :param sub_mch_id: 子商户号。
        :type sub_mch_id: Optional[str]
        :param brand_id: 品牌ID。
        :type brand_id: int
        :param open_id: 用户标识。
        :type open_id: str
        :param plate_number: 车牌号。
        :type plate_number: str
        :param state: 状态。
        :type state: str
        :param event_time: 时间。
        :type event_time: str
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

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
