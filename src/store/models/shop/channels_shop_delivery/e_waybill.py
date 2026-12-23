"""微信小店物流电子面单的数据模型."""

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
    """以明文提交的寄件人信息.

    Attributes:
        name: 名称。
        mobile: 手机号。
        province: 省份。
        city: 城市。
        county: 区县。
        street: 街道。
        address: 地址。
    """

    name: Optional[str]
    mobile: Optional[str]
    province: Optional[str]
    city: Optional[str]
    county: Optional[str]
    street: Optional[str]
    address: Optional[str]


class ReceiverFields(RequestFields, total=False):
    """取自小店订单的收件人信息.

    Attributes:
        name: 名称。
        mobile: 手机号。
        province: 省份。
        city: 城市。
        county: 区县。
        street: 街道。
        address: 地址。
    """

    name: Optional[str]
    mobile: Optional[str]
    province: Optional[str]
    city: Optional[str]
    county: Optional[str]
    street: Optional[str]
    address: Optional[str]


class GoodsListFields(RequestFields, total=False):
    """商品清单中的条目.

    Attributes:
        good_name: 商品名称。
        good_count: 商品数量。
        product_id: 商品 ID。
        sku_id: SKU 标识。
    """

    good_name: Optional[str]
    good_count: Optional[JSONNumber]
    product_id: Optional[JSONNumber]
    sku_id: Optional[JSONNumber]


class EcOrderListFields(RequestFields, total=False):
    """订单信息条目.

    Attributes:
        ec_order_id: 电商订单 ID。
        goods_list: 商品列表。
        ewaybill_order_code: 电子面单订单编码。
        ewaybill_order_appid: 电子面单订单应用 ID。
    """

    ec_order_id: Optional[JSONNumber]
    goods_list: Optional[list[GoodsListFields]]
    ewaybill_order_code: Optional[str]
    ewaybill_order_appid: Optional[str]


class SnInfoFields(RequestFields, total=False):
    """商品序列号信息.

    Attributes:
        imei1: 第一设备识别码。
        imei2: 第二设备识别码。
        sn_code: 序列号编码。
    """

    imei1: Optional[str]
    imei2: Optional[str]
    sn_code: Optional[str]


class EWaybillCreateOrderEcOrderListGoodsListFields(RequestFields, total=False):
    """电子面单订单的商品清单.

    Attributes:
        good_name: 商品名称。
        good_count: 商品数量。
        product_id: 商品 ID。
        sku_id: SKU 标识。
        out_product_id: 外部商品 ID。
        out_sku_id: 外部 SKU 标识。
        out_goods_info: 外部商品信息。
        goods_ext: 商品扩展信息。
        sn_info: 序列号信息。
    """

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
    """订单信息条目.

    Attributes:
        ec_order_id: 电商订单 ID。
        goods_list: 商品列表。
        ewaybill_order_code: 电子面单订单编码。
        ewaybill_order_appid: 电子面单订单应用 ID。
    """

    ec_order_id: Optional[JSONNumber]
    goods_list: Optional[list[EWaybillCreateOrderEcOrderListGoodsListFields]]
    ewaybill_order_code: Optional[str]
    ewaybill_order_appid: Optional[str]


class ReturnAddressFields(RequestFields, total=False):
    """退货地址的字段.

    Attributes:
        name: 名称。
        mobile: 手机号。
        province: 省份。
        city: 城市。
        county: 区县。
        street: 街道。
        address: 地址。
    """

    name: Optional[str]
    mobile: Optional[str]
    province: Optional[str]
    city: Optional[str]
    county: Optional[str]
    street: Optional[str]
    address: Optional[str]


class OrderVasListFields(RequestFields, total=False):
    """保价等增值服务条目.

    Attributes:
        vas_type: 增值服务类型。
        vas_value: 增值服务值。
    """

    vas_type: Optional[str]
    vas_value: Optional[str]


class ExtInfoFields(RequestFields, total=False):
    """温层等补充字段.

    Attributes:
        temperature_range: 温度范围。
        package_weight_g: 包裹重量，单位为克。
        package_space_x: 包裹长度。
        package_space_y: 包裹宽度。
        package_space_z: 包裹高度。
        package_volume_ccm: 包裹体积，单位为立方厘米。
    """

    temperature_range: Optional[JSONNumber]
    package_weight_g: Optional[JSONNumber]
    package_space_x: Optional[JSONNumber]
    package_space_y: Optional[JSONNumber]
    package_space_z: Optional[JSONNumber]
    package_volume_ccm: Optional[JSONNumber]


