from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject


class CreateActivityResponse(BaseResponse):
    activity_id: str = Field(max_length=20, description="活动id")
    create_time: str = Field(max_length=32, description="创建时间")


class CreateActivityRequest(BaseRequest):
    activity_base_info: JSONObject = Field(description="活动基本信息。")
    award_send_rule: JSONObject = Field(description="活动奖品发放规则。")
    advanced_setting: Optional[JSONObject] = Field(None, description="活动高级设置。")
