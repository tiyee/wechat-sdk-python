from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class InspectInfoFields(RequestFields, total=False):
    delivery_id: Optional[str]
    backup_delivery_id: Optional[str]
    express_insure: Optional[bool]
    express_insure_amount: Optional[JSONNumber]
    express_merge: Optional[bool]
    inspect_org_id: Optional[str]
    refund_intercept: Optional[JSONNumber]
    inspect_org_name: Optional[str]
    warehouse_name: Optional[str]
    warehouse_addr: Optional[str]
    delivery_product_id: Optional[JSONNumber]
    delivery_insure_id: Optional[str]
    backup_delivery_product_id: Optional[JSONNumber]
    backup_delivery_insure_id: Optional[str]
    backup_express_insure: Optional[bool]
    backup_express_insure_amount: Optional[JSONNumber]
    remark: Optional[str]
    agarwood_inspect_org_id: Optional[str]
    agarwood_inspect_org_name: Optional[str]


class LogisticsInfoFields(RequestFields, total=False):
    waybill_id: Optional[str]
    delivery_id: Optional[str]
    delivery_name: Optional[str]
    delivery_type: Optional[JSONNumber]


class GetInspectSubmitConfigParams(BaseRequest):
    order_id: Optional[str] = Field(None, description="订单id")


class GetInspectConfigInspectConfigDeliveryAddress(BaseResponse):
    contact_name: Optional[str] = Field(None, description="联系人")
    contact_phone: Optional[str] = Field(None, description="联系电话")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区")
    detail: Optional[str] = Field(None, description="详细地址")


class GetInspectConfigInspectConfigReturnAddress(BaseResponse):
    contact_name: Optional[str] = Field(None, description="联系人")
    contact_phone: Optional[str] = Field(None, description="联系电话")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区")
    detail: Optional[str] = Field(None, description="详细地址")


class GetInspectConfigInspectConfig(BaseResponse):
    warehouse_id: Optional[str] = Field(None, description="质检仓ID")
    delivery_address: Optional[GetInspectConfigInspectConfigDeliveryAddress] = Field(
        None, description="发货地址"
    )
    return_address: Optional[GetInspectConfigInspectConfigReturnAddress] = Field(
        None, description="退货地址"
    )
    warehouse_name: Optional[str] = Field(None, description="质检仓名称")
    warehouse_addr: Optional[str] = Field(None, description="质检仓地址")


class GetInspectConfigResponse(BaseResponse):
    inspect_config: Optional[GetInspectConfigInspectConfig] = Field(
        None, description="质检仓配置信息"
    )


class GetInspectSubmitConfigSubmitConfigDeliveryListDeliveryProductsInsureTypeList(
    BaseResponse
):
    id: Optional[str] = Field(None, description="保价类型id")
    name: Optional[str] = Field(None, description="保价名称")
    upper_limit_type: Optional[int] = Field(
        None, description="上限类型（1-有上限, 2-无上限）"
    )
    upper_limit_amount: Optional[int] = Field(None, description="上限金额（单位：分）")


class GetInspectSubmitConfigSubmitConfigDeliveryListDeliveryProducts(BaseResponse):
    id: Optional[int] = Field(None, description="快递公司产品id")
    name: Optional[str] = Field(None, description="快递公司产品名")
    enable_insure: Optional[JSONNumber] = Field(
        None, description="是否支持保价（1-支持"
    )
    insure_type_list: Optional[
        list[
            GetInspectSubmitConfigSubmitConfigDeliveryListDeliveryProductsInsureTypeList
        ]
    ] = Field(None, description="保价类型列表")


class GetInspectSubmitConfigSubmitConfigDeliveryList(BaseResponse):
    id: Optional[str] = Field(None, description="快递公司编码")
    name: Optional[str] = Field(None, description="快递公司名称")
    delivery_products: Optional[
        list[GetInspectSubmitConfigSubmitConfigDeliveryListDeliveryProducts]
    ] = Field(None, description="快递产品列表")


class GetInspectSubmitConfigSubmitConfigInspectOrgList(BaseResponse):
    id: Optional[str] = Field(None, description="质检机构id")
    name: Optional[str] = Field(None, description="质检机构名称")
    org_category: Optional[JSONNumber] = Field(
        None, description="质检机构类别：0-珠宝质检机构，1-沉香质检机构"
    )


