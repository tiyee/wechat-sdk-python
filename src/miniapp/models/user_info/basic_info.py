"""小程序用户信息基础信息的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse


class GetPaidUnionIdParams(BaseRequest):
    """支付后获取Unionid的查询参数.

    Attributes:
        open_id: 支付用户唯一标识。协议字段为 openid。
        transaction_id: 微信支付订单号。
        mch_id: 微信支付分配的商户号，和商户订单号配合使用。
        out_trade_no: 微信支付商户订单号，和商户号配合使用。
    """

    open_id: str = Field(alias="openid", min_length=1, description="支付用户唯一标识")
    transaction_id: Optional[str] = Field(None, description="微信支付订单号")
    mch_id: Optional[str] = Field(
        None, description="微信支付分配的商户号，和商户订单号配合使用"
    )
    out_trade_no: Optional[str] = Field(
        None, description="微信支付商户订单号，和商户号配合使用"
    )


class CheckEncryptedDataResponse(BaseResponse):
    """检查加密信息的响应数据.

    Attributes:
        vaild: 是否是合法的数据。
        create_time: 加密数据生成的时间戳。
    """

    vaild: Optional[bool] = Field(None, description="是否是合法的数据")
    create_time: Optional[int] = Field(None, description="加密数据生成的时间戳")


class GetPaidUnionIdResponse(BaseResponse):
    """支付后获取Unionid的响应数据.

    Attributes:
        union_id: 用户唯一标识，调用成功后返回。协议字段为 unionid。
    """

    union_id: Optional[str] = Field(
        None, alias="unionid", description="用户唯一标识，调用成功后返回"
    )


class GetPluginOpenPidResponse(BaseResponse):
    """获取插件用户openpid的响应数据.

    Attributes:
        open_pid: 插件用户的唯一标识。协议字段为 openpid。
    """

    open_pid: Optional[str] = Field(
        None, alias="openpid", description="插件用户的唯一标识"
    )


class CheckEncryptedDataRequest(BaseRequest):
    """检查加密信息的请求参数.

    Attributes:
        encrypted_msg_hash: 加密数据的sha256，通过Hex（Base16）编码后的字符串。
    """

    encrypted_msg_hash: str = Field(
        description="加密数据的sha256，通过Hex（Base16）编码后的字符串。"
    )


class GetPluginOpenPidRequest(BaseRequest):
    """获取插件用户openpid的请求参数.

    Attributes:
        code: 通过 wx.pluginLogin 获得的插件用户标志凭证 code，有效时间为5分钟，一个 code 只能获取一次 openpid。
    """

    code: str = Field(
        description="通过 wx.pluginLogin 获得的插件用户标志凭证 code，有效时间为5分钟，一个 code 只能获取一次 openpid。"
    )
