from typing import Literal, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class FindParams(BaseRequest):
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
    plate_number: str = Field(max_length=32, description="车牌号")
    plate_color: str = Field(description="车牌颜色")
    service_open_time: Optional[str] = Field(
        None, max_length=32, description="车牌服务开通时间"
    )
    open_id: str = Field(alias="openid", max_length=32, description="用户标识")
    service_state: str = Field(max_length=32, description="车牌服务开通状态")
