"""微信支付线下刷脸签约的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONObject


class GetContractParams(BaseRequest):
    """查询校园刷脸签约状态的查询参数.

    Attributes:
        app_id: 微信应用的 AppID。协议字段为 appid。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="微信应用的 AppID")


class PresignResponse(BaseResponse):
    """申请校园刷脸预签约的响应数据.

    Attributes:
        presign_token: 会话id。
    """

    presign_token: str = Field(description="会话id")


class GetContractResponse(BaseResponse):
    """查询校园刷脸签约状态的响应数据.

    Attributes:
        contract_id: 签约ID。
        mch_id: 商户号。协议字段为 mchid。
        organization_id: 机构id。
        user_id: 用户id。
        open_id: 签约用户openid。
        contract_state: 签约状态。
        contract_signed_time: 签约时间。
        contract_terminated_time: 解约时间。
        contract_mode: 签约模式。
        contract_bank_card_from: 签约卡来源。
    """

    contract_id: str = Field(description="签约ID")
    mch_id: str = Field(alias="mchid", description="商户号")
    organization_id: str = Field(description="机构id")
    user_id: str = Field(description="用户id")
    open_id: Optional[str] = Field(None, alias="openid", description="签约用户openid")
    contract_state: str = Field(description="签约状态")
    contract_signed_time: str = Field(description="签约时间")
    contract_terminated_time: Optional[str] = Field(None, description="解约时间")
    contract_mode: str = Field(description="签约模式")
    contract_bank_card_from: str = Field(description="签约卡来源")


class PresignRequest(BaseRequest):
    """申请校园刷脸预签约的请求参数.

    Attributes:
        business_name: 业务类型。
        face_pay_user: 刷脸用户信息。协议字段为 facepay_user。
        limit_bank_card: 签约指定银行卡。
        contract_mode: 签约模式。
    """

    business_name: str = Field(description="业务类型。")
    face_pay_user: JSONObject = Field(
        alias="facepay_user", description="刷脸用户信息。"
    )
    limit_bank_card: Optional[JSONObject] = Field(None, description="签约指定银行卡。")
    contract_mode: Optional[str] = Field(None, description="签约模式。")
