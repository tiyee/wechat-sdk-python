"""微信小店资金管理二维码的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse
from .....core.models import StatusResponse as StatusResponse


class EcGetQrCodeResponse(BaseResponse):
    """获取二维码的响应数据.

    Attributes:
        qr_code_buf: 二维码(base64编码二进制,需要base64解码)。协议字段为 qrcode_buf。
    """

    qr_code_buf: Optional[str] = Field(
        None, alias="qrcode_buf", description="二维码(base64编码二进制,需要base64解码)"
    )


class EcCheckQrCodeResponse(BaseResponse):
    """查询扫码状态的响应数据.

    Attributes:
        status: 扫码状态。
        self_check_err_code: 业务返回错误码。
        self_check_err_msg: 业务返回错误信息。
        scan_user_type: 扫码者身份。
    """

    status: Optional[int] = Field(None, description="扫码状态")
    self_check_err_code: Optional[int] = Field(None, description="业务返回错误码")
    self_check_err_msg: Optional[str] = Field(None, description="业务返回错误信息")
    scan_user_type: Optional[int] = Field(None, description="扫码者身份")


class EcGetQrCodeRequest(BaseRequest):
    """获取二维码的请求参数.

    Attributes:
        qr_code_ticket: 二维码ticket，可通过生成二维码接口获取。协议字段为 qrcode_ticket。
    """

    qr_code_ticket: str = Field(
        alias="qrcode_ticket", description="二维码ticket，可通过生成二维码接口获取。"
    )


class EcCheckQrCodeRequest(BaseRequest):
    """查询扫码状态的请求参数.

    Attributes:
        qr_code_ticket: 二维码ticket，可从商户提现接口获取。协议字段为 qrcode_ticket。
    """

    qr_code_ticket: str = Field(
        alias="qrcode_ticket", description="二维码ticket，可从商户提现接口获取。"
    )
