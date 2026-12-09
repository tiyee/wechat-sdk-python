from typing import List, Optional, Union

from pydantic import AliasChoices, Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse
from ..._shared import WaybillTemplateInfo


class SenderFields(RequestFields, total=False):
    name: Optional[str]
    mobile: Optional[str]
    province: Optional[str]
    city: Optional[str]
    county: Optional[str]
    street: Optional[str]
    address: Optional[str]


class ReceiverFields(RequestFields, total=False):
    name: Optional[str]
    mobile: Optional[str]
    province: Optional[str]
    city: Optional[str]
    county: Optional[str]
    street: Optional[str]
    address: Optional[str]


class GoodsListFields(RequestFields, total=False):
    good_name: Optional[str]
    good_count: Optional[JSONNumber]
    product_id: Optional[JSONNumber]
    sku_id: Optional[JSONNumber]


class EcOrderListFields(RequestFields, total=False):
    ec_order_id: Optional[JSONNumber]
    goods_list: Optional[list[GoodsListFields]]
    ewaybill_order_code: Optional[str]
    ewaybill_order_appid: Optional[str]


class SnInfoFields(RequestFields, total=False):
    imei1: Optional[str]
    imei2: Optional[str]
    sn_code: Optional[str]


class EWaybillCreateOrderEcOrderListGoodsListFields(RequestFields, total=False):
    good_name: Optional[str]
    good_count: Optional[JSONNumber]
    product_id: Optional[JSONNumber]
    sku_id: Optional[JSONNumber]
    out_product_id: Optional[str]
    out_sku_id: Optional[str]
    out_goods_info: Optional[str]
    goods_ext: Optional[str]
    sn_info: Optional[SnInfoFields]


class EWaybillCreateOrderEcOrderListFields(RequestFields, total=False):
    ec_order_id: Optional[JSONNumber]
    goods_list: Optional[list[EWaybillCreateOrderEcOrderListGoodsListFields]]
    ewaybill_order_code: Optional[str]
    ewaybill_order_appid: Optional[str]


class ReturnAddressFields(RequestFields, total=False):
    name: Optional[str]
    mobile: Optional[str]
    province: Optional[str]
    city: Optional[str]
    county: Optional[str]
    street: Optional[str]
    address: Optional[str]


class OrderVasListFields(RequestFields, total=False):
    vas_type: Optional[str]
    vas_value: Optional[str]


class ExtInfoFields(RequestFields, total=False):
    temperature_range: Optional[JSONNumber]
    package_weight_g: Optional[JSONNumber]
    package_space_x: Optional[JSONNumber]
    package_space_y: Optional[JSONNumber]
    package_space_z: Optional[JSONNumber]
    package_volume_ccm: Optional[JSONNumber]


class SubpackageListFields(RequestFields, total=False):
    weight_g: Optional[JSONNumber]
    space_x: Optional[JSONNumber]
    space_y: Optional[JSONNumber]
    space_z: Optional[JSONNumber]
    package_no: Optional[str]


class DeliveryInfoFields(RequestFields, total=False):
    delivery_type: Optional[JSONNumber]
    collected_time_begin: Optional[JSONNumber]
    collected_time_end: Optional[JSONNumber]
    package_quantity: Optional[JSONNumber]
    subpackage_list: Optional[list[SubpackageListFields]]


class ReqListFields(RequestFields, total=False):
    ewaybill_order_id: Optional[str]
    delivery_id: Optional[str]
    waybill_id: Optional[str]
    re_print: Optional[JSONNumber]


class EWaybillGetTemplateConfigConfigCustomConfig(BaseResponse):
    width: Optional[JSONNumber] = Field(
        None, description="自定义区域宽度，（单位px, 10px = 1毫米）"
    )
    height: Optional[JSONNumber] = Field(
        None, description="自定义区域高度，（单位px, 10px = 1毫米）"
    )
    top: Optional[JSONNumber] = Field(
        None, description="自定义区域到顶部距离，（单位px, 10px = 1毫米）"
    )
    left: Optional[JSONNumber] = Field(
        None, description="自定义区域到左边距离，（单位px, 10px = 1毫米）"
    )


