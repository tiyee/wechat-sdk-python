# Generated from src/store/api/shop/funds/qr_code.py by tools/generate_aio_api.py.
"""微信小店资金管理二维码接口."""

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.funds.qr_code import (
    EcCheckQrCodeRequest,
    EcCheckQrCodeResponse,
    EcGetQrCodeRequest,
    EcGetQrCodeResponse,
)
from ..._api import StoreAPI


class QrCodeAPI(StoreAPI):
    """微信小店资金管理二维码接口."""

    @renamed_keywords(qrcode_ticket="qr_code_ticket")
    @validate_request
    async def ec_get_qr_code(self, *, qr_code_ticket: str) -> EcGetQrCodeResponse:
        """接口英文名：ecgetqrcode.

        该接口用于获取二维码。

        Args:
            qr_code_ticket (str): 二维码ticket，可通过生成二维码接口获取。

        Returns:
            EcGetQrCodeResponse: qr_code_buf 表示二维码(base64编码二进制,需要base64解码)。

        Notes:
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
        """接口英文名：eccheckqrcode.

        该接口用于查询扫码状态。

        Args:
            qr_code_ticket (str): 二维码ticket，可从商户提现接口获取。

        Returns:
            EcCheckQrCodeResponse: 包含 status、self_check_err_code、self_check_err_msg、scan_user_type。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/funds/qrcode/api_eccheckqrcode.md
        """
        return await self._arequest(
            "POST",
            "/shop/funds/qrcode/check",
            json=EcCheckQrCodeRequest(qrcode_ticket=qr_code_ticket).to_payload(),
            result_processor=response_parser(EcCheckQrCodeResponse),
        )
