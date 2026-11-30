from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetInspectSubmitConfigParams(BaseRequest):
    order_id: Optional[str] = Field(None, description="订单id")


class GetInspectconfigInspectConfigDeliveryAddress(BaseResponse):
    contact_name: Optional[str] = Field(None, description="联系人")
    contact_phone: Optional[str] = Field(None, description="联系电话")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区")
    detail: Optional[str] = Field(None, description="详细地址")


class GetInspectconfigInspectConfigReturnAddress(BaseResponse):
    contact_name: Optional[str] = Field(None, description="联系人")
    contact_phone: Optional[str] = Field(None, description="联系电话")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区")
    detail: Optional[str] = Field(None, description="详细地址")


class GetInspectconfigInspectConfig(BaseResponse):
    warehouse_id: Optional[str] = Field(None, description="质检仓ID")
    delivery_address: Optional[GetInspectconfigInspectConfigDeliveryAddress] = Field(
        None, description="发货地址"
    )
    return_address: Optional[GetInspectconfigInspectConfigReturnAddress] = Field(
        None, description="退货地址"
    )
    warehouse_name: Optional[str] = Field(None, description="质检仓名称")
    warehouse_addr: Optional[str] = Field(None, description="质检仓地址")


class GetInspectconfigResponse(BaseResponse):
    inspect_config: Optional[GetInspectconfigInspectConfig] = Field(
        None, description="质检仓配置信息"
    )


class GetInspectsubmitconfigSubmitConfigDeliveryListDeliveryProductsInsureTypeList(
    BaseResponse
):
    id: Optional[str] = Field(None, description="保价类型id")
    name: Optional[str] = Field(None, description="保价名称")
    upper_limit_type: Optional[int] = Field(
        None, description="上限类型（1-有上限, 2-无上限）"
    )
    upper_limit_amount: Optional[int] = Field(None, description="上限金额（单位：分）")


class GetInspectsubmitconfigSubmitConfigDeliveryListDeliveryProducts(BaseResponse):
    id: Optional[int] = Field(None, description="快递公司产品id")
    name: Optional[str] = Field(None, description="快递公司产品名")
    enable_insure: Optional[JSONNumber] = Field(
        None, description="是否支持保价（1-支持"
    )
    insure_type_list: Optional[
        list[
            GetInspectsubmitconfigSubmitConfigDeliveryListDeliveryProductsInsureTypeList
        ]
    ] = Field(None, description="保价类型列表")


class GetInspectsubmitconfigSubmitConfigDeliveryList(BaseResponse):
    id: Optional[str] = Field(None, description="快递公司编码")
    name: Optional[str] = Field(None, description="快递公司名称")
    delivery_products: Optional[
        list[GetInspectsubmitconfigSubmitConfigDeliveryListDeliveryProducts]
    ] = Field(None, description="快递产品列表")


class GetInspectsubmitconfigSubmitConfigInspectOrgList(BaseResponse):
    id: Optional[str] = Field(None, description="质检机构id")
    name: Optional[str] = Field(None, description="质检机构名称")
    org_category: Optional[JSONNumber] = Field(
        None, description="质检机构类别：0-珠宝质检机构，1-沉香质检机构"
    )


class GetInspectsubmitconfigSubmitConfig(BaseResponse):
    delivery_list: Optional[list[GetInspectsubmitconfigSubmitConfigDeliveryList]] = (
        Field(None, description="快递公司列表")
    )
    inspect_org_list: Optional[
        list[GetInspectsubmitconfigSubmitConfigInspectOrgList]
    ] = Field(None, description="质检机构列表")
    charge_url: Optional[str] = Field(None, description="资费标准")


class GetInspectsubmitconfigResponse(BaseResponse):
    submit_config: Optional[GetInspectsubmitconfigSubmitConfig] = Field(
        None, description="送检配置模板信息"
    )


class PrintInspectCodeDataBoxDtoList(BaseResponse):
    boxId: Optional[JSONNumber] = Field(None, description="包装盒id")
    boxName: Optional[str] = Field(None, description="包装盒名称")
    boxNum: Optional[int] = Field(None, description="包装盒数量")


class PrintInspectCodeData(BaseResponse):
    backupDeliveryId: Optional[str] = Field(None, description="备用发货快递编码")
    backupDeliveryName: Optional[str] = Field(None, description="用发货快递名称")
    boxDTOList: Optional[list[PrintInspectCodeDataBoxDtoList]] = Field(
        None, description="包装盒列表"
    )
    channelAppId: Optional[str] = Field(None, description="视频号店铺appid")
    deliveryId: Optional[str] = Field(
        None, description="发货快递公司编码（同视频号小店电子面单支持快递公司编码）"
    )
    deliveryName: Optional[str] = Field(None, description="发货快递公司名称")
    embedGoodsMaterial: Optional[str] = Field(None, description="商品镶嵌材质")
    goodsDesc: Optional[str] = Field(None, description="商品描述")
    expressMerge: Optional[bool] = Field(
        None, description="是否合并发货，true：合并，false：不合并"
    )
    goodsMainMaterial: Optional[str] = Field(None, description="商品主材质")
    goodsName: Optional[str] = Field(None, description="商品名称")
    goodsNum: Optional[JSONNumber] = Field(None, ge=0, description="商品件数")
    goodsPartsMaterial: Optional[str] = Field(None, description="商品配件材质")
    inspectBaseId: Optional[str] = Field(None, description="质检仓id")
    inspectBaseName: Optional[str] = Field(None, description="质检仓名称")
    inspectCode: Optional[str] = Field(None, description="质检码")
    inspectOrgId: Optional[str] = Field(None, description="质检机构id")
    inspectOrgName: Optional[str] = Field(None, description="质检机构名称")
    inspectOrgShortName: Optional[str] = Field(None, description="质检机构名称简称")
    merchantName: Optional[str] = Field(None, description="商家名称")
    orderId: Optional[str] = Field(None, description="订单号")
    urgentOrder: Optional[bool] = Field(
        None, description="是否加急订单，true-加急，false-非加急"
    )
    printInfo: Optional[str] = Field(
        None, description="打印模板数据和模板html地址(base64)"
    )
    needLabel: Optional[bool] = Field(
        None, description="是否需要打标，true：需要打标，false：不需要打标"
    )


class PrintInspectCodeResponse(BaseResponse):
    data: Optional[PrintInspectCodeData] = Field(None, description="质检码详情")


class PrintInspectCodeRequest(BaseRequest):
    order_id: str = Field(description="订单id。")


class SubmitinspectinfoRequest(BaseRequest):
    order_id: str = Field(description="订单id。")
    inspect_info: JSONObject = Field(description="送检信息。")


class RegisterlogisticsRequest(BaseRequest):
    order_id_list: List[JSONValue] = Field(description="订单号列表。")
    logistics_info: JSONObject = Field(description="快递物流信息。")