class SubpackageListFields(RequestFields, total=False):
    """子包裹详情.

    Attributes:
        weight_g: 重量，单位为克。
        space_x: 长度。
        space_y: 宽度。
        space_z: 高度。
        package_no: 包裹编号。
    """

    weight_g: Optional[JSONNumber]
    space_x: Optional[JSONNumber]
    space_y: Optional[JSONNumber]
    space_z: Optional[JSONNumber]
    package_no: Optional[str]


class DeliveryInfoFields(RequestFields, total=False):
    """预约上门取件的字段.

    Attributes:
        delivery_type: 配送类型。
        collected_time_begin: 预约上门开始时间，秒级时间戳，delivery_type=1 时必填。
        collected_time_end: 预约上门结束时间，秒级时间戳，delivery_type=1 时必填。
        package_quantity: 包裹数量。
        subpackage_list: 子包裹列表。
    """

    delivery_type: Optional[JSONNumber]
    collected_time_begin: Optional[JSONNumber]
    collected_time_end: Optional[JSONNumber]
    package_quantity: Optional[JSONNumber]
    subpackage_list: Optional[list[SubpackageListFields]]


class ReqListFields(RequestFields, total=False):
    """订单信息条目.

    Attributes:
        ewaybill_order_id: 电子面单订单 id，全局唯一 id。
        delivery_id: 配送服务商 ID。
        waybill_id: 运单号。
        re_print: 是否重新打印。
    """

    ewaybill_order_id: Optional[str]
    delivery_id: Optional[str]
    waybill_id: Optional[str]
    re_print: Optional[JSONNumber]


class EWaybillGetTemplateConfigConfigCustomConfig(BaseResponse):
    """自定义模板配置.

    Attributes:
        width: 自定义区域宽度，（单位px, 10px = 1毫米）。
        height: 自定义区域高度，（单位px, 10px = 1毫米）。
        top: 自定义区域到顶部距离，（单位px, 10px = 1毫米）。
        left: 自定义区域到左边距离，（单位px, 10px = 1毫米）。
    """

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
    """电子面单的模板配置.

    Attributes:
        type: 模板类型 默认填 "single"。
        desc: 模板描述 默认填 "一联单标准模板"。
        width: 面单宽度，（单位毫米）。
        height: 面单高度，（单位毫米）。
        url: 标准模板。
        custom_config: 自定义模板配置。
    """

    type: Optional[str] = Field(None, description='模板类型 默认填 "single"')
    desc: Optional[str] = Field(None, description='模板描述 默认填 "一联单标准模板"')
    width: Optional[JSONNumber] = Field(None, description="面单宽度，（单位毫米）")
    height: Optional[JSONNumber] = Field(None, description="面单高度，（单位毫米）")
    url: Optional[str] = Field(None, description="标准模板")
    custom_config: Optional[EWaybillGetTemplateConfigConfigCustomConfig] = Field(
        None, description="自定义模板配置"
    )


class EWaybillGetTemplateConfigResponse(BaseResponse):
    """获取面单标准模板的响应数据.

    Attributes:
        config: 所有快递公司模板信息汇总，delivery_id为快递公司id，template_type为模版类型。
    """

    config: Optional[dict[str, dict[str, EWaybillGetTemplateConfigConfig]]] = Field(
        None,
        description="所有快递公司模板信息汇总，delivery_id为快递公司id，template_type为模版类型",
    )


class EWaybillCreateTemplateResponse(BaseResponse):
    """新增面单模板的响应数据.

    Attributes:
        delivery_id: 快递公司编码。
        template_id: 模板编码。
    """

    delivery_id: Optional[str] = Field(None, description="快递公司编码")
    template_id: Optional[str] = Field(None, description="模板编码")


class EWaybillGetTemplateTotalTemplateTemplateListOptions(BaseResponse):
    """模板信息选项条目.

    Attributes:
        option_id: 信息类型，填0-7。
        font_size: 打印字号。
        is_bold: 字体是否加粗。
        is_open: 是否选用此信息。
    """

    option_id: Optional[int] = Field(None, description="信息类型，填0-7")
    font_size: Optional[int] = Field(None, description="打印字号")
    is_bold: Optional[bool] = Field(None, description="字体是否加粗")
    is_open: Optional[bool] = Field(None, description="是否选用此信息")


