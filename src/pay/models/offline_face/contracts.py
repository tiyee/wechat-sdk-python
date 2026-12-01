from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject


class GetContractParams(BaseRequest):
    app_id: Optional[str] = Field(None, alias="appid", description="微信应用的 AppID")


class PresignResponse(BaseResponse):
    presign_token: str = Field(description="会话id")


class GetContractResponse(BaseResponse):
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
    business_name: str = Field(description="业务类型。")
    face_pay_user: JSONObject = Field(
        alias="facepay_user", description="刷脸用户信息。"
    )
    limit_bank_card: Optional[JSONObject] = Field(None, description="签约指定银行卡。")
    contract_mode: Optional[str] = Field(None, description="签约模式。")
