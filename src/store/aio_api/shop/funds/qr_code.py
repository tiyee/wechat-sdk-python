# Generated from src/store/api/shop/funds/qr_code.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.shop.funds.qr_code import (
    EcCheckQrCodeRequest,
    EcCheckQrCodeResponse,
    EcGetQrCodeRequest,
    EcGetQrCodeResponse,
)


class QrCodeAPI(StoreAPI):
    @renamed_keywords(qrcode_ticket="qr_code_ticket")
    @validate_request
    async def ec_get_qr_code(self, *, qr_code_ticket: str) -> EcGetQrCodeResponse:
        """接口英文名：ecgetqrcode

        该接口用于获取二维码。

        :param qr_code_ticket: 二维码ticket，可通过生成二维码接口获取。
        :type qr_code_ticket: str
        :returns: EcGetQrCodeResponse 对象中的 qr_code_buf 表示二维码(base64编码二进制,需要base64解码)。
        :rtype: EcGetQrCodeResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/qrcode/api_ecgetqrcode.md
        """
        return await self._arequest(
            "POST",
            "/shop/funds/qrcode/get",
            json=EcGetQrCodeRequest(qrcode_ticket=qr_code_ticket).to_payload(),
            result_processor=response_parser(EcGetQrCodeResponse),
        )

    @renamed_keywords(qrcode_ticket="qr_code_ticket")
    @validate_request
    async def ec_check_qr_code(self, *, qr_code_ticket: str) -> EcCheckQrCodeResponse:
        """接口英文名：eccheckqrcode

        该接口用于查询扫码状态。

        :param qr_code_ticket: 二维码ticket，可从商户提现接口获取。
        :type qr_code_ticket: str
        :returns: EcCheckQrCodeResponse 对象，包含 status、self_check_err_code、self_check_err_msg、scan_user_type。
        :rtype: EcCheckQrCodeResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/qrcode/api_eccheckqrcode.md
        """
        return await self._arequest(
            "POST",
            "/shop/funds/qrcode/check",
            json=EcCheckQrCodeRequest(qrcode_ticket=qr_code_ticket).to_payload(),
            result_processor=response_parser(EcCheckQrCodeResponse),
        )
