from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest
from wechat_sdk.core.models import EmptyResponse as EmptyResponse


class NotifyRequest(BaseRequest):
    sub_mch_id: Optional[str] = Field(
        None, alias="sub_mchid", description="商圈商户ID。"
    )
    transaction_id: str = Field(description="微信订单号。")
    app_id: Optional[str] = Field(None, alias="appid", description="调用账号的 AppID")
    open_id: Optional[str] = Field(None, alias="openid", description="顾客OpenID。")
    earn_points: bool = Field(description="是否获得积分。")
    increased_points: int = Field(description="订单新增积分值。")
    points_update_time: str = Field(description="积分更新时间。")
    no_points_remarks: Optional[str] = Field(None, description="未获得积分的备注信息。")
    total_points: Optional[int] = Field(None, description="顾客积分总额。")
    shop_name: Optional[str] = Field(None, description="门店名称。")
    point_type: Optional[str] = Field(None, description="积分类型。")
    shop_number: Optional[str] = Field(None, description="门店编号。")