class EWaybillGetTemplateTotalTemplateTemplateList(BaseResponse):
    """模板信息条目.

    Attributes:
        template_id: 模板id。
        template_name: 模板名，同一快递公司下不可重复。
        template_desc: 模板描述 默认填 "一联单标准模板"。
        template_type: 模板类型 默认填 "single"。
        create_time: 模板创建时间。
        update_time: 模板更新时间。
        is_default: 是否为该快递公司默认模板。
        options: 模板信息选项，总数必须为8个，顺序按照数组序。
    """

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
    """所有快递公司模板信息汇总条目.

    Attributes:
        delivery_id: 某个快递公司模板信息汇总。
        default_template_id: 该快递公司的默认模板id。
        template_list: 模板信息列表。
    """

    delivery_id: Optional[str] = Field(None, description="某个快递公司模板信息汇总")
    default_template_id: Optional[str] = Field(
        None, description="该快递公司的默认模板id"
    )
    template_list: Optional[list[EWaybillGetTemplateTotalTemplateTemplateList]] = Field(
        None, description="模板信息列表"
    )


class EWaybillGetTemplateResponse(BaseResponse):
    """获取面单模板信息的响应数据.

    Attributes:
        total_template: 所有快递公司模板信息汇总。
    """

    total_template: Optional[list[EWaybillGetTemplateTotalTemplate]] = Field(
        None, description="所有快递公司模板信息汇总"
    )


class EWaybillGetTemplateByIdTemplateInfo(BaseResponse):
    """模板信息.

    Attributes:
        template_id: 模板id。
        template_name: 模板名，同一快递公司下不可重复。
        template_desc: 模板描述 默认填 "一联单标准模板"。
        template_type: 模板类型 默认填 "single"。
        options: 模板信息选项，总数必须为8个，顺序按照数组序。
        is_default: 是否为该快递公司默认模板。
        create_time: 模板创建时间。
        update_time: 模板更新时间。
    """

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
    """根据模板ID获取面单模板信息的响应数据.

    Attributes:
        template_info: 模板信息。
    """

    template_info: Optional[EWaybillGetTemplateByIdTemplateInfo] = Field(
        None, description="模板信息"
    )


class EWaybillGetAcctAccountListSiteInfoAddress(BaseResponse):
    """地址信息.

    Attributes:
        city_code: 城市编码。
        city_name: 城市名。
        country_code: 国家编码。
        detail_address: 详细地址。
        district_code: 区县编码。
        district_name: 区县名。
        province_code: 省编码。
        province_name: 省份名。
        street_code: 街道编码。
        street_name: 街道名。
    """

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
    """联系信息.

    Attributes:
        mobile: 移动电话。
        name: 名称。
        phone: 电话。
    """

    mobile: Optional[str] = Field(None, description="移动电话")
    name: Optional[str] = Field(None, description="名称")
    phone: Optional[str] = Field(None, description="电话")


class EWaybillGetAcctAccountListSiteInfo(BaseResponse):
    """网点信息.

    Attributes:
        delivery_id: 快递公司编码。
        site_status: 网点运营状态。
        site_code: 网点编码。
        site_name: 网点名字。
        address: 地址信息。
        contact: 联系信息。
        site_full_name: 地址全名。协议字段为 site_fullname。
    """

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
    """共享账号发起方信息.

    Attributes:
        delivery_id: 快递公司id。
        site_code: 网点编码。
        site_name: 网点名字。
        acct_id: 物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id。
        nickname: 发起共享方店铺名。
        share_id: 共享id。
        shop_id: 面单主体ID：每个商家分配的唯一shop_id。
        monthly_card: 直营型 月结账号。
        update_time: 更新时间。
    """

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
    """绑定的发货地址信息.

    Attributes:
        province: 省。
        city: 市。
        county: 区县。
        street: 街道。
        address: 详细地址。
    """

    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区县")
    street: Optional[str] = Field(None, description="街道")
    address: Optional[str] = Field(None, description="详细地址")


