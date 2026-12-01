from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetDeliveryCompanyListNewCompanyList(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="快递公司ID")
    delivery_name: Optional[str] = Field(None, description="快递公司名称")


class GetDeliveryCompanyListNewResponse(BaseResponse):
    company_list: Optional[list[GetDeliveryCompanyListNewCompanyList]] = Field(
        None, description="快递公司列表"
    )


class SendDeliveryRequest(BaseRequest):
    order_id: int = Field(description="订单id。")
    delivery_list: List[JSONObject] = Field(description="物流信息。")


class DeliveryCompensationRequest(BaseRequest):
    order_id: int = Field(description="订单id。")
    delivery_list: List[JSONObject] = Field(description="物流信息。")
    reason: int = Field(description="补发原因。")


class GetDeliveryCompanyListNewRequest(BaseRequest):
    e_waybill_only: bool = Field(
        alias="ewaybill_only", description="是否仅返回支持电子面单功能的快递公司。"
    )