class EWaybillGetTemplateConfigConfig(BaseResponse):
    type: Optional[str] = Field(None, description='模板类型 默认填 "single"')
    desc: Optional[str] = Field(None, description='模板描述 默认填 "一联单标准模板"')
    width: Optional[JSONNumber] = Field(None, description="面单宽度，（单位毫米）")
    height: Optional[JSONNumber] = Field(None, description="面单高度，（单位毫米）")
    url: Optional[str] = Field(None, description="标准模板")
    custom_config: Optional[EWaybillGetTemplateConfigConfigCustomConfig] = Field(
        None, description="自定义模板配置"
    )


class EWaybillGetTemplateConfigResponse(BaseResponse):
    config: Optional[dict[str, dict[str, EWaybillGetTemplateConfigConfig]]] = Field(
        None,
        description="所有快递公司模板信息汇总，delivery_id为快递公司id，template_type为模版类型",
    )


class EWaybillCreateTemplateResponse(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="快递公司编码")
    template_id: Optional[str] = Field(None, description="模板编码")


class EWaybillGetTemplateTotalTemplateTemplateListOptions(BaseResponse):
    option_id: Optional[int] = Field(None, description="信息类型，填0-7")
    font_size: Optional[int] = Field(None, description="打印字号")
    is_bold: Optional[bool] = Field(None, description="字体是否加粗")
    is_open: Optional[bool] = Field(None, description="是否选用此信息")


class EWaybillGetTemplateTotalTemplateTemplateList(BaseResponse):
    template_id: Optional[str] = Field(None, description="模板id")
    template_name: Optional[str] = Field(
        None, description="模板名，同一快递公司下不可重复"
    )
    template_desc: Optional[str] = Field(
        None, description='模板描述 默认填 "一联单标准模板"'
    )
    template_type: Optional[str] = Field(None, description='模板类型 默认填 "single"')
    create_time: Optional[Union[int, str]] = Field(None, description="模板创建时间")
    update_time: Optional[Union[int, str]] = Field(None, description="模板更新时间")
    is_default: Optional[bool] = Field(None, description="是否为该快递公司默认模板")
    options: Optional[list[EWaybillGetTemplateTotalTemplateTemplateListOptions]] = (
        Field(None, description="模板信息选项，总数必须为8个，顺序按照数组序")
    )


class EWaybillGetTemplateTotalTemplate(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="某个快递公司模板信息汇总")
    default_template_id: Optional[str] = Field(
        None, description="该快递公司的默认模板id"
    )
    template_list: Optional[list[EWaybillGetTemplateTotalTemplateTemplateList]] = Field(
        None, description="模板信息列表"
    )


class EWaybillGetTemplateResponse(BaseResponse):
    total_template: Optional[list[EWaybillGetTemplateTotalTemplate]] = Field(
        None, description="所有快递公司模板信息汇总"
    )


class EWaybillGetTemplateByIdTemplateInfo(BaseResponse):
    template_id: Optional[str] = Field(None, description="模板id")
    template_name: Optional[str] = Field(
        None, description="模板名，同一快递公司下不可重复"
    )
    template_desc: Optional[str] = Field(
        None, description='模板描述 默认填 "一联单标准模板"'
    )
    template_type: Optional[str] = Field(None, description='模板类型 默认填 "single"')
    options: Optional[list[EWaybillGetTemplateTotalTemplateTemplateListOptions]] = (
        Field(None, description="模板信息选项，总数必须为8个，顺序按照数组序")
    )
    is_default: Optional[bool] = Field(None, description="是否为该快递公司默认模板")
    create_time: Optional[int] = Field(None, description="模板创建时间")
    update_time: Optional[int] = Field(None, description="模板更新时间")


class EWaybillGetTemplateByIdResponse(BaseResponse):
    template_info: Optional[EWaybillGetTemplateByIdTemplateInfo] = Field(
        None, description="模板信息"
    )


