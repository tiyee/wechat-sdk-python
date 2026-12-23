"""小程序生物认证的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse
from ...core.models import StatusResponse as StatusResponse


class VerifySignatureResponse(BaseResponse):
    """校验用户的 SOTER 生物认证签名的响应数据.

    Attributes:
        is_ok: 签名验证是否通过。
    """

    is_ok: Optional[bool] = Field(None, description="验证结果")


class VerifySignatureRequest(BaseRequest):
    """校验用户的 SOTER 生物认证签名的请求参数.

    Attributes:
        open_id: 用户 openid。
        json_string: 通过 wx.startSoterAuthentication 成功回调获得的 resultJSON 字段。
        json_signature: 通过wx.startSoterAuthentication 成功回调获得的 resultJSONSignature 字段。
    """

    open_id: str = Field(alias="openid", description="用户 openid。")
    json_string: str = Field(
        description="通过 wx.startSoterAuthentication 成功回调获得的 resultJSON 字段。"
    )
    json_signature: str = Field(
        description="通过wx.startSoterAuthentication 成功回调获得的 resultJSONSignature 字段。"
    )