class GetInspectSubmitConfigSubmitConfig(BaseResponse):
    delivery_list: Optional[list[GetInspectSubmitConfigSubmitConfigDeliveryList]] = (
        Field(None, description="快递公司列表")
    )
    inspect_org_list: Optional[
        list[GetInspectSubmitConfigSubmitConfigInspectOrgList]
    ] = Field(None, description="质检机构列表")
    charge_url: Optional[str] = Field(None, description="资费标准")


class GetInspectSubmitConfigResponse(BaseResponse):
    submit_config: Optional[GetInspectSubmitConfigSubmitConfig] = Field(
        None, description="送检配置模板信息"
    )


class PrintInspectCodeDataBoxDtoList(BaseResponse):
    box_id: Optional[JSONNumber] = Field(None, alias="boxId", description="包装盒id")
    box_name: Optional[str] = Field(None, alias="boxName", description="包装盒名称")
    box_num: Optional[int] = Field(None, alias="boxNum", description="包装盒数量")


class PrintInspectCodeData(BaseResponse):
    backup_delivery_id: Optional[str] = Field(
        None, alias="backupDeliveryId", description="备用发货快递编码"
    )
    backup_delivery_name: Optional[str] = Field(
        None, alias="backupDeliveryName", description="用发货快递名称"
    )
    box_dto_list: Optional[list[PrintInspectCodeDataBoxDtoList]] = Field(
        None, alias="boxDTOList", description="包装盒列表"
    )
    channel_app_id: Optional[str] = Field(
        None, alias="channelAppId", description="视频号店铺appid"
    )
    delivery_id: Optional[str] = Field(
        None,
        alias="deliveryId",
        description="发货快递公司编码（同视频号小店电子面单支持快递公司编码）",
    )
    delivery_name: Optional[str] = Field(
        None, alias="deliveryName", description="发货快递公司名称"
    )
    embed_goods_material: Optional[str] = Field(
        None, alias="embedGoodsMaterial", description="商品镶嵌材质"
    )
    goods_desc: Optional[str] = Field(None, alias="goodsDesc", description="商品描述")
    express_merge: Optional[bool] = Field(
        None,
        alias="expressMerge",
        description="是否合并发货，true：合并，false：不合并",
    )
    goods_main_material: Optional[str] = Field(
        None, alias="goodsMainMaterial", description="商品主材质"
    )
    goods_name: Optional[str] = Field(None, alias="goodsName", description="商品名称")
    goods_num: Optional[JSONNumber] = Field(
        None, alias="goodsNum", ge=0, description="商品件数"
    )
    goods_parts_material: Optional[str] = Field(
        None, alias="goodsPartsMaterial", description="商品配件材质"
    )
    inspect_base_id: Optional[str] = Field(
        None, alias="inspectBaseId", description="质检仓id"
    )
    inspect_base_name: Optional[str] = Field(
        None, alias="inspectBaseName", description="质检仓名称"
    )
    inspect_code: Optional[str] = Field(None, alias="inspectCode", description="质检码")
    inspect_org_id: Optional[str] = Field(
        None, alias="inspectOrgId", description="质检机构id"
    )
    inspect_org_name: Optional[str] = Field(
        None, alias="inspectOrgName", description="质检机构名称"
    )
    inspect_org_short_name: Optional[str] = Field(
        None, alias="inspectOrgShortName", description="质检机构名称简称"
    )
    merchant_name: Optional[str] = Field(
        None, alias="merchantName", description="商家名称"
    )
    order_id: Optional[str] = Field(None, alias="orderId", description="订单号")
    urgent_order: Optional[bool] = Field(
        None, alias="urgentOrder", description="是否加急订单，true-加急，false-非加急"
    )
    print_info: Optional[str] = Field(
        None, alias="printInfo", description="打印模板数据和模板html地址(base64)"
    )
    need_label: Optional[bool] = Field(
        None,
        alias="needLabel",
        description="是否需要打标，true：需要打标，false：不需要打标",
    )


class PrintInspectCodeResponse(BaseResponse):
    data: Optional[PrintInspectCodeData] = Field(None, description="质检码详情")


class PrintInspectCodeRequest(BaseRequest):
    order_id: str = Field(description="订单id。")


class SubmitInspectInfoRequest(BaseRequest):
    order_id: str = Field(description="订单id。")
    inspect_info: RequestObject[InspectInfoFields] = Field(description="送检信息。")


class RegisterLogisticsRequest(BaseRequest):
    order_id_list: List[JSONValue] = Field(description="订单号列表。")
    logistics_info: RequestObject[LogisticsInfoFields] = Field(
        description="快递物流信息。"
    )
