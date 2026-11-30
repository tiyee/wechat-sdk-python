from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.funds.qrcode import (
    EcCheckQrCodeRequest,
    EcCheckQrCodeResponse,
    EcGetQrCodeRequest,
    EcGetQrCodeResponse,
)


class QrcodeAPI(StoreAPI):
    @validate_request
    def ecgetqrcode(
        self, *, qrcode_ticket: str
    ) -> AccountResponse[EcGetQrCodeResponse]:
        """接口英文名：ecgetqrcode

        该接口用于获取二维码。

        :param qrcode_ticket: 二维码ticket，可通过生成二维码接口获取。
        :type qrcode_ticket: str
        :returns: EcGetQrCodeResponse 对象中的 qrcode_buf 表示二维码(base64编码二进制,需要base64解码)。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EcGetQrCodeResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/funds/qrcode/api_ecgetqrcode.md
        """
        return self._request(
            "POST",
            "/shop/funds/qrcode/get",
            json=EcGetQrCodeRequest(qrcode_ticket=qrcode_ticket).to_payload(),
            result_processor=account_response_parser(EcGetQrCodeResponse),
        )

    @validate_request
    def eccheckqrcode(
        self, *, qrcode_ticket: str
    ) -> AccountResponse[EcCheckQrCodeResponse]:
        """接口英文名：eccheckqrcode

        该接口用于查询扫码状态。

        :param qrcode_ticket: 二维码ticket，可从商户提现接口获取。
        :type qrcode_ticket: str
        :returns: EcCheckQrCodeResponse 对象，包含 status、self_check_err_code、self_check_err_msg、scan_user_type。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EcCheckQrCodeResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/funds/qrcode/api_eccheckqrcode.md
        """
        return self._request(
            "POST",
            "/shop/funds/qrcode/check",
            json=EcCheckQrCodeRequest(qrcode_ticket=qrcode_ticket).to_payload(),
            result_processor=account_response_parser(EcCheckQrCodeResponse),
        )
