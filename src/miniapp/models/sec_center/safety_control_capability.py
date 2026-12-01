from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetUserRiskRankResponse(BaseResponse):
    risk_rank: Optional[JSONNumber] = Field(
        None, description="用户风险等级，合法值为0,1,2,3,4，数字越大风险越高"
    )
    unoin_id: Optional[int] = Field(None, description="唯一请求标识，标记单次请求")


class GetUserRiskRankRequest(BaseRequest):
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    open_id: str = Field(alias="openid", description="用户的openid。")
    scene: int = Field(description="场景值，0:注册，1:营销作弊, 2:UGC。")
    mobile_no: Optional[str] = Field(None, description="用户手机号。")
    client_ip: str = Field(description="用户访问源ip。")
    email_address: Optional[str] = Field(None, description="用户邮箱地址。")
    extended_info: Optional[str] = Field(None, description="额外补充信息。")
    is_test: Optional[bool] = Field(False, description="默认值false。")
    bank_card_no: Optional[str] = Field(None, description="银行卡号。")
    cert_no: Optional[str] = Field(None, description="证件号码。")
