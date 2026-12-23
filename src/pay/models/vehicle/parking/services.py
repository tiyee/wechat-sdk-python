"""微信支付停车服务管理的数据模型."""

from typing import Literal, Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse


class FindParams(BaseRequest):
    """查询车牌服务开通信息的查询参数.

    Attributes:
        app_id: 公众账号ID。协议字段为 appid。
        plate_number: 车牌号。
        open_id: 用户标识。协议字段为 openid。
        plate_color: 车牌颜色。
    """

    app_id: str = Field(
        alias="appid", max_length=32, min_length=1, description="公众账号ID"
    )
    plate_number: str = Field(max_length=32, description="车牌号")
    open_id: str = Field(
        alias="openid", max_length=32, min_length=1, description="用户标识"
    )
    plate_color: Literal["BLUE", "GREEN", "YELLOW", "BLACK", "WHITE", "LIMEGREEN"] = (
        Field(description="车牌颜色")
    )


class FindResponse(BaseResponse):
    """查询车牌服务开通信息的响应数据.

    Attributes:
        plate_number: 车牌号。
        plate_color: 车牌颜色。
        service_open_time: 车牌服务开通时间。
        open_id: 用户标识。协议字段为 openid。
        service_state: 车牌服务开通状态。
    """

    plate_number: str = Field(max_length=32, description="车牌号")
    plate_color: str = Field(description="车牌颜色")
    service_open_time: Optional[str] = Field(
        None, max_length=32, description="车牌服务开通时间"
    )
    open_id: str = Field(alias="openid", max_length=32, description="用户标识")
    service_state: str = Field(max_length=32, description="车牌服务开通状态")
