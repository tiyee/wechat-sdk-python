from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse
from .._request import V2Request


class GetOpenIdRequest(V2Request):
    auth_code: str = Field(min_length=1, description="付款码。")


class GetOpenIDResponse(BaseResponse):
    return_code: str = Field(description="返回状态码")
    return_msg: Optional[str] = Field(None, description="返回信息")
    app_id: str = Field(alias="appid", description="公众账号ID")
    mch_id: str = Field(description="商户号")
    nonce_str: str = Field(description="随机字符串")
    sign: str = Field(description="签名")
    result_code: str = Field(description="业务结果")
    err_code: Optional[str] = Field(None, description="错误代码")
    open_id: str = Field(alias="openid", description="用户标识")