class EWaybillGetAcctAccountList(BaseResponse):
    """账号条目.

    Attributes:
        delivery_id: 快递公司id。
        acct_type: 面单账号类型 0：普通账号 1：共享账号。
        company_type: 快递公司类型 1：加盟型 2：直营型。
        shop_id: 面单主体ID：每个商家分配的唯一shop_id。
        acct_id: 物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id。
        status: 面单账号状态。
        available: 可用库存，月结类型账号，忽略该字段。
        allocated: 充值的库存数量。
        recycled: 回收的面单库存量。
        cancel: 取消的面单库存量。
        monthly_card: 月结账号，company_type 为直营型时有效。
        site_info: 网点信息。
        share: 共享账号发起方信息，acct_type 为共享账号时有效。
        sender_address: 绑定的发货地址信息。
        balance_ret_code: 查询库存的返回码，错误码取值参考接口错误码列表。协议字段为 balance_retcode。
        balance_ret_msg: 查询库存的返回信息。协议字段为 balance_retmsg。
        delivery_msg: 查询库存失败，快递公司返回的详情。
    """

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
    """查询开通的电子面单网点/账号信息的响应数据.

    Attributes:
        total_num: 总条数。
        account_list: 账号列表。
    """

    total_num: Optional[int] = Field(None, ge=0, description="总条数")
    account_list: Optional[list[EWaybillGetAcctAccountList]] = Field(
        None, description="账号列表"
    )


class EWaybillGetDeliveryListList(BaseResponse):
    """快递公司条目.

    Attributes:
        delivery_id: 快递公司编码。
        delivery_name: 快递公司名称。
    """

    delivery_id: Optional[str] = Field(None, description="快递公司编码")
    delivery_name: Optional[str] = Field(None, description="快递公司名称")


class EWaybillGetDeliveryListResponse(BaseResponse):
    """查询开通的快递公司列表的响应数据.

    Attributes:
        shop_id: 店铺id，全局唯一，一个店铺分配一个shop_id。
        list: 快递公司列表。
    """

    shop_id: Optional[str] = Field(
        None, description="店铺id，全局唯一，一个店铺分配一个shop_id"
    )
    list: Optional[List[EWaybillGetDeliveryListList]] = Field(
        None, description="快递公司列表"
    )


class EWaybillPreCreateOrderResponse(BaseResponse):
    """为电子面单预取号的响应数据.

    Attributes:
        e_waybill_order_id: 电子面单订单id，用于取号接口请求参数。协议字段为 ewaybill_order_id。
    """

    e_waybill_order_id: Optional[str] = Field(
        None,
        alias="ewaybill_order_id",
        description="电子面单订单id，用于取号接口请求参数",
    )


class EWaybillCreateOrderWaybillIdList(BaseResponse):
    """子母单号条目.

    Attributes:
        waybill_id: 快递单号。
        waybill_type: 快递单号类型，1：母单号，2：子单号。
        create_time: 单号创建时间，秒级时间戳。
        print_info: 打印信息。
    """

    waybill_id: Optional[str] = Field(None, description="快递单号")
    waybill_type: Optional[int] = Field(
        None, description="快递单号类型，1：母单号，2：子单号"
    )
    create_time: Optional[int] = Field(None, description="单号创建时间，秒级时间戳")
    print_info: Optional[str] = Field(None, description="打印信息")


class EWaybillCreateOrderOrderRiskInfoRiskEcOrderInfoGoodsList(BaseResponse):
    """订单商品信息条目.

    Attributes:
        good_name: 商品名。
        good_count: 商品个数。
        product_id: 商品product_id。
        sku_id: 商品sku_id。
        out_product_id: 商家自定义spu_id。
        out_sku_id: 商家自定义sku_id。
        out_goods_info: 商家自定义商品详情（如果不传平台的商品id的话，会展示该字段在面单商品区域）。
        goods_ext: 商家自定义的额外的商品信息，向快递公司透传,限制长度512。
    """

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
    """疑似存在风险的订单目录的字段.

    Attributes:
        ec_order_id: 订单id。
        goods_list: 订单商品信息。
        e_waybill_order_code: 电子面单跨店铺取号的订单密文。协议字段为 ewaybill_order_code。
        e_waybill_order_app_id: 跨店铺取号的订单所属店铺appid。协议字段为 ewaybill_order_appid。
    """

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
    """电子面单关联订单的风险提示.

    Attributes:
        risk_ec_order_info: 疑似存在风险的订单目录。
        risk_msg: 风险信息内容。
    """

    risk_ec_order_info: Optional[EWaybillCreateOrderOrderRiskInfoRiskEcOrderInfo] = (
        Field(None, description="疑似存在风险的订单目录")
    )
    risk_msg: Optional[str] = Field(None, description="风险信息内容")


