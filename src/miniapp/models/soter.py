from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class VerifySignatureResponse(BaseResponse):
    is_ok: Optional[bool] = Field(None, description="验证结果")


class VerifySignatureRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户 openid。")
    json_string: str = Field(
        description="通过 wx.startSoterAuthentication 成功回调获得的 resultJSON 字段。"
    )
    json_signature: str = Field(
        description="通过wx.startSoterAuthentication 成功回调获得的 resultJSONSignature 字段。"
    )