class EWaybillGetAcctAccountListSiteInfoAddress(BaseResponse):
    city_code: Optional[str] = Field(None, description="城市编码")
    city_name: Optional[str] = Field(None, description="城市名")
    country_code: Optional[str] = Field(None, description="国家编码")
    detail_address: Optional[str] = Field(None, description="详细地址")
    district_code: Optional[str] = Field(None, description="区县编码")
    district_name: Optional[str] = Field(None, description="区县名")
    province_code: Optional[str] = Field(None, description="省编码")
    province_name: Optional[str] = Field(None, description="省份名")
    street_code: Optional[str] = Field(None, description="街道编码")
    street_name: Optional[str] = Field(None, description="街道名")


class EWaybillGetAcctAccountListSiteInfoContact(BaseResponse):
    mobile: Optional[str] = Field(None, description="移动电话")
    name: Optional[str] = Field(None, description="名称")
    phone: Optional[str] = Field(None, description="电话")


class EWaybillGetAcctAccountListSiteInfo(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="快递公司编码")
    site_status: Optional[int] = Field(None, description="网点运营状态")
    site_code: Optional[str] = Field(None, description="网点编码")
    site_name: Optional[str] = Field(None, description="网点名字")
    address: Optional[EWaybillGetAcctAccountListSiteInfoAddress] = Field(
        None, description="地址信息"
    )
    contact: Optional[EWaybillGetAcctAccountListSiteInfoContact] = Field(
        None, description="联系信息"
    )
    site_full_name: Optional[str] = Field(
        None, alias="site_fullname", description="地址全名"
    )


class EWaybillGetAcctAccountListShare(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="快递公司id")
    site_code: Optional[str] = Field(None, description="网点编码")
    site_name: Optional[str] = Field(None, description="网点名字")
    acct_id: Optional[str] = Field(
        None, description="物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id"
    )
    nickname: Optional[str] = Field(None, description="发起共享方店铺名")
    share_id: Optional[str] = Field(None, description="共享id")
    shop_id: Optional[str] = Field(
        None, description="面单主体ID：每个商家分配的唯一shop_id"
    )
    monthly_card: Optional[str] = Field(None, description="直营型 月结账号")
    update_time: Optional[int] = Field(None, description="更新时间")


class EWaybillGetAcctAccountListSenderAddress(BaseResponse):
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区县")
    street: Optional[str] = Field(None, description="街道")
    address: Optional[str] = Field(None, description="详细地址")


class EWaybillGetAcctAccountList(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="快递公司id")
    acct_type: Optional[int] = Field(
        None, description="面单账号类型 0：普通账号 1：共享账号"
    )
    company_type: Optional[int] = Field(
        None, description="快递公司类型 1：加盟型 2：直营型"
    )
    shop_id: Optional[str] = Field(
        None, description="面单主体ID：每个商家分配的唯一shop_id"
    )
    acct_id: Optional[str] = Field(
        None, description="物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id"
    )
    status: Optional[int] = Field(None, description="面单账号状态")
    available: Optional[JSONNumber] = Field(
        None, description="可用库存，月结类型账号，忽略该字段"
    )
    allocated: Optional[int] = Field(None, description="充值的库存数量")
    recycled: Optional[JSONNumber] = Field(None, description="回收的面单库存量")
    cancel: Optional[JSONNumber] = Field(None, description="取消的面单库存量")
    monthly_card: Optional[str] = Field(
        None, description="月结账号，company_type 为直营型时有效"
    )
    site_info: Optional[EWaybillGetAcctAccountListSiteInfo] = Field(
        None, description="网点信息"
    )
    share: Optional[EWaybillGetAcctAccountListShare] = Field(
        None, description="共享账号发起方信息，acct_type 为共享账号时有效"
    )
    sender_address: Optional[EWaybillGetAcctAccountListSenderAddress] = Field(
        None, description="绑定的发货地址信息"
    )
    balance_ret_code: Optional[JSONNumber] = Field(
        None,
        alias="balance_retcode",
        description="查询库存的返回码，错误码取值参考接口错误码列表",
    )
    balance_ret_msg: Optional[str] = Field(
        None, alias="balance_retmsg", description="查询库存的返回信息"
    )
    delivery_msg: Optional[str] = Field(
        None, description="查询库存失败，快递公司返回的详情"
    )


