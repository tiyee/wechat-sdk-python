from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONObject,
    JSONValue,
)


class NativePrepayResponse(BaseResponse):
    code_url: str = Field(max_length=512, description="二维码链接")


class NativePrepayRequest(BaseRequest):
    combine_app_id: str = Field(alias="combine_appid", description="combine_appid")
    combine_out_trade_no: str = Field(description="合单商户订单号。")
    combine_mch_id: str = Field(alias="combine_mchid", description="combine_mchid")
    scene_info: Optional[JSONObject] = Field(None, description="场景信息。")
    sub_orders: List[JSONValue] = Field(description="商品单信息。")
    time_expire: Optional[str] = Field(None, description="支付结束时间。")
    notify_url: str = Field(description="商户回调地址。")
