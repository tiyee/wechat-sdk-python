from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource
from wechat_sdk.pay.models.businesscircle.parkings import EmptyResponse, SyncRequest


class ParkingsAPI(PayResource):
    @validate_request
    def sync(
        self,
        *,
        sub_mchid: Optional[str] = None,
        brandid: int,
        openid: str,
        plate_number: str,
        state: str,
        time: str,
    ) -> EmptyResponse:
        """接口英文名：POST /v3/businesscircle/parkings

        该接口用于商圈会员停车状态同步。

        :param sub_mchid: 子商户号。
        :type sub_mchid: Optional[str]
        :param brandid: 品牌ID。
        :type brandid: int
        :param openid: 用户标识。
        :type openid: str
        :param plate_number: 车牌号。
        :type plate_number: str
        :param state: 状态。
        :type state: str
        :param time: 时间。
        :type time: str
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012535502.md
        """
        return self._request(
            "POST",
            "/v3/businesscircle/parkings",
            json=SyncRequest(
                sub_mchid=sub_mchid,
                brandid=brandid,
                appid=self.client._require_credential("app_id"),
                openid=openid,
                plate_number=plate_number,
                state=state,
                time=time,
            ).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )
