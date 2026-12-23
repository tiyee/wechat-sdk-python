"""微信支付 V2 人脸核验的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse
from ._request import V2Request


class GetWxPayFaceAuthInfoRequest(V2Request):
    """获取常规刷脸终端调用凭证的请求参数.

    Attributes:
        store_id: 门店编号。
        store_name: 门店名称。
        device_id: 终端设备标识。
        raw_data: 刷脸终端 SDK 返回的初始化数据。协议字段为 rawdata。
    """

    store_id: str = Field(min_length=1, description="门店编号。")
    store_name: str = Field(min_length=1, description="门店名称。")
    device_id: str = Field(min_length=1, description="终端设备标识。")
    raw_data: str = Field(
        alias="rawdata", min_length=1, description="刷脸终端 SDK 返回的初始化数据。"
    )


class GetWxPayFaceAuthInfoResponse(BaseResponse):
    """获取常规刷脸终端调用凭证的响应数据.

    Attributes:
        return_code: 返回状态码。
        return_msg: 返回状态说明。
        auth_info: 授权信息。协议字段为 authinfo。
        expires_in: XML 解码保留文本；该值表示凭证的有效秒数。
        nonce_str: 随机字符串。
        sign: 签名。
        app_id: 微信应用的 AppID。协议字段为 appid。
        mch_id: 微信支付商户号。
        sub_app_id: 子商户应用的 AppID。协议字段为 sub_appid。
        sub_mch_id: 子商户号。
    """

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
