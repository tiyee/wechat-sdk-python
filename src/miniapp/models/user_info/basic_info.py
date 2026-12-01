from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetPaidUnionIdParams(BaseRequest):
    open_id: str = Field(alias="openid", min_length=1, description="支付用户唯一标识")
    transaction_id: Optional[str] = Field(None, description="微信支付订单号")
    mch_id: Optional[str] = Field(
        None, description="微信支付分配的商户号，和商户订单号配合使用"
    )
    out_trade_no: Optional[str] = Field(
        None, description="微信支付商户订单号，和商户号配合使用"
    )


class CheckEncryptedDataResponse(BaseResponse):
    vaild: Optional[bool] = Field(None, description="是否是合法的数据")
    create_time: Optional[int] = Field(None, description="加密数据生成的时间戳")


class GetPaidUnionIdResponse(BaseResponse):
    union_id: Optional[str] = Field(
        None, alias="unionid", description="用户唯一标识，调用成功后返回"
    )


class GetPluginOpenPidResponse(BaseResponse):
    open_pid: Optional[str] = Field(
        None, alias="openpid", description="插件用户的唯一标识"
    )


class CheckEncryptedDataRequest(BaseRequest):
    encrypted_msg_hash: str = Field(
        description="加密数据的sha256，通过Hex（Base16）编码后的字符串。"
    )


class GetPluginOpenPidRequest(BaseRequest):
    code: str = Field(
        description="通过 wx.pluginLogin 获得的插件用户标志凭证 code，有效时间为5分钟，一个 code 只能获取一次 openpid。"
    )