class EWaybillGetAcctResponse(BaseResponse):
    total_num: Optional[int] = Field(None, ge=0, description="总条数")
    account_list: Optional[list[EWaybillGetAcctAccountList]] = Field(
        None, description="账号列表"
    )


class EWaybillGetDeliveryListList(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="快递公司编码")
    delivery_name: Optional[str] = Field(None, description="快递公司名称")


class EWaybillGetDeliveryListResponse(BaseResponse):
    shop_id: Optional[str] = Field(
        None, description="店铺id，全局唯一，一个店铺分配一个shop_id"
    )
    list: Optional[List[EWaybillGetDeliveryListList]] = Field(
        None, description="快递公司列表"
    )


class EWaybillPreCreateOrderResponse(BaseResponse):
    e_waybill_order_id: Optional[str] = Field(
        None,
        alias="ewaybill_order_id",
        description="电子面单订单id，用于取号接口请求参数",
    )


class EWaybillCreateOrderWaybillIdList(BaseResponse):
    waybill_id: Optional[str] = Field(None, description="快递单号")
    waybill_type: Optional[int] = Field(
        None, description="快递单号类型，1：母单号，2：子单号"
    )
    create_time: Optional[int] = Field(None, description="单号创建时间，秒级时间戳")
    print_info: Optional[str] = Field(None, description="打印信息")


class EWaybillCreateOrderOrderRiskInfoRiskEcOrderInfoGoodsList(BaseResponse):
    good_name: Optional[str] = Field(None, description="商品名")
    good_count: Optional[int] = Field(None, description="商品个数")
    product_id: Optional[int] = Field(None, description="商品product_id")
    sku_id: Optional[int] = Field(None, description="商品sku_id")
    out_product_id: Optional[str] = Field(None, description="商家自定义spu_id")
    out_sku_id: Optional[str] = Field(None, description="商家自定义sku_id")
    out_goods_info: Optional[str] = Field(
        None,
        description="商家自定义商品详情（如果不传平台的商品id的话，会展示该字段在面单商品区域）",
    )
    goods_ext: Optional[str] = Field(
        None, description="商家自定义的额外的商品信息，向快递公司透传,限制长度512"
    )


class EWaybillCreateOrderOrderRiskInfoRiskEcOrderInfo(BaseResponse):
    ec_order_id: Optional[int] = Field(None, description="订单id")
    goods_list: Optional[
        list[EWaybillCreateOrderOrderRiskInfoRiskEcOrderInfoGoodsList]
    ] = Field(None, description="订单商品信息")
    e_waybill_order_code: Optional[str] = Field(
        None, alias="ewaybill_order_code", description="电子面单跨店铺取号的订单密文"
    )
    e_waybill_order_app_id: Optional[str] = Field(
        None,
        alias="ewaybill_order_appid",
        validation_alias=AliasChoices("ewaybill_order_appid", "ewaybill_order_app_id"),
        description="跨店铺取号的订单所属店铺appid",
    )


class EWaybillCreateOrderOrderRiskInfo(BaseResponse):
    risk_ec_order_info: Optional[EWaybillCreateOrderOrderRiskInfoRiskEcOrderInfo] = (
        Field(None, description="疑似存在风险的订单目录")
    )
    risk_msg: Optional[str] = Field(None, description="风险信息内容")


class EWaybillCreateOrderConsolidationWaybillInfo(BaseResponse):
    b_segment_delivery_id: Optional[str] = Field(
        None, description="偏远中转集运B段运单的物流商id"
    )
    b_segment_e_waybill_order_id: Optional[str] = Field(
        None,
        alias="b_segment_ewaybill_order_id",
        description="偏远中转集运B段运单的电子面单id",
    )
    b_segment_waybill_id: Optional[str] = Field(
        None, description="偏远中转集运B段运单的运单号"
    )