class EWaybillCreateOrderConsolidationWaybillInfo(BaseResponse):
    """偏远中转集运的补充物流信息条目.

    Attributes:
        b_segment_delivery_id: 偏远中转集运B段运单的物流商id。
        b_segment_e_waybill_order_id: 偏远中转集运B段运单的电子面单id。协议字段为 b_segment_ewaybill_order_id。
        b_segment_waybill_id: 偏远中转集运B段运单的运单号。
    """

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
    """为电子面单申请运单号的响应数据.

    Attributes:
        e_waybill_order_id: 电子面单订单id。协议字段为 ewaybill_order_id。
        waybill_id: 快递单号。
        delivery_error_msg: 快递公司错误码。
        print_info: 如果请求参数填了template_id，则返回打印报文信息，可以传给打印组件打印面单。
        waybill_id_list: 子母单号列表。
        order_risk_info: 商品订单存被判断疑似存在风险时返回。
        consolidation_waybill_info: 偏远中转集运的补充物流信息，包含B段运单信息。
    """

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
    """子母单号条目.

    Attributes:
        waybill_id: 快递单号。
        waybill_type: 快递单号类型，1：母单号，2：子单号。
        create_time: 单号创建时间，秒级时间戳。
    """

    waybill_id: Optional[str] = Field(None, description="快递单号")
    waybill_type: Optional[int] = Field(
        None, description="快递单号类型，1：母单号，2：子单号"
    )
    create_time: Optional[int] = Field(None, description="单号创建时间，秒级时间戳")


class EWaybillAddSubOrderResponse(BaseResponse):
    """为已取号的电子面单追加子件的响应数据.

    Attributes:
        delivery_error_msg: 快递公司错误码。
        waybill_id: 快递单号。
        waybill_id_list: 子母单号列表。
        print_info: 如果请求参数填了template_id，则返回打印报文信息，可以传给打印组件打印面单。
        e_waybill_order_id: 电子面单订单id。协议字段为 ewaybill_order_id。
    """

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
    """取消电子面单订单的响应数据.

    Attributes:
        delivery_error_msg: 快递公司错误码。
    """

    delivery_error_msg: Optional[str] = Field(None, description="快递公司错误码")


class EWaybillGetOrderOrderInfoSender(BaseResponse):
    """寄件人的字段.

    Attributes:
        name: 人名。
        mobile: 联系电话。
        province: 省。
        city: 市。
        county: 区。
        street: 街道。
        address: 详细地址。
    """

    name: Optional[str] = Field(None, description="人名")
    mobile: Optional[str] = Field(None, description="联系电话")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区")
    street: Optional[str] = Field(None, description="街道")
    address: Optional[str] = Field(None, description="详细地址")


class EWaybillGetOrderOrderInfoReceiver(BaseResponse):
    """收件人的字段.

    Attributes:
        name: 人名。
        mobile: 联系电话。
        province: 省。
        city: 市。
        county: 区。
        street: 街道。
        address: 详细地址。
    """

    name: Optional[str] = Field(None, description="人名")
    mobile: Optional[str] = Field(None, description="联系电话")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    county: Optional[str] = Field(None, description="区")
    street: Optional[str] = Field(None, description="街道")
    address: Optional[str] = Field(None, description="详细地址")


class EWaybillGetOrderOrderInfoEcOrderListGoodsList(BaseResponse):
    """订单商品信息条目.

    Attributes:
        good_name: 商品名。
        good_count: 商品个数。
        product_id: 商品product_id。
        sku_id: 商品sku_id。
    """

    good_name: Optional[str] = Field(None, description="商品名")
    good_count: Optional[int] = Field(None, description="商品个数")
    product_id: Optional[int] = Field(None, description="商品product_id")
    sku_id: Optional[int] = Field(None, description="商品sku_id")


class EWaybillGetOrderOrderInfoEcOrderList(BaseResponse):
    """订单信息条目.

    Attributes:
        ec_order_id: 订单id。
        goods_list: 订单商品信息。
    """

    ec_order_id: Optional[int] = Field(None, description="订单id")
    goods_list: Optional[list[EWaybillGetOrderOrderInfoEcOrderListGoodsList]] = Field(
        None, description="订单商品信息"
    )


class EWaybillGetOrderOrderInfoPathInfo(BaseResponse):
    """轨迹信息条目.

    Attributes:
        status: 轨迹状态。
        desc: 轨迹描述。
        update_time: 更新时间。
    """

    status: Optional[int] = Field(None, description="轨迹状态")
    desc: Optional[str] = Field(None, description="轨迹描述")
    update_time: Optional[int] = Field(None, description="更新时间")


