from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class EcGetQrCodeResponse(BaseResponse):
    qr_code_buf: Optional[str] = Field(
        None, alias="qrcode_buf", description="二维码(base64编码二进制,需要base64解码)"
    )


class EcCheckQrCodeResponse(BaseResponse):
    status: Optional[int] = Field(None, description="扫码状态")
    self_check_err_code: Optional[int] = Field(None, description="业务返回错误码")
    self_check_err_msg: Optional[str] = Field(None, description="业务返回错误信息")
    scan_user_type: Optional[int] = Field(None, description="扫码者身份")


class EcGetQrCodeRequest(BaseRequest):
    qr_code_ticket: str = Field(
        alias="qrcode_ticket", description="二维码ticket，可通过生成二维码接口获取。"
    )


class EcCheckQrCodeRequest(BaseRequest):
    qr_code_ticket: str = Field(
        alias="qrcode_ticket", description="二维码ticket，可从商户提现接口获取。"
    )