class EWaybillCreateOrderResponse(BaseResponse):
    e_waybill_order_id: Optional[str] = Field(
        None, alias="ewaybill_order_id", description="电子面单订单id"
    )
    waybill_id: Optional[str] = Field(None, description="快递单号")
    delivery_error_msg: Optional[str] = Field(None, description="快递公司错误码")
    print_info: Optional[str] = Field(
        None,
        description="如果请求参数填了template_id，则返回打印报文信息，可以传给打印组件打印面单",
    )
    waybill_id_list: Optional[list[EWaybillCreateOrderWaybillIdList]] = Field(
        None, description="子母单号列表"
    )
    order_risk_info: Optional[list[EWaybillCreateOrderOrderRiskInfo]] = Field(
        None, description="商品订单存被判断疑似存在风险时返回"
    )
    consolidation_waybill_info: Optional[
        list[EWaybillCreateOrderConsolidationWaybillInfo]
    ] = Field(None, description="偏远中转集运的补充物流信息，包含B段运单信息")


class EWaybillAddSubOrderWaybillIdList(BaseResponse):
    waybill_id: Optional[str] = Field(None, description="快递单号")
    waybill_type: Optional[int] = Field(
        None, description="快递单号类型，1：母单号，2：子单号"
    )
    create_time: Optional[int] = Field(None, description="单号创建时间，秒级时间戳")


class EWaybillAddSubOrderResponse(BaseResponse):
    delivery_error_msg: Optional[str] = Field(None, description="快递公司错误码")
    waybill_id: Optional[str] = Field(None, description="快递单号")
    waybill_id_list: Optional[list[EWaybillAddSubOrderWaybillIdList]] = Field(
        None, description="子母单号列表"
    )
    print_info: Optional[str] = Field(
        None,
        description="如果请求参数填了template_id，则返回打印报文信息，可以传给打印组件打印面单",
    )
    e_waybill_order_id: Optional[str] = Field(
        None, alias="ewaybill_order_id", description="电子面单订单id"
    )


class EWaybillCancelOrderResponse(BaseResponse):
    delivery_error_msg: Optional[str] = Field(None, description="快递公司错误码")


class EWaybillGetOrderOrderInfoSender(BaseResponse):
    name: Optional[str] = Field(None, description="人名")
    mobile: Optional[str] = Field(None, description="联系电话")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区")
    street: Optional[str] = Field(None, description="街道")
    address: Optional[str] = Field(None, description="详细地址")


class EWaybillGetOrderOrderInfoReceiver(BaseResponse):
    name: Optional[str] = Field(None, description="人名")
    mobile: Optional[str] = Field(None, description="联系电话")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区")
    street: Optional[str] = Field(None, description="街道")
    address: Optional[str] = Field(None, description="详细地址")


class EWaybillGetOrderOrderInfoEcOrderListGoodsList(BaseResponse):
    good_name: Optional[str] = Field(None, description="商品名")
    good_count: Optional[int] = Field(None, description="商品个数")
    product_id: Optional[int] = Field(None, description="商品product_id")
    sku_id: Optional[int] = Field(None, description="商品sku_id")


class EWaybillGetOrderOrderInfoEcOrderList(BaseResponse):
    ec_order_id: Optional[int] = Field(None, description="订单id")
    goods_list: Optional[list[EWaybillGetOrderOrderInfoEcOrderListGoodsList]] = Field(
        None, description="订单商品信息"
    )


class EWaybillGetOrderOrderInfoPathInfo(BaseResponse):
    status: Optional[int] = Field(None, description="轨迹状态")
    desc: Optional[str] = Field(None, description="轨迹描述")
    update_time: Optional[int] = Field(None, description="更新时间")


class EWaybillGetOrderOrderInfoOrderVasList(BaseResponse):
    vas_type: Optional[str] = Field(
        None, description="增值服务类型，目前支持的增值服务"
    )
    vas_value: Optional[str] = Field(None, description="增值服务描述")
    vas_detail: Optional[str] = Field(
        None, description="增值服务值, 涉及金额单位一律为分"
    )


