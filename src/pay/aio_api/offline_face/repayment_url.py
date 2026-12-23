# Generated from src/pay/api/offline_face/repayment_url.py by tools/generate_aio_api.py.
"""微信支付线下刷脸还款链接接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ..._resource import PayResource
from ...models.offline_face.repayment_url import (
    CreateUrlRequest,
    CreateUrlResponse,
)


class RepaymentUrlAPI(PayResource):
    """微信支付线下刷脸还款链接接口."""

    @validate_request
    async def create_url(
        self, *, out_user_id: str, organization_id: str
    ) -> CreateUrlResponse:
        """接口英文名：POST /v3/offlineface/repayment-url.

        该接口用于获取校园刷脸还款链接。

        Args:
            out_user_id (str): 商户用户ID。
            organization_id (str): 机构ID。

        Returns:
            CreateUrlResponse: 包含 repayment_url、expire_at。

        Notes:
            https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "POST",
            "/v3/offlineface/repayment-url",
            json=CreateUrlRequest(
                out_user_id=out_user_id, organization_id=organization_id
            ).to_payload(),
            result_processor=response_parser(CreateUrlResponse),
        )
