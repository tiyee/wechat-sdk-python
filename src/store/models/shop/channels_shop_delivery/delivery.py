from typing import List, Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class ProductInfosFields(RequestFields, total=False):
    product_id: Optional[str]
    sku_id: Optional[str]
    product_cnt: Optional[JSONNumber]


class CoursePathFields(RequestFields, total=False):
    type: Optional[JSONNumber]
    wxa_appid: Optional[str]
    wxa_path: Optional[str]


class CourseInfoFields(RequestFields, total=False):
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    course_path: Optional[CoursePathFields]


class SnInfoFields(RequestFields, total=False):
    sn_code: Optional[str]
    imei1: Optional[str]
    imei2: Optional[str]


class DeliveryListFields(RequestFields, total=False):
    waybill_id: Optional[str]
    delivery_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]
    deliver_type: Optional[JSONNumber]
    course_info: Optional[CourseInfoFields]
    sn_info: Optional[SnInfoFields]


class DeliveryCompensationDeliveryListFields(RequestFields, total=False):
    deliver_type: Optional[JSONNumber]
    waybill_id: Optional[str]
    delivery_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class GetDeliveryCompanyListNewCompanyList(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="快递公司ID")
    delivery_name: Optional[str] = Field(None, description="快递公司名称")


class GetDeliveryCompanyListNewResponse(BaseResponse):
    company_list: Optional[list[GetDeliveryCompanyListNewCompanyList]] = Field(
        None, description="快递公司列表"
    )


class SendDeliveryRequest(BaseRequest):
    order_id: int = Field(description="订单id。")
    delivery_list: List[RequestObject[DeliveryListFields]] = Field(
        description="物流信息。"
    )


class DeliveryCompensationRequest(BaseRequest):
    order_id: int = Field(description="订单id。")
    delivery_list: List[RequestObject[DeliveryCompensationDeliveryListFields]] = Field(
        description="物流信息。"
    )
    reason: int = Field(description="补发原因。")


class GetDeliveryCompanyListNewRequest(BaseRequest):
    e_waybill_only: bool = Field(
        alias="ewaybill_only", description="是否仅返回支持电子面单功能的快递公司。"
    )