class EWaybillGetOrderOrderInfoOrderVasList(BaseResponse):
    """保价等增值服务条目.

    Attributes:
        vas_type: 增值服务类型，目前支持的增值服务。
        vas_value: 增值服务描述。
        vas_detail: 增值服务值, 涉及金额单位一律为分。
    """

    vas_type: Optional[str] = Field(
        None, description="增值服务类型，目前支持的增值服务"
    )
    vas_value: Optional[str] = Field(None, description="增值服务描述")
    vas_detail: Optional[str] = Field(
        None, description="增值服务值, 涉及金额单位一律为分"
    )


class EWaybillGetOrderOrderInfoExtInfo(BaseResponse):
    """温层等补充字段.

    Attributes:
        temperature_range: 温层信息，京东专用 0或不传则为月结账号的默认温层信息 1:普通/常温 5:鲜活 6:控温 7:冷藏 8:冷冻 9:深冷。
    """

    temperature_range: Optional[JSONNumber] = Field(
        None,
        description="温层信息，京东专用 0或不传则为月结账号的默认温层信息 1:普通/常温 5:鲜活 6:控温 7:冷藏 8:冷冻 9:深冷",
    )


class EWaybillGetOrderOrderInfoLogisticsServiceInfo(BaseResponse):
    """电子面单订单的物流服务信息.

    Attributes:
        service_name: 服务名称：device_activation 设备激活（3C产品激活信息采集）。
    """

    service_name: Optional[str] = Field(
        None, description="服务名称：device_activation 设备激活（3C产品激活信息采集）"
    )


class EWaybillGetOrderOrderInfo(BaseResponse):
    """电子面单列表的字段.

    Attributes:
        e_waybill_order_id: 电子面单订单id，全局唯一id。协议字段为 ewaybill_order_id。
        delivery_id: 快递公司id。
        site_code: 网点编码。
        e_waybill_acct_id: 物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id。协议字段为 ewaybill_acct_id。
        sender: 寄件人。
        receiver: 收件人。
        ec_order_list: 订单信息。
        remark: 备注。
        shop_id: 面单主体ID：每个商家分配的唯一shop_id。
        waybill_id: 快递单号。
        status: 状态，电子面单状态。
        path_info: 轨迹信息。
        order_type: 订单类型。
        monthly_card: 月结账号。
        order_vas_list: 保价等增值服务。
        ext_info: 温层等补充字段。
        logistics_service_info: 物流服务列表：3C产品激活信息采集（device_activation）等。
        consolidation_waybill_info: 集运运单信息。
    """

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
    """查询面单详情的响应数据.

    Attributes:
        order_info: 电子面单列表。
    """

    order_info: Optional[EWaybillGetOrderOrderInfo] = Field(
        None, description="电子面单列表"
    )


class GetPrintContentSupplierResponse(BaseResponse):
    """获取打印报文的响应数据.

    Attributes:
        print_info: 电子面单打印报文，打单时传给打印机使用。
    """

    print_info: Optional[str] = Field(
        None, description="电子面单打印报文，打单时传给打印机使用"
    )


class EWaybillBatchPrintOrderResponse(BaseResponse):
    """批量打印通知的响应数据.

    Attributes:
        succ_e_waybill_order_id: 成功的单号。协议字段为 succ_ewaybill_order_id。
        fail_e_waybill_order_id: 失败的单号。协议字段为 fail_ewaybill_order_id。
    """

    succ_e_waybill_order_id: Optional[list[str]] = Field(
        None, alias="succ_ewaybill_order_id", description="成功的单号"
    )
    fail_e_waybill_order_id: Optional[list[str]] = Field(
        None, alias="fail_ewaybill_order_id", description="失败的单号"
    )


class GetServiceResultServiceListAttachList(BaseResponse):
    """附件条目.

    Attributes:
        url: 附件 URL。
        type: 附件类型：1=激活核验图片。
        create_time: 附件生成时间戳。
    """

    url: Optional[str] = Field(None, description="附件 URL")
    type: Optional[int] = Field(None, description="附件类型：1=激活核验图片")
    create_time: Optional[int] = Field(None, description="附件生成时间戳")