class EWaybillGetOrderOrderInfoExtInfo(BaseResponse):
    temperature_range: Optional[JSONNumber] = Field(
        None,
        description="温层信息，京东专用 0或不传则为月结账号的默认温层信息 1:普通/常温 5:鲜活 6:控温 7:冷藏 8:冷冻 9:深冷",
    )


class EWaybillGetOrderOrderInfoLogisticsServiceInfo(BaseResponse):
    service_name: Optional[str] = Field(
        None, description="服务名称：device_activation 设备激活（3C产品激活信息采集）"
    )


class EWaybillGetOrderOrderInfo(BaseResponse):
    e_waybill_order_id: Optional[str] = Field(
        None, alias="ewaybill_order_id", description="电子面单订单id，全局唯一id"
    )
    delivery_id: Optional[str] = Field(None, description="快递公司id")
    site_code: Optional[str] = Field(None, description="网点编码")
    e_waybill_acct_id: Optional[str] = Field(
        None,
        alias="ewaybill_acct_id",
        description="物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id",
    )
    sender: Optional[EWaybillGetOrderOrderInfoSender] = Field(
        None, description="寄件人"
    )
    receiver: Optional[EWaybillGetOrderOrderInfoReceiver] = Field(
        None, description="收件人"
    )
    ec_order_list: Optional[list[EWaybillGetOrderOrderInfoEcOrderList]] = Field(
        None, description="订单信息"
    )
    remark: Optional[str] = Field(None, description="备注")
    shop_id: Optional[str] = Field(
        None, description="面单主体ID：每个商家分配的唯一shop_id"
    )
    waybill_id: Optional[str] = Field(None, description="快递单号")
    status: Optional[int] = Field(None, description="状态，电子面单状态")
    path_info: Optional[list[EWaybillGetOrderOrderInfoPathInfo]] = Field(
        None, description="轨迹信息"
    )
    order_type: Optional[int] = Field(None, description="订单类型")
    monthly_card: Optional[str] = Field(None, description="月结账号")
    order_vas_list: Optional[list[EWaybillGetOrderOrderInfoOrderVasList]] = Field(
        None, description="保价等增值服务"
    )
    ext_info: Optional[EWaybillGetOrderOrderInfoExtInfo] = Field(
        None, description="温层等补充字段"
    )
    logistics_service_info: Optional[
        list[EWaybillGetOrderOrderInfoLogisticsServiceInfo]
    ] = Field(
        None, description="物流服务列表：3C产品激活信息采集（device_activation）等"
    )
    consolidation_waybill_info: Optional[
        EWaybillCreateOrderConsolidationWaybillInfo
    ] = Field(None, description="集运运单信息")


class EWaybillGetOrderResponse(BaseResponse):
    order_info: Optional[EWaybillGetOrderOrderInfo] = Field(
        None, description="电子面单列表"
    )


class GetPrintContentSupplierResponse(BaseResponse):
    print_info: Optional[str] = Field(
        None, description="电子面单打印报文，打单时传给打印机使用"
    )


class EWaybillBatchPrintOrderResponse(BaseResponse):
    succ_e_waybill_order_id: Optional[list[str]] = Field(
        None, alias="succ_ewaybill_order_id", description="成功的单号"
    )
    fail_e_waybill_order_id: Optional[list[str]] = Field(
        None, alias="fail_ewaybill_order_id", description="失败的单号"
    )


class GetServiceResultServiceListAttachList(BaseResponse):
    url: Optional[str] = Field(None, description="附件 URL")
    type: Optional[int] = Field(None, description="附件类型：1=激活核验图片")
    create_time: Optional[int] = Field(None, description="附件生成时间戳")


class GetServiceResultServiceList(BaseResponse):
    service_type: Optional[str] = Field(
        None, description="服务类型，如 device_activation（当面激活）"
    )
    service_name: Optional[str] = Field(None, description="服务中文名，如 当面激活")
    service_value: Optional[str] = Field(
        None, description="服务参数 JSON，含 SN/IMEI 等核验信息"
    )
    service_status: Optional[int] = Field(
        None, description="服务状态：0=未开始 1=已完成"
    )
    attach_list: Optional[list[GetServiceResultServiceListAttachList]] = Field(
        None, description="附件列表"
    )


