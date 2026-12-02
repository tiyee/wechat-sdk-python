# Generated from src/pay/api/certificates.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource
from wechat_sdk.pay.models.certificates import GetCertificatesResponse


class CertificatesAPI(PayResource):
    @validate_request
    async def get_certificates(self) -> GetCertificatesResponse:
        """接口英文名：GET /v3/certificates

        该接口用于下载平台证书。

        :returns: GetCertificatesResponse 对象，业务结果位于 data，其中的字段有 serial_no、effective_time、expire_time。
        :rtype: GetCertificatesResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012551764.md
        """
        return await self._arequest(
            "GET",
            "/v3/certificates",
            result_processor=response_parser(GetCertificatesResponse),
        )
