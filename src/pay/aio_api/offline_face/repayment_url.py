# Generated from src/pay/api/offline_face/repayment_url.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource
from wechat_sdk.pay.models.offline_face.repayment_url import (
    CreateUrlRequest,
    CreateUrlResponse,
)


class RepaymentUrlAPI(PayResource):
    @validate_request
    async def create_url(
        self, *, out_user_id: str, organization_id: str
    ) -> CreateUrlResponse:
        """接口英文名：POST /v3/offlineface/repayment-url

        该接口用于获取校园刷脸还款链接。

        :param out_user_id: 商户用户ID。
        :type out_user_id: str
        :param organization_id: 机构ID。
        :type organization_id: str
        :returns: CreateUrlResponse 对象，包含 repayment_url、expire_at。
        :rtype: CreateUrlResponse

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
