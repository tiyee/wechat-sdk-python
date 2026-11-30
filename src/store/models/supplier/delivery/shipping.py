from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class DeliverySendRequest(BaseRequest):
    ds_order_id: Optional[str] = Field(None, description="代发单号。")
    supply_order_id: Optional[str] = Field(
        None, description="供货单号（与供货单号选传其一）。"
    )
    delivery_list: List[JSONObject] = Field(description="物流信息。")


class DeliveryUpdateRequest(BaseRequest):
    ds_order_id: Optional[str] = Field(None, description="代发单号。")
    supply_order_id: Optional[str] = Field(
        None, description="供货单号（与代发单号选传其一）。"
    )
    change_infos: List[JSONObject] = Field(description="物流修改信息。")