class GetServiceResultResponse(BaseResponse):
    service_list: Optional[list[GetServiceResultServiceList]] = Field(
        None, description="服务列表，无增值服务时为空"
    )


class EWaybillCreateTemplateRequest(BaseRequest):
    delivery_id: str = Field(description="快递公司编码。")
    info: RequestObject[WaybillTemplateInfo] = Field(description="模板信息。")


class EWaybillDelTemplateRequest(BaseRequest):
    delivery_id: str = Field(description="快递公司编码。")
    template_id: str = Field(description="模板id。")


class EWaybillUpdateTemplateRequest(BaseRequest):
    delivery_id: str = Field(description="快递公司编码。")
    info: RequestObject[WaybillTemplateInfo] = Field(description="模板信息。")


class EWaybillGetTemplateRequest(BaseRequest):
    delivery_id: Optional[str] = Field(None, description="快递公司编码。")


class EWaybillGetTemplateByIdRequest(BaseRequest):
    delivery_id: str = Field(description="快递公司编码。")
    template_id: str = Field(description="模板id。")


class EWaybillGetAcctRequest(BaseRequest):
    delivery_id: Optional[str] = Field(None, description="快递公司编码。")
    need_balance: bool = Field(description="是否需要查询库存。")
    status: Optional[int] = Field(None, description="状态过滤。")
    offset: Optional[int] = Field(0, description="分页起始位置，默认0。")
    limit: int = Field(
        description="单次请求数量,当need_balance=true请注意设置合理的limit推荐值小于20，否则limit过大会导致接口超时无返回。"
    )
    acct_id: Optional[str] = Field(
        None, description="物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id。"
    )


class EWaybillGetDeliveryListRequest(BaseRequest):
    delivery_id: Optional[str] = Field(None, description="物流服务商标识。")
    status: Optional[int] = Field(None, description="状态过滤, 不填则全选。")


class EWaybillPreCreateOrderRequest(BaseRequest):
    delivery_id: str = Field(description="快递公司id。")
    site_code: Optional[str] = Field(None, description="网点编码。")
    e_waybill_acct_id: str = Field(
        alias="ewaybill_acct_id",
        description="物流账号客户编码：每绑定一个物流商网点/月结账号分配一个acct_id。",
    )
    sender: RequestObject[SenderFields] = Field(description="寄件人,传明文。")
    receiver: RequestObject[ReceiverFields] = Field(
        description="收件人,传小店订单内获取到的用户信息即可。"
    )
    ec_order_list: List[RequestObject[EcOrderListFields]] = Field(
        description="订单信息。"
    )
    remark: Optional[str] = Field(None, description="备注。")
    shop_id: str = Field(
        description="面单主体ID：每个供货商分配的唯一shop_id（从ewaybill_getacct接口获取）。"
    )


class EWaybillCreateOrderRequest(BaseRequest):
    e_waybill_order_id: str = Field(
        alias="ewaybill_order_id",
        description="电子面单订单id，全局唯一id（从预取号接口获取或者自定义）,注意该字段类型用String传递，但是数据内容要求是Uint64。",
    )
    delivery_id: str = Field(description="快递公司id，可通过获取快递公司列表查询。")
    site_code: Optional[str] = Field(None, description="网点编码。")
    e_waybill_acct_id: str = Field(
        alias="ewaybill_acct_id",
        description="物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id（从ewaybill_getacct接口获取）。",
    )
    sender: RequestObject[SenderFields] = Field(description="寄件人，传明文。")
    receiver: RequestObject[ReceiverFields] = Field(
        description="收件人,传小店订单内的用户收件人的信息文本即可。"
    )
    ec_order_list: List[RequestObject[EWaybillCreateOrderEcOrderListFields]] = Field(
        description="订单信息。"
    )
    remark: Optional[str] = Field(None, description="备注。")
    shop_id: str = Field(description="面单主体ID：每个商家分配的唯一shop_id。")
    return_address: Optional[RequestObject[ReturnAddressFields]] = Field(
        None, description="退货地址。"
    )
    template_id: Optional[str] = Field(
        None, description="如果需要获取打印报文，则填该字段。"
    )
    order_type: Optional[int] = Field(
        1, description="支持的类型，陆续更新中，枚举值默认为1，加盟型可以不填。"
    )
    order_vas_list: Optional[List[RequestObject[OrderVasListFields]]] = Field(
        None, description="保价等增值服务。"
    )
    ext_info: Optional[RequestObject[ExtInfoFields]] = Field(
        None, description="温层等补充字段。"
    )
    delivery_info: Optional[RequestObject[DeliveryInfoFields]] = Field(
        None, description="预约上门取件、子母件等发货信息字段。"
    )


