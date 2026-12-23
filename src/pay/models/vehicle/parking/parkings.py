"""微信支付车主服务停车的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse


class CreateParkingResponse(BaseResponse):
    """创建停车入场的响应数据.

    Attributes:
        id: 停车入场ID。
        out_parking_no: 商户入场ID。
        plate_number: 车牌号。
        plate_color: 车牌颜色。
        start_time: 入场时间。
        parking_name: 停车场名称。
        free_duration: 免费时长，单位为秒。
        state: 停车入场状态。
        block_reason: 不可用状态描述。
    """

    id: str = Field(max_length=32, description="停车入场ID")
    out_parking_no: str = Field(max_length=64, description="商户入场ID")
    plate_number: str = Field(max_length=32, description="车牌号")
    plate_color: str = Field(description="车牌颜色")
    start_time: str = Field(max_length=32, description="入场时间")
    parking_name: str = Field(max_length=128, description="停车场名称")
    free_duration: int = Field(description="免费时长，单位为秒")
    state: str = Field(max_length=32, description="停车入场状态")
    block_reason: Optional[str] = Field(
        None, max_length=32, description="不可用状态描述"
    )


class CreateParkingRequest(BaseRequest):
    """创建停车入场的请求参数.

    Attributes:
        out_parking_no: 商户入场ID。
        plate_number: 车牌号。
        plate_color: 车牌颜色。
        notify_url: 回调通知URL。
        start_time: 入场时间。
        parking_name: 停车场名称。
        free_duration: 免费时长，单位为秒。
    """

    out_parking_no: str = Field(description="商户入场ID。")
    plate_number: str = Field(description="车牌号。")
    plate_color: str = Field(description="车牌颜色。")
    notify_url: str = Field(description="回调通知URL。")
    start_time: str = Field(description="入场时间。")
    parking_name: str = Field(description="停车场名称。")
    free_duration: int = Field(description="免费时长，单位为秒。")
