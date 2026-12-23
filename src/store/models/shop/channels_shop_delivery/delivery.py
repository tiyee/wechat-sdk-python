"""微信小店物流配送的数据模型."""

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
    """商品明细.

    Attributes:
        product_id: 商品 ID。
        sku_id: SKU 标识。
        product_cnt: 商品数量。
    """

    product_id: Optional[str]
    sku_id: Optional[str]
    product_cnt: Optional[JSONNumber]


class CoursePathFields(RequestFields, total=False):
    """课程入口路径.

    Attributes:
        type: 类型。
        wxa_appid: 小程序 AppID。
        wxa_path: 小程序页面路径。
    """

    type: Optional[JSONNumber]
    wxa_appid: Optional[str]
    wxa_path: Optional[str]


class CourseInfoFields(RequestFields, total=False):
    """课程详情.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
        course_path: 课程路径。
    """

    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    course_path: Optional[CoursePathFields]


class SnInfoFields(RequestFields, total=False):
    """商品序列号信息.

    Attributes:
        sn_code: 序列号编码。
        imei1: 第一设备识别码。
        imei2: 第二设备识别码。
    """

    sn_code: Optional[str]
    imei1: Optional[str]
    imei2: Optional[str]


class DeliveryListFields(RequestFields, total=False):
    """物流信息条目.

    Attributes:
        waybill_id: 运单号。
        delivery_id: 配送服务商 ID。
        product_infos: 商品详情列表。
        deliver_type: 发货方式，1:第三方快递发货，6:自建物流发货。
        course_info: 课程信息。
        sn_info: 序列号信息。
    """

    waybill_id: Optional[str]
    delivery_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]
    deliver_type: Optional[JSONNumber]
    course_info: Optional[CourseInfoFields]
    sn_info: Optional[SnInfoFields]


class DeliveryCompensationDeliveryListFields(RequestFields, total=False):
    """物流信息条目.

    Attributes:
        deliver_type: 发货方式，1:第三方快递发货，6:自建物流发货。
        waybill_id: 运单号。
        delivery_id: 配送服务商 ID。
        product_infos: 商品详情列表。
    """

    deliver_type: Optional[JSONNumber]
    waybill_id: Optional[str]
    delivery_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class GetDeliveryCompanyListNewCompanyList(BaseResponse):
    """快递公司条目.

    Attributes:
        delivery_id: 快递公司ID。
        delivery_name: 快递公司名称。
    """

    delivery_id: Optional[str] = Field(None, description="快递公司ID")
    delivery_name: Optional[str] = Field(None, description="快递公司名称")


class GetDeliveryCompanyListNewResponse(BaseResponse):
    """获取快递公司列表的响应数据.

    Attributes:
        company_list: 快递公司列表。
    """

    company_list: Optional[list[GetDeliveryCompanyListNewCompanyList]] = Field(
        None, description="快递公司列表"
    )


class SendDeliveryRequest(BaseRequest):
    """订单发货的请求参数.

    Attributes:
        order_id: 订单id。
        delivery_list: 物流信息。
    """

    order_id: int = Field(description="订单id。")
    delivery_list: List[RequestObject[DeliveryListFields]] = Field(
        description="物流信息。"
    )


class DeliveryCompensationRequest(BaseRequest):
    """订单补发货的请求参数.

    Attributes:
        order_id: 订单id。
        delivery_list: 物流信息。
        reason: 补发原因。
    """

    order_id: int = Field(description="订单id。")
    delivery_list: List[RequestObject[DeliveryCompensationDeliveryListFields]] = Field(
        description="物流信息。"
    )
    reason: int = Field(description="补发原因。")


class GetDeliveryCompanyListNewRequest(BaseRequest):
    """获取快递公司列表的请求参数.

    Attributes:
        e_waybill_only: 是否仅返回支持电子面单功能的快递公司。协议字段为 ewaybill_only。
    """

    e_waybill_only: bool = Field(
        alias="ewaybill_only", description="是否仅返回支持电子面单功能的快递公司。"
    )
