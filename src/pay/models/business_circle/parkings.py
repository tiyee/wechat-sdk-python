"""微信支付智慧商圈停车的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest
from ....core.models import EmptyResponse as EmptyResponse


class SyncRequest(BaseRequest):
    """商圈会员停车状态同步的请求参数.

    Attributes:
        sub_mch_id: 子商户号。协议字段为 sub_mchid。
        brand_id: 品牌ID。协议字段为 brandid。
        app_id: 调用账号的 AppID。协议字段为 appid。
        open_id: 用户标识。协议字段为 openid。
        plate_number: 车牌号。
        state: 状态。
        time: 时间。
    """

    sub_mch_id: Optional[str] = Field(None, alias="sub_mchid", description="子商户号。")
    brand_id: int = Field(alias="brandid", description="品牌ID。")
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    open_id: str = Field(alias="openid", description="用户标识。")
    plate_number: str = Field(description="车牌号。")
    state: str = Field(description="状态。")
    time: str = Field(description="时间。")
