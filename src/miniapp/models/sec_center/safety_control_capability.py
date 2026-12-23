"""小程序安全中心风控能力的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetUserRiskRankResponse(BaseResponse):
    """获取用户安全等级的响应数据.

    Attributes:
        risk_rank: 用户风险等级，合法值为0,1,2,3,4，数字越大风险越高。
        unoin_id: 唯一请求标识，标记单次请求。
    """

    risk_rank: Optional[JSONNumber] = Field(
        None, description="用户风险等级，合法值为0,1,2,3,4，数字越大风险越高"
    )
    unoin_id: Optional[int] = Field(None, description="唯一请求标识，标记单次请求")


class GetUserRiskRankRequest(BaseRequest):
    """获取用户安全等级的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        open_id: 用户的openid。
        scene: 场景值，0:注册，1:营销作弊, 2:UGC。
        mobile_no: 用户手机号。
        client_ip: 用户访问源ip。
        email_address: 用户邮箱地址。
        extended_info: 额外补充信息。
        is_test: 默认值false。
        bank_card_no: 银行卡号。
        cert_no: 证件号码。
    """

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
