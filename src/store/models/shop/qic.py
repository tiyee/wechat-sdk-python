"""微信小店质检仓的数据模型."""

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
    """送检信息.

    Attributes:
        delivery_id: 配送服务商 ID。
        backup_delivery_id: 备用发货快递公司编码。
        express_insure: 是否使用快递保价。
        express_insure_amount: 快递保价金额。
        express_merge: 是否合并快递。
        inspect_org_id: 检测机构 ID。
        refund_intercept: 售后拦截策略，0-发生售后即拦截；1-部分退款不拦截。
        inspect_org_name: 检测机构名称。
        warehouse_name: 仓库名称。
        warehouse_addr: 仓库地址。
        delivery_product_id: 配送产品 ID。
        delivery_insure_id: 保价服务 ID。
        backup_delivery_product_id: 备用物流产品 ID。
        backup_delivery_insure_id: 备用保价服务 ID。
        backup_express_insure: 是否为备用快递开启保价。
        backup_express_insure_amount: 备用快递保价金额。
        remark: 备注。
        agarwood_inspect_org_id: 沉香检测机构 ID。
        agarwood_inspect_org_name: 沉香检测机构名称。
    """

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
    """快递物流信息.

    Attributes:
        waybill_id: 运单号。
        delivery_id: 配送服务商 ID。
        delivery_name: 配送服务商名称。
        delivery_type: 配送类型。
    """

    waybill_id: Optional[str]
    delivery_id: Optional[str]
    delivery_name: Optional[str]
    delivery_type: Optional[JSONNumber]


class GetInspectSubmitConfigParams(BaseRequest):
    """查询送检配置模板信息的查询参数.

    Attributes:
        order_id: 订单id。
    """

    order_id: Optional[str] = Field(None, description="订单id")


class GetInspectConfigInspectConfigDeliveryAddress(BaseResponse):
    """发货地址的字段.

    Attributes:
        contact_name: 联系人。
        contact_phone: 联系电话。
        province: 省。
        city: 市。
        county: 区。
        detail: 详细地址。
    """

    contact_name: Optional[str] = Field(None, description="联系人")
    contact_phone: Optional[str] = Field(None, description="联系电话")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区")
    detail: Optional[str] = Field(None, description="详细地址")


class GetInspectConfigInspectConfigReturnAddress(BaseResponse):
    """退货地址的字段.

    Attributes:
        contact_name: 联系人。
        contact_phone: 联系电话。
        province: 省。
        city: 市。
        county: 区。
        detail: 详细地址。
    """

    contact_name: Optional[str] = Field(None, description="联系人")
    contact_phone: Optional[str] = Field(None, description="联系电话")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区")
    detail: Optional[str] = Field(None, description="详细地址")


class GetInspectConfigInspectConfig(BaseResponse):
    """质检仓配置信息.

    Attributes:
        warehouse_id: 质检仓ID。
        delivery_address: 发货地址。
        return_address: 退货地址。
        warehouse_name: 质检仓名称。
        warehouse_addr: 质检仓地址。
    """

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
    """查询质检仓配置的响应数据.

    Attributes:
        inspect_config: 质检仓配置信息。
    """

    inspect_config: Optional[GetInspectConfigInspectConfig] = Field(
        None, description="质检仓配置信息"
    )


class GetInspectSubmitConfigSubmitConfigDeliveryListDeliveryProductsInsureTypeList(
    BaseResponse
):
    """保价类型条目.

    Attributes:
        id: 保价类型id。
        name: 保价名称。
        upper_limit_type: 上限类型（1-有上限, 2-无上限）。
        upper_limit_amount: 上限金额（单位：分）。
    """

    id: Optional[str] = Field(None, description="保价类型id")
    name: Optional[str] = Field(None, description="保价名称")
    upper_limit_type: Optional[int] = Field(
        None, description="上限类型（1-有上限, 2-无上限）"
    )
    upper_limit_amount: Optional[int] = Field(None, description="上限金额（单位：分）")


class GetInspectSubmitConfigSubmitConfigDeliveryListDeliveryProducts(BaseResponse):
    """快递产品条目.

    Attributes:
        id: 快递公司产品id。
        name: 快递公司产品名。
        enable_insure: 是否支持保价（1-支持）。
        insure_type_list: 保价类型列表。
    """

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
    """快递公司条目.

    Attributes:
        id: 快递公司编码。
        name: 快递公司名称。
        delivery_products: 快递产品列表。
    """

    id: Optional[str] = Field(None, description="快递公司编码")
    name: Optional[str] = Field(None, description="快递公司名称")
    delivery_products: Optional[
        list[GetInspectSubmitConfigSubmitConfigDeliveryListDeliveryProducts]
    ] = Field(None, description="快递产品列表")