class GetServiceResultServiceList(BaseResponse):
    """服务条目.

    Attributes:
        service_type: 服务类型，如 device_activation（当面激活）。
        service_name: 服务中文名，如 当面激活。
        service_value: 服务参数 JSON，含 SN/IMEI 等核验信息。
        service_status: 服务状态：0=未开始 1=已完成。
        attach_list: 附件列表。
    """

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
    """查询电子面单使用的物流服务的响应数据.

    Attributes:
        service_list: 服务列表，无增值服务时为空。
    """

    service_list: Optional[list[GetServiceResultServiceList]] = Field(
        None, description="服务列表，无增值服务时为空"
    )


class EWaybillCreateTemplateRequest(BaseRequest):
    """新增面单模板的请求参数.

    Attributes:
        delivery_id: 快递公司编码。
        info: 模板信息。
    """

    delivery_id: str = Field(description="快递公司编码。")
    info: RequestObject[WaybillTemplateInfo] = Field(description="模板信息。")


class EWaybillDelTemplateRequest(BaseRequest):
    """删除面单模版的请求参数.

    Attributes:
        delivery_id: 快递公司编码。
        template_id: 模板id。
    """

    delivery_id: str = Field(description="快递公司编码。")
    template_id: str = Field(description="模板id。")


class EWaybillUpdateTemplateRequest(BaseRequest):
    """更新面单模版的请求参数.

    Attributes:
        delivery_id: 快递公司编码。
        info: 模板信息。
    """

    delivery_id: str = Field(description="快递公司编码。")
    info: RequestObject[WaybillTemplateInfo] = Field(description="模板信息。")


class EWaybillGetTemplateRequest(BaseRequest):
    """获取面单模板信息的请求参数.

    Attributes:
        delivery_id: 快递公司编码。
    """

    delivery_id: Optional[str] = Field(None, description="快递公司编码。")


class EWaybillGetTemplateByIdRequest(BaseRequest):
    """根据模板ID获取面单模板信息的请求参数.

    Attributes:
        delivery_id: 快递公司编码。
        template_id: 模板id。
    """

    delivery_id: str = Field(description="快递公司编码。")
    template_id: str = Field(description="模板id。")


class EWaybillGetAcctRequest(BaseRequest):
    """查询开通的电子面单网点/账号信息的请求参数.

    Attributes:
        delivery_id: 快递公司编码。
        need_balance: 是否需要查询库存。
        status: 状态过滤。
        offset: 分页起始位置，默认0。
        limit: 单次请求数量,当need_balance=true请注意设置合理的limit推荐值小于20，否则limit过大会导致接口超时无返回。
        acct_id: 物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id。
    """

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
    """查询开通的快递公司列表的请求参数.

    Attributes:
        delivery_id: 物流服务商标识。
        status: 状态过滤, 不填则全选。
    """

    delivery_id: Optional[str] = Field(None, description="物流服务商标识。")
    status: Optional[int] = Field(None, description="状态过滤, 不填则全选。")


class EWaybillPreCreateOrderRequest(BaseRequest):
    """为电子面单预取号的请求参数.

    Attributes:
        delivery_id: 快递公司id。
        site_code: 网点编码。
        e_waybill_acct_id: 物流账号客户编码：每绑定一个物流商网点/月结账号分配一个acct_id。协议字段为 ewaybill_acct_id。
        sender: 寄件人,传明文。
        receiver: 收件人,传小店订单内获取到的用户信息即可。
        ec_order_list: 订单信息。
        remark: 备注。
        shop_id: 面单主体ID：每个供货商分配的唯一shop_id（从ewaybill_getacct接口获取）。
    """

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
    """为电子面单申请运单号的请求参数.

    Attributes:
        e_waybill_order_id: 电子面单订单id，全局唯一id（从预取号接口获取或者自定义）,注意该字段类型用String传递，但是数据内容要求是Uint64。协议字段为 ewaybill_order_id。
        delivery_id: 快递公司id，可通过获取快递公司列表查询。
        site_code: 网点编码。
        e_waybill_acct_id: 物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id（从ewaybill_getacct接口获取）。协议字段为 ewaybill_acct_id。
        sender: 寄件人，传明文。
        receiver: 收件人,传小店订单内的用户收件人的信息文本即可。
        ec_order_list: 订单信息。
        remark: 备注。
        shop_id: 面单主体ID：每个商家分配的唯一shop_id。
        return_address: 退货地址。
        template_id: 如果需要获取打印报文，则填该字段。
        order_type: 支持的类型，陆续更新中，枚举值默认为1，加盟型可以不填。
        order_vas_list: 保价等增值服务。
        ext_info: 温层等补充字段。
        delivery_info: 预约上门取件、子母件等发货信息字段。
    """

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
    """为已取号的电子面单追加子件的请求参数.

    Attributes:
        e_waybill_order_id: 电子面单订单号。协议字段为 ewaybill_order_id。
        waybill_id: 运单号。
        delivery_id: 物流服务商标识。
        add_package_quantity: 追加的包裹数量。
        template_id: 模板 ID。
        shop_id: 店铺标识。
        e_waybill_acct_id: 电子面单账号标识。协议字段为 ewaybill_acct_id。
        subpackage_list: 子包裹信息列表。
        sub_order_ext_info: 子订单扩展信息。
    """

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
    """取消电子面单订单的请求参数.

    Attributes:
        e_waybill_order_id: 电子面单订单id，全局唯一id。协议字段为 ewaybill_order_id。
        delivery_id: 快递公司id。
        waybill_id: 快递单号。
    """

    e_waybill_order_id: str = Field(
        alias="ewaybill_order_id", description="电子面单订单id，全局唯一id。"
    )
    delivery_id: str = Field(description="快递公司id。")
    waybill_id: str = Field(description="快递单号。")