class EWaybillAddSubOrderRequest(BaseRequest):
    e_waybill_order_id: int = Field(
        alias="ewaybill_order_id", description="电子面单订单号。"
    )
    waybill_id: str = Field(description="运单号。")
    delivery_id: str = Field(description="物流服务商标识。")
    add_package_quantity: int = Field(description="追加的包裹数量。")
    template_id: Optional[str] = Field(None, description="模板 ID。")
    shop_id: str = Field(description="店铺标识。")
    e_waybill_acct_id: str = Field(
        alias="ewaybill_acct_id", description="电子面单账号标识。"
    )
    subpackage_list: Optional[List[JSONObject]] = Field(
        None, description="子包裹信息列表。"
    )
    sub_order_ext_info: Optional[str] = Field(None, description="子订单扩展信息。")


class EWaybillCancelOrderRequest(BaseRequest):
    e_waybill_order_id: str = Field(
        alias="ewaybill_order_id", description="电子面单订单id，全局唯一id。"
    )
    delivery_id: str = Field(description="快递公司id。")
    waybill_id: str = Field(description="快递单号。")


class EWaybillGetOrderRequest(BaseRequest):
    e_waybill_order_id: str = Field(
        alias="ewaybill_order_id", description="电子面单订单id，全局唯一id。"
    )


class GetPrintContentSupplierRequest(BaseRequest):
    e_waybill_order_id: str = Field(
        alias="ewaybill_order_id", description="电子面单订单id，全局唯一id。"
    )
    template_id: str = Field(
        description="模板id, 如无需使用后台模板，可直接传递template_type做为默认模板， 如‘single’。"
    )
    sub_waybill_id: Optional[str] = Field(
        None, description="子单的物流单号，不传则返回整单的打印报文。"
    )


class EWaybillPrintOrderRequest(BaseRequest):
    e_waybill_order_id: str = Field(
        alias="ewaybill_order_id", description="电子面单订单id，全局唯一id。"
    )
    delivery_id: str = Field(description="快递公司id。")
    waybill_id: str = Field(description="快递单号。")
    re_print: int = Field(description="1 补打单成功 0 首次打单成功。")


class EWaybillBatchPrintOrderRequest(BaseRequest):
    req_list: List[RequestObject[ReqListFields]] = Field(description="订单信息。")


class GetServiceResultRequest(BaseRequest):
    waybill_id: str = Field(description="运单号。")
    delivery_id: Optional[str] = Field(
        None, description="快递公司 ID，配合运单号精确定位面单。"
    )


class EWaybillUpdateCollectionInfoRequest(BaseRequest):
    waybill_id: str = Field(description="快递单号。")
    delivery_id: Optional[str] = Field(None, description="快递公司ID。")
    order_id: int = Field(description="电子面单取号时关联的商品订单号（37单号）。")
    product_id: Optional[int] = Field(None, description="商品spu_id。")
    sku_id: Optional[int] = Field(None, description="商品sku_id。")
    sn_code: str = Field(description="设备SN码。")
    imei1_code: Optional[str] = Field(None, description="设备IMEI码。")
    imei2_code: Optional[str] = Field(None, description="设备IMEI码。")