class GetInspectSubmitConfigSubmitConfigInspectOrgList(BaseResponse):
    """质检机构条目.

    Attributes:
        id: 质检机构id。
        name: 质检机构名称。
        org_category: 质检机构类别：0-珠宝质检机构，1-沉香质检机构。
    """

    id: Optional[str] = Field(None, description="质检机构id")
    name: Optional[str] = Field(None, description="质检机构名称")
    org_category: Optional[JSONNumber] = Field(
        None, description="质检机构类别：0-珠宝质检机构，1-沉香质检机构"
    )


class GetInspectSubmitConfigSubmitConfig(BaseResponse):
    """送检配置模板信息.

    Attributes:
        delivery_list: 快递公司列表。
        inspect_org_list: 质检机构列表。
        charge_url: 资费标准。
    """

    delivery_list: Optional[list[GetInspectSubmitConfigSubmitConfigDeliveryList]] = (
        Field(None, description="快递公司列表")
    )
    inspect_org_list: Optional[
        list[GetInspectSubmitConfigSubmitConfigInspectOrgList]
    ] = Field(None, description="质检机构列表")
    charge_url: Optional[str] = Field(None, description="资费标准")


class GetInspectSubmitConfigResponse(BaseResponse):
    """查询送检配置模板信息的响应数据.

    Attributes:
        submit_config: 送检配置模板信息。
    """

    submit_config: Optional[GetInspectSubmitConfigSubmitConfig] = Field(
        None, description="送检配置模板信息"
    )


class PrintInspectCodeDataBoxDtoList(BaseResponse):
    """包装盒条目.

    Attributes:
        box_id: 包装盒id。协议字段为 boxId。
        box_name: 包装盒名称。协议字段为 boxName。
        box_num: 包装盒数量。协议字段为 boxNum。
    """

    box_id: Optional[JSONNumber] = Field(None, alias="boxId", description="包装盒id")
    box_name: Optional[str] = Field(None, alias="boxName", description="包装盒名称")
    box_num: Optional[int] = Field(None, alias="boxNum", description="包装盒数量")


class PrintInspectCodeData(BaseResponse):
    """质检码详情.

    Attributes:
        backup_delivery_id: 备用发货快递编码。协议字段为 backupDeliveryId。
        backup_delivery_name: 用发货快递名称。协议字段为 backupDeliveryName。
        box_dto_list: 包装盒列表。协议字段为 boxDTOList。
        channel_app_id: 视频号店铺appid。协议字段为 channelAppId。
        delivery_id: 发货快递公司编码（同视频号小店电子面单支持快递公司编码）。协议字段为 deliveryId。
        delivery_name: 发货快递公司名称。协议字段为 deliveryName。
        embed_goods_material: 商品镶嵌材质。协议字段为 embedGoodsMaterial。
        goods_desc: 商品描述。协议字段为 goodsDesc。
        express_merge: 是否合并发货，true：合并，false：不合并。协议字段为 expressMerge。
        goods_main_material: 商品主材质。协议字段为 goodsMainMaterial。
        goods_name: 商品名称。协议字段为 goodsName。
        goods_num: 商品件数。协议字段为 goodsNum。
        goods_parts_material: 商品配件材质。协议字段为 goodsPartsMaterial。
        inspect_base_id: 质检仓id。协议字段为 inspectBaseId。
        inspect_base_name: 质检仓名称。协议字段为 inspectBaseName。
        inspect_code: 质检码。协议字段为 inspectCode。
        inspect_org_id: 质检机构id。协议字段为 inspectOrgId。
        inspect_org_name: 质检机构名称。协议字段为 inspectOrgName。
        inspect_org_short_name: 质检机构名称简称。协议字段为 inspectOrgShortName。
        merchant_name: 商家名称。协议字段为 merchantName。
        order_id: 订单号。协议字段为 orderId。
        urgent_order: 是否加急订单，true-加急，false-非加急。协议字段为 urgentOrder。
        print_info: 打印模板数据和模板html地址(base64)。协议字段为 printInfo。
        need_label: 是否需要打标，true：需要打标，false：不需要打标。协议字段为 needLabel。
    """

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
    """打印质检码的响应数据.

    Attributes:
        data: 质检码详情。
    """

    data: Optional[PrintInspectCodeData] = Field(None, description="质检码详情")


class PrintInspectCodeRequest(BaseRequest):
    """打印质检码的请求参数.

    Attributes:
        order_id: 订单id。
    """

    order_id: str = Field(description="订单id。")


class SubmitInspectInfoRequest(BaseRequest):
    """绑定送检信息的请求参数.

    Attributes:
        order_id: 订单id。
        inspect_info: 送检信息。
    """

    order_id: str = Field(description="订单id。")
    inspect_info: RequestObject[InspectInfoFields] = Field(description="送检信息。")


class RegisterLogisticsRequest(BaseRequest):
    """自寄快递送检的请求参数.

    Attributes:
        order_id_list: 订单号列表。
        logistics_info: 快递物流信息。
    """

    order_id_list: List[JSONValue] = Field(description="订单号列表。")
    logistics_info: RequestObject[LogisticsInfoFields] = Field(
        description="快递物流信息。"
    )