class EWaybillGetOrderRequest(BaseRequest):
    """查询面单详情的请求参数.

    Attributes:
        e_waybill_order_id: 电子面单订单id，全局唯一id。协议字段为 ewaybill_order_id。
    """

    e_waybill_order_id: str = Field(
        alias="ewaybill_order_id", description="电子面单订单id，全局唯一id。"
    )


class GetPrintContentSupplierRequest(BaseRequest):
    """获取打印报文的请求参数.

    Attributes:
        e_waybill_order_id: 电子面单订单id，全局唯一id。协议字段为 ewaybill_order_id。
        template_id: 模板id, 如无需使用后台模板，可直接传递template_type做为默认模板， 如‘single’。
        sub_waybill_id: 子单的物流单号，不传则返回整单的打印报文。
    """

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
    """打印成功通知的请求参数.

    Attributes:
        e_waybill_order_id: 电子面单订单id，全局唯一id。协议字段为 ewaybill_order_id。
        delivery_id: 快递公司id。
        waybill_id: 快递单号。
        re_print: 1 补打单成功 0 首次打单成功。
    """

    e_waybill_order_id: str = Field(
        alias="ewaybill_order_id", description="电子面单订单id，全局唯一id。"
    )
    delivery_id: str = Field(description="快递公司id。")
    waybill_id: str = Field(description="快递单号。")
    re_print: int = Field(description="1 补打单成功 0 首次打单成功。")


class EWaybillBatchPrintOrderRequest(BaseRequest):
    """批量打印通知的请求参数.

    Attributes:
        req_list: 订单信息。
    """

    req_list: List[RequestObject[ReqListFields]] = Field(description="订单信息。")


class GetServiceResultRequest(BaseRequest):
    """查询电子面单使用的物流服务的请求参数.

    Attributes:
        waybill_id: 运单号。
        delivery_id: 快递公司 ID，配合运单号精确定位面单。
    """

    waybill_id: str = Field(description="运单号。")
    delivery_id: Optional[str] = Field(
        None, description="快递公司 ID，配合运单号精确定位面单。"
    )


class EWaybillUpdateCollectionInfoRequest(BaseRequest):
    """修改当面激活服务核验码的请求参数.

    Attributes:
        waybill_id: 快递单号。
        delivery_id: 快递公司ID。
        order_id: 电子面单取号时关联的商品订单号（37单号）。
        product_id: 商品spu_id。
        sku_id: 商品sku_id。
        sn_code: 设备SN码。
        imei1_code: 设备IMEI码。
        imei2_code: 设备IMEI码。
    """

    waybill_id: str = Field(description="快递单号。")
    delivery_id: Optional[str] = Field(None, description="快递公司ID。")
    order_id: int = Field(description="电子面单取号时关联的商品订单号（37单号）。")
    product_id: Optional[int] = Field(None, description="商品spu_id。")
    sku_id: Optional[int] = Field(None, description="商品sku_id。")
    sn_code: str = Field(description="设备SN码。")
    imei1_code: Optional[str] = Field(None, description="设备IMEI码。")
    imei2_code: Optional[str] = Field(None, description="设备IMEI码。")
