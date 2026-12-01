from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetWxPayFaceAuthInfoResponse(BaseResponse):
    return_code: str = Field(description="返回状态码")
    return_msg: str = Field(description="返回状态说明")
    auth_info: str = Field(alias="authinfo", description="授权信息")
    expires_in: Optional[str] = Field(
        None, description="XML 解码保留文本；该值表示凭证的有效秒数。"
    )
    nonce_str: str = Field(description="随机字符串")
    sign: str = Field(description="签名")
    app_id: str = Field(alias="appid", description="微信应用的 AppID")
    mch_id: Optional[str] = Field(None, description="微信支付商户号")
    sub_app_id: Optional[str] = Field(
        None, alias="sub_appid", description="子商户应用的 AppID"
    )
    sub_mch_id: Optional[str] = Field(None, description="子商户号")
