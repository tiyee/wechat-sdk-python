from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CityserviceSendchannelmsgRequest(BaseRequest):
    status: int = Field(description="消息子状态(如：1501001-预约挂号成功通知)。")
    open_id: str = Field(description="用户openid(公众号/小程序)。")
    order_id: str = Field(description="业务方生成的唯一订单ID。")
    msg_id: str = Field(description="消息唯一标识(需保证同用户同order_id下唯一)。")
    app_id: str = Field(description="公众号appid(需开通就医助手)。")
    business_id: int = Field(description="固定值150。")
    business_info: Optional[JSONObject] = Field(
        None, description="业务字段(不同status对应不同结构)。"
    )
