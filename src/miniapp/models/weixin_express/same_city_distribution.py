"""小程序微信物流同城配送的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class ItemListFields(RequestFields, total=False):
    """列表条目的业务字段.

    Attributes:
        item_name: 条目名称。
        item_pic_url: 条目图片地址。
        count: 数量。
    """

    item_name: Optional[str]
    item_pic_url: Optional[str]
    count: Optional[JSONNumber]


class CargoFields(RequestFields, total=False):
    """商品信息.

    Attributes:
        cargo_name: 商品名称。
        cargo_weight: 货物重量。
        cargo_price: 货物价格。
        cargo_type: 货物类型。
        cargo_num: 商品数量。
        item_list: 条目列表。
    """

    cargo_name: Optional[str]
    cargo_weight: Optional[JSONNumber]
    cargo_price: Optional[JSONNumber]
    cargo_type: Optional[JSONNumber]
    cargo_num: Optional[JSONNumber]
    item_list: Optional[ItemListFields]


class AddressInfoFields(RequestFields, total=False):
    """门店地址信息.

    Attributes:
        province: 省/自治区/直辖市。
        city: 地级市。
        area: 县/县级市/区。
        street: 街道。
        house: 具体门牌号或详细地址。
        lat: 门店所在地纬度。
        lng: 门店所在地经度。
        phone: 门店联系电话。
    """

    province: Optional[str]
    city: Optional[str]
    area: Optional[str]
    street: Optional[str]
    house: Optional[str]
    lat: Optional[float]
    lng: Optional[float]
    phone: Optional[str]


class IntracityPreAddOrderCargoFields(RequestFields, total=False):
    """商品重量的字段.

    Attributes:
        cargo_name: 商品名称。
        cargo_weight: 货物重量。
        cargo_price: 货物价格。
        cargo_type: 货物类型。
        cargo_num: 商品数量。
    """

    cargo_name: Optional[str]
    cargo_weight: Optional[JSONNumber]
    cargo_price: Optional[JSONNumber]
    cargo_type: Optional[JSONNumber]
    cargo_num: Optional[JSONNumber]


class KeysFields(RequestFields, total=False):
    """门店编号的字段.

    Attributes:
        wx_store_id: 微信门店 ID。
        out_store_id: 外部门店 ID。
    """

    wx_store_id: Optional[str]
    out_store_id: Optional[str]


class ContentFields(RequestFields, total=False):
    """更新内容.

    Attributes:
        store_name: 门店名称。
        order_pattern: 运力偏好。
        service_trans_prefer: 服务交易偏好。
        address_info: 门店地址信息。
    """

    store_name: Optional[str]
    order_pattern: Optional[str]
    service_trans_prefer: Optional[str]
    address_info: Optional[AddressInfoFields]


class IntracityAddOrderResponse(BaseResponse):
    """创建配送单的响应数据.

    Attributes:
        wx_store_id: 微信门店编号。
        wx_order_id: 微信订单编号。
        store_order_id: 门店订单编号。
        service_trans_id: 配送运力。
        distance: 配送距离，单位：米。
        trans_order_id: 运力订单号。
        waybill_id: 运力配送单号，是否返回取决于运力。
        fee: 配送费，单位：分。
        fetch_code: 取货码。
        order_seq: 取货序号。
    """

    wx_store_id: Optional[str] = Field(None, description="微信门店编号")
    wx_order_id: Optional[str] = Field(None, description="微信订单编号")
    store_order_id: Optional[str] = Field(None, description="门店订单编号")
    service_trans_id: Optional[str] = Field(None, description="配送运力")
    distance: Optional[JSONNumber] = Field(None, description="配送距离，单位：米")
    trans_order_id: Optional[str] = Field(None, description="运力订单号")
    waybill_id: Optional[str] = Field(
        None, description="运力配送单号，是否返回取决于运力"
    )
    fee: Optional[int] = Field(None, description="配送费，单位：分")
    fetch_code: Optional[str] = Field(None, description="取货码")
    order_seq: Optional[str] = Field(None, description="取货序号")


class IntracityBalanceQueryBalanceDetailOrderList(BaseResponse):
    """充值订单详情条目.

    Attributes:
        pay_order_id: 充值订单号。协议字段为 payorder_id。
        charge_amt: 充值金额。
        unused_amt: 未使用的余额。
        begin_time: 充值生效时间，时间戳类型。
        end_time: 失效时间，时间戳类型，超过该时间，余额没有被消费完会退款。
    """

    pay_order_id: Optional[str] = Field(
        None, alias="payorder_id", description="充值订单号"
    )
    charge_amt: Optional[JSONNumber] = Field(None, description="充值金额")
    unused_amt: Optional[JSONNumber] = Field(None, description="未使用的余额")
    begin_time: Optional[int] = Field(None, description="充值生效时间，时间戳类型")
    end_time: Optional[int] = Field(
        None, description="失效时间，时间戳类型，超过该时间，余额没有被消费完会退款"
    )


class IntracityBalanceQueryBalanceDetail(BaseResponse):
    """余额详情条目.

    Attributes:
        balance: 余额。
        service_trans_id: 运力ID。
        service_trans_name: 运力名称。
        order_list: 充值订单详情。
    """

    balance: Optional[JSONNumber] = Field(None, description="余额")
    service_trans_id: Optional[str] = Field(None, description="运力ID")
    service_trans_name: Optional[str] = Field(None, description="运力名称")
    order_list: Optional[
        Union[
            IntracityBalanceQueryBalanceDetailOrderList,
            list[IntracityBalanceQueryBalanceDetailOrderList],
        ]
    ] = Field(None, description="充值订单详情")


class IntracityBalanceQueryResponse(BaseResponse):
    """门店余额查询的响应数据.

    Attributes:
        wx_store_id: 门店ID。
        app_id: 微信应用的 AppID。协议字段为 appid。
        all_balance: 总余额。
        balance_detail: 余额详情。
    """

    wx_store_id: Optional[str] = Field(None, description="门店ID")
    app_id: Optional[str] = Field(None, alias="appid", description="微信应用的 AppID")
    all_balance: Optional[JSONNumber] = Field(None, description="总余额")
    balance_detail: Optional[
        Union[
            IntracityBalanceQueryBalanceDetail, list[IntracityBalanceQueryBalanceDetail]
        ]
    ] = Field(None, description="余额详情")


class IntracityCancelOrderResponse(BaseResponse):
    """取消配送单的响应数据.

    Attributes:
        wx_store_id: 微信门店编号。
        wx_order_id: 微信订单号。
        store_order_id: 门店订单号。
        order_status: 订单状态，详情看其他说明订单状态列表。
        app_id: 小程序appid。
        deduct_fee: 违约金。协议字段为 deductfee。
    """

    wx_store_id: Optional[str] = Field(None, description="微信门店编号")
    wx_order_id: Optional[str] = Field(None, description="微信订单号")
    store_order_id: Optional[str] = Field(None, description="门店订单号")
    order_status: Optional[int] = Field(
        None, description="订单状态，详情看其他说明订单状态列表"
    )
    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid")
    deduct_fee: Optional[JSONNumber] = Field(
        None, alias="deductfee", description="违约金"
    )


class IntracityCreateStoreResponse(BaseResponse):
    """创建门店的响应数据.

    Attributes:
        wx_store_id: 微信门店编号，在请求成功时返回。
        app_id: 小程序appid，在请求成功时返回。
        out_store_id: 自定义门店ID，在请求成功时返回。
    """

    wx_store_id: Optional[str] = Field(
        None, description="微信门店编号，在请求成功时返回"
    )
    app_id: Optional[str] = Field(
        None, alias="appid", description="小程序appid，在请求成功时返回"
    )
    out_store_id: Optional[str] = Field(
        None, description="自定义门店ID，在请求成功时返回"
    )


class IntracityGetCitySupportListCityList(BaseResponse):
    """城市条目.

    Attributes:
        city_code: 城市行政区域编码。
        city_name: 城市名称。
    """

    city_code: Optional[int] = Field(None, description="城市行政区域编码")
    city_name: Optional[str] = Field(None, description="城市名称")


class IntracityGetCitySupportList(BaseResponse):
    """运力支持的城市信息条目.

    Attributes:
        service_trans_id: 运力ID。
        city_list: 城市列表。
    """

    service_trans_id: Optional[str] = Field(None, description="运力ID")
    city_list: Optional[list[IntracityGetCitySupportListCityList]] = Field(
        None, description="城市列表"
    )


class IntracityGetCityResponse(BaseResponse):
    """查询支持同城配送的城市的响应数据.

    Attributes:
        support_list: 运力支持的城市信息。
    """

    support_list: Optional[
        Union[IntracityGetCitySupportList, list[IntracityGetCitySupportList]]
    ] = Field(None, description="运力支持的城市信息")


class IntracityGetPayModeResponse(BaseResponse):
    """查询扣费主体的响应数据.

    Attributes:
        pay_mode: 扣费主体。
        pay_app_id: 扣费appid。协议字段为 pay_appid。
        pay_component_app_id: 扣费component_appid。协议字段为 pay_component_appid。
    """

    pay_mode: Optional[str] = Field(None, description="扣费主体")
    pay_app_id: Optional[str] = Field(None, alias="pay_appid", description="扣费appid")
    pay_component_app_id: Optional[str] = Field(
        None, alias="pay_component_appid", description="扣费component_appid"
    )


class IntracityQueryFlowFlowList(BaseResponse):
    """流水数组条目.

    Attributes:
        flow_type: 流水类型。1:充值流水，2:消费流水，3:退款流水。
        app_id: 微信应用的 AppID。协议字段为 appid。
        wx_store_id: 微信门店ID。
        pay_order_id: 充值订单号（订单ID）。
        service_trans_id: 运力ID。
        pay_amount: 支付金额。
        pay_time: 支付时间，时间戳类型。
        pay_status: 支付状态，FAIL：支付失败。
        create_time: 订单创建时间，时间戳类型。
        consume_deadline: 有效截止日期，时间戳类型。
        refund_time: 退款时间，时间戳类型。
        refund_amount: 退款金额，时间戳类型，单位：分。
        open_id: 用户openid。
        delivery_status: 运单状态，当flow_type=2消费流水时返回。
        refund_status: 退款状态，PROCESSING:退款处理中，SUCCESS:退款成功。
        deduct_amount: 扣除违约金。
        bill_id: 运单ID，运力公司的订单ID。
        delivery_finished_time: 运单完成配送的时间，时间戳类型。
    """

    flow_type: Optional[int] = Field(
        None, description="流水类型。1:充值流水，2:消费流水，3:退款流水"
    )
    app_id: Optional[str] = Field(None, alias="appid", description="微信应用的 AppID")
    wx_store_id: Optional[str] = Field(None, description="微信门店ID")
    pay_order_id: Optional[Union[str, int]] = Field(
        None, description="充值订单号（订单ID）"
    )
    service_trans_id: Optional[str] = Field(None, description="运力ID")
    pay_amount: Optional[JSONNumber] = Field(None, description="支付金额")
    pay_time: Optional[int] = Field(None, description="支付时间，时间戳类型")
    pay_status: Optional[str] = Field(None, description="支付状态，FAIL：支付失败")
    create_time: Optional[int] = Field(None, description="订单创建时间，时间戳类型")
    consume_deadline: Optional[int] = Field(
        None, description="有效截止日期，时间戳类型"
    )
    refund_time: Optional[int] = Field(None, description="退款时间，时间戳类型")
    refund_amount: Optional[int] = Field(
        None, description="退款金额，时间戳类型，单位：分"
    )
    open_id: Optional[str] = Field(None, alias="openid", description="用户openid")
    delivery_status: Optional[int] = Field(
        None, description="运单状态，当flow_type=2消费流水时返回"
    )
    refund_status: Optional[str] = Field(
        None, description="退款状态，PROCESSING:退款处理中，SUCCESS:退款成功"
    )
    deduct_amount: Optional[int] = Field(None, description="扣除违约金")
    bill_id: Optional[str] = Field(None, description="运单ID，运力公司的订单ID")
    delivery_finished_time: Optional[int] = Field(
        None, description="运单完成配送的时间，时间戳类型"
    )


class IntracityQueryFlowResponse(BaseResponse):
    """门店运费流水查询的响应数据.

    Attributes:
        flow_list: 流水数组。
        total_pay_amt: 总支付金额。
        total_refund_amt: 总退款金额。
        total_deduct_amt: 总违约金，消费流水返回。
        total: 记录总数。
    """

    flow_list: Optional[list[IntracityQueryFlowFlowList]] = Field(
        None, description="流水数组"
    )
    total_pay_amt: Optional[int] = Field(None, description="总支付金额")
    total_refund_amt: Optional[int] = Field(None, description="总退款金额")
    total_deduct_amt: Optional[int] = Field(None, description="总违约金，消费流水返回")
    total: Optional[int] = Field(None, ge=0, description="记录总数")


class IntracityQueryOrderTransporterInfo(BaseResponse):
    """配送员信息.

    Attributes:
        transporter_name: 配送员姓名。
        transporter_phone: 配送员电话。
    """

    transporter_name: Optional[str] = Field(None, description="配送员姓名")
    transporter_phone: Optional[str] = Field(None, description="配送员电话")


class IntracityQueryOrderStoreInfo(BaseResponse):
    """门店信息.

    Attributes:
        store_name: 门店名称。
        wx_store_id: 门店编号。
        address: 门店详细地址。
        lng: 门店经度。
        lat: 门店维度。
        phone_num: 门店电话。
    """

    store_name: Optional[str] = Field(None, description="门店名称")
    wx_store_id: Optional[str] = Field(None, description="门店编号")
    address: Optional[str] = Field(None, description="门店详细地址")
    lng: Optional[float] = Field(None, description="门店经度")
    lat: Optional[float] = Field(None, description="门店维度")
    phone_num: Optional[str] = Field(None, description="门店电话")


class IntracityQueryOrderReceiverInfo(BaseResponse):
    """收货人信息.

    Attributes:
        receiver_name: 收件人姓名。
        address: 收件人详细地址。
        phone_num: 收件人电话。
        lng: 收件地址经度。
        lat: 收件地址维度。
    """

    receiver_name: Optional[str] = Field(None, description="收件人姓名")
    address: Optional[str] = Field(None, description="收件人详细地址")
    phone_num: Optional[str] = Field(None, description="收件人电话")
    lng: Optional[float] = Field(None, description="收件地址经度")
    lat: Optional[float] = Field(None, description="收件地址维度")


class IntracityQueryOrderCargoInfoItemList(BaseResponse):
    """商品详情.

    Attributes:
        item_name: 物品名称。
        item_pic_url: 物品图片。
        num: 物品数量。
    """

    item_name: Optional[str] = Field(None, description="物品名称")
    item_pic_url: Optional[str] = Field(None, description="物品图片")
    num: Optional[int] = Field(None, description="物品数量")


class IntracityQueryOrderCargoInfo(BaseResponse):
    """商品信息.

    Attributes:
        cargo_name: 商品名称。
        cargo_weight: 商品总重量，单位：克。
        cargo_price: 商品总价格，单位：分。
        cargo_type: 商品类型，详情见其他说明物品类型列表。
        cargo_num: 商品数量。
        item_list: 商品详情。
    """

    cargo_name: Optional[str] = Field(None, description="商品名称")
    cargo_weight: Optional[JSONNumber] = Field(None, description="商品总重量，单位：克")
    cargo_price: Optional[int] = Field(None, description="商品总价格，单位：分")
    cargo_type: Optional[int] = Field(
        None, description="商品类型，详情见其他说明物品类型列表"
    )
    cargo_num: Optional[int] = Field(None, description="商品数量")
    item_list: Optional[IntracityQueryOrderCargoInfoItemList] = Field(
        None, description="商品详情"
    )


class IntracityQueryOrderResponse(BaseResponse):
    """查询配送单的响应数据.

    Attributes:
        wx_order_id: 微信订单号。
        store_order_id: 门店订单号。
        wx_store_id: 微信门店编号。
        order_status: 订单状态。
        app_id: 微信应用的 AppID。协议字段为 appid。
        user_open_id: 收件用户openid。协议字段为 user_openid。
        service_trans_id: 运力ID。
        delivery_no: 运力订单号。
        distance: 配送距离，单位：米。
        actual_fee: 实际支付费用，单位：分。协议字段为 actualfee。
        deduct_fee: 违约金，单位：分。协议字段为 deductfee。
        create_time: 发单时间。
        accept_time: 配送员接单时间，时间戳。
        finish_time: 配送员送达时间，时间戳。
        fetch_time: 配送员取货时间，时间戳。
        cancel_time: 取消时间，时间戳。
        expected_finish_time: 预期送达时间。
        fetch_code: 取货码，商家验证。
        recv_code: 收货码，收货人验证。
        order_seq: 订单序号，用于配送员识别。
        transporter_info: 配送员信息。
        store_info: 门店信息。
        receiver_info: 收货人信息。
        cargo_info: 商品信息。
    """

    wx_order_id: Optional[str] = Field(None, description="微信订单号")
    store_order_id: Optional[str] = Field(None, description="门店订单号")
    wx_store_id: Optional[str] = Field(None, description="微信门店编号")
    order_status: Optional[int] = Field(None, description="订单状态")
    app_id: Optional[str] = Field(None, alias="appid", description="微信应用的 AppID")
    user_open_id: Optional[str] = Field(
        None, alias="user_openid", description="收件用户openid"
    )
    service_trans_id: Optional[str] = Field(None, description="运力ID")
    delivery_no: Optional[str] = Field(None, description="运力订单号")
    distance: Optional[float] = Field(None, description="配送距离，单位：米")
    actual_fee: Optional[int] = Field(
        None, alias="actualfee", description="实际支付费用，单位：分"
    )
    deduct_fee: Optional[int] = Field(
        None, alias="deductfee", description="违约金，单位：分"
    )
    create_time: Optional[int] = Field(None, description="发单时间")
    accept_time: Optional[int] = Field(None, description="配送员接单时间，时间戳")
    finish_time: Optional[int] = Field(None, description="配送员送达时间，时间戳")
    fetch_time: Optional[int] = Field(None, description="配送员取货时间，时间戳")
    cancel_time: Optional[int] = Field(None, description="取消时间，时间戳")
    expected_finish_time: Optional[int] = Field(None, description="预期送达时间")
    fetch_code: Optional[str] = Field(None, description="取货码，商家验证")
    recv_code: Optional[str] = Field(None, description="收货码，收货人验证")
    order_seq: Optional[str] = Field(None, description="订单序号，用于配送员识别")
    transporter_info: Optional[IntracityQueryOrderTransporterInfo] = Field(
        None, description="配送员信息"
    )
    store_info: Optional[IntracityQueryOrderStoreInfo] = Field(
        None, description="门店信息"
    )
    receiver_info: Optional[IntracityQueryOrderReceiverInfo] = Field(
        None, description="收货人信息"
    )
    cargo_info: Optional[IntracityQueryOrderCargoInfo] = Field(
        None, description="商品信息"
    )


class IntracityQueryStoreStoreListAddressInfo(BaseResponse):
    """门店地址信息.

    Attributes:
        province: 省/自治区/直辖市。
        city: 地级市。
        area: 县/县级市/区。
        street: 街道。
        house: 具体门牌号或详细地址。
        lat: 门店所在地纬度。
        lng: 门店所在地经度。
        phone: 门店联系电话。
    """

    province: Optional[str] = Field(None, description="省/自治区/直辖市")
    city: Optional[str] = Field(None, description="地级市")
    area: Optional[str] = Field(None, description="县/县级市/区")
    street: Optional[str] = Field(None, description="街道")
    house: Optional[str] = Field(None, description="具体门牌号或详细地址")
    lat: Optional[float] = Field(None, description="门店所在地纬度")
    lng: Optional[float] = Field(None, description="门店所在地经度")
    phone: Optional[str] = Field(None, description="门店联系电话")


class IntracityQueryStoreStoreList(BaseResponse):
    """门店信息条目.

    Attributes:
        wx_store_id: 微信门店编号。
        out_store_id: 自定义门店编号。
        city_id: 门店所在城市ID。
        order_pattern: 运力偏好。
        service_trans_prefer: 优先使用的运力ID。
        address_info: 门店地址信息。
    """

    wx_store_id: Optional[str] = Field(None, description="微信门店编号")
    out_store_id: Optional[str] = Field(None, description="自定义门店编号")
    city_id: Optional[Union[str, int]] = Field(None, description="门店所在城市ID")
    order_pattern: Optional[JSONNumber] = Field(None, description="运力偏好")
    service_trans_prefer: Optional[str] = Field(None, description="优先使用的运力ID")
    address_info: Optional[IntracityQueryStoreStoreListAddressInfo] = Field(
        None, description="门店地址信息"
    )


class IntracityQueryStoreResponse(BaseResponse):
    """查询门店的响应数据.

    Attributes:
        store_list: 门店信息列表，在请求成功时返回。
        total: 符合条件的门店总数。
        app_id: 小程序appid。
    """

    store_list: Optional[list[IntracityQueryStoreStoreList]] = Field(
        None, description="门店信息列表，在请求成功时返回"
    )
    total: Optional[int] = Field(None, description="符合条件的门店总数")
    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid")


class IntracityStoreRefundResponse(BaseResponse):
    """门店运费退款的响应数据.

    Attributes:
        app_id: 小程序appid。
        wx_store_id: 微信门店编号。
        refund_amount: 退款金额（单位：分）。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid")
    wx_store_id: Optional[str] = Field(None, description="微信门店编号")
    refund_amount: Optional[int] = Field(None, description="退款金额（单位：分）")


class IntracityStoreChargeResponse(BaseResponse):
    """门店运费充值的响应数据.

    Attributes:
        pay_url: 充值页面地址，请求成功时返回。协议字段为 payurl。
        app_id: 小程序appid，请求成功时返回。
        wx_store_id: 微信门店编号，请求成功时返回。
    """

    pay_url: Optional[str] = Field(
        None, alias="payurl", description="充值页面地址，请求成功时返回"
    )
    app_id: Optional[str] = Field(
        None, alias="appid", description="小程序appid，请求成功时返回"
    )
    wx_store_id: Optional[str] = Field(None, description="微信门店编号，请求成功时返回")


class IntracityAddOrderRequest(BaseRequest):
    """创建配送单的请求参数.

    Attributes:
        wx_store_id: 微信门店编号。
        store_order_id: 门店订单编号。
        user_open_id: 收货用户openid。协议字段为 user_openid。
        user_lng: 收货用户地址经度。
        user_lat: 收货用户地址维度。
        user_address: 收货用户详细地址。
        user_name: 收货用户姓名。
        user_phone: 收货用户电话。
        order_seq: 订单序号。
        verify_code_type: 验证码类型。
        order_detail_path: 跳转商家订单页面路径。
        callback_url: 订单状态回调地址。
        use_sandbox: 1:使用沙箱环境; 使用测试沙箱环境，不需要充值运费就可以生成测试订单。
        cargo: 商品信息。
    """

    wx_store_id: str = Field(description="微信门店编号。")
    store_order_id: str = Field(description="门店订单编号。")
    user_open_id: str = Field(alias="user_openid", description="收货用户openid。")
    user_lng: int = Field(description="收货用户地址经度。")
    user_lat: int = Field(description="收货用户地址维度。")
    user_address: str = Field(description="收货用户详细地址。")
    user_name: str = Field(description="收货用户姓名。")
    user_phone: str = Field(description="收货用户电话。")
    order_seq: Optional[str] = Field(None, description="订单序号。")
    verify_code_type: Optional[str] = Field(None, description="验证码类型。")
    order_detail_path: str = Field(description="跳转商家订单页面路径。")
    callback_url: Optional[str] = Field(None, description="订单状态回调地址。")
    use_sandbox: Optional[int] = Field(
        None,
        description="1:使用沙箱环境; 使用测试沙箱环境，不需要充值运费就可以生成测试订单。",
    )
    cargo: Optional[RequestObject[CargoFields]] = Field(None, description="商品信息。")


class IntracityBalanceQueryRequest(BaseRequest):
    """门店余额查询的请求参数.

    Attributes:
        wx_store_id: 微信门店编号。
        service_trans_id: 运力ID。
        pay_mode: 充值/扣费主体。
    """

    wx_store_id: Optional[str] = Field(None, description="微信门店编号。")
    service_trans_id: Optional[str] = Field(None, description="运力ID。")
    pay_mode: Optional[str] = Field(None, description="充值/扣费主体。")


class IntracityCancelOrderRequest(BaseRequest):
    """取消配送单的请求参数.

    Attributes:
        wx_store_id: 微信门店编号.wx_store_id和store_order_id需要成对出现。
        store_order_id: wx_store_id和store_order_id需要成对出现。
        wx_order_id: 可以单独使用wx_order_id取消订单。
        cancel_reason_id: 取消原因。
        cancel_reason: 取消原因描述。
    """

    wx_store_id: Optional[str] = Field(
        None, description="微信门店编号.wx_store_id和store_order_id需要成对出现。"
    )
    store_order_id: Optional[str] = Field(
        None, description="wx_store_id和store_order_id需要成对出现。"
    )
    wx_order_id: Optional[str] = Field(
        None, description="可以单独使用wx_order_id取消订单。"
    )
    cancel_reason_id: int = Field(description="取消原因。")
    cancel_reason: Optional[str] = Field(None, description="取消原因描述。")


class IntracityCreateStoreRequest(BaseRequest):
    """创建门店的请求参数.

    Attributes:
        out_store_id: 自定义门店编号。
        store_name: 门店名称。
        order_pattern: 运力偏好。1：价格优先，2：运力优先, 默认价格优先。
        service_trans_prefer: 优先使用的运力ID。
        address_info: 门店地址信息。
    """

    out_store_id: Optional[str] = Field(None, description="自定义门店编号。")
    store_name: Optional[str] = Field(None, description="门店名称。")
    order_pattern: Optional[int] = Field(
        1, description="运力偏好。1：价格优先，2：运力优先, 默认价格优先。"
    )
    service_trans_prefer: Optional[str] = Field(None, description="优先使用的运力ID。")
    address_info: Optional[RequestObject[AddressInfoFields]] = Field(
        None, description="门店地址信息。"
    )


class IntracityGetCityRequest(BaseRequest):
    """查询支持同城配送的城市的请求参数.

    Attributes:
        service_trans_id: 返回指定运力的支持城市信息。
    """

    service_trans_id: Optional[str] = Field(
        None, description="返回指定运力的支持城市信息。"
    )


class IntracityGetPayModeRequest(BaseRequest):
    """查询扣费主体的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")


class IntracityMockNotifyRequest(BaseRequest):
    """模拟同城配送订单的状态变更通知的请求参数.

    Attributes:
        wx_order_id: 微信订单号，可以单独使用wx_order_id。
        wx_store_id: 门店ID wx_store_id和store_order_id需要成对出现。
        store_order_id: 门店订单号 wx_store_id和store_order_id需要成对出现。
        order_status: 订单状态，详见其他说明订单状态列表。
    """

    wx_order_id: Optional[str] = Field(
        None, description="微信订单号，可以单独使用wx_order_id。"
    )
    wx_store_id: Optional[str] = Field(
        None, description="门店ID wx_store_id和store_order_id需要成对出现。"
    )
    store_order_id: Optional[str] = Field(
        None, description="门店订单号 wx_store_id和store_order_id需要成对出现。"
    )
    order_status: int = Field(description="订单状态，详见其他说明订单状态列表。")


class IntracityPreAddOrderRequest(BaseRequest):
    """查询运费的请求参数.

    Attributes:
        wx_store_id: 微信门店编号。
        user_name: 收件人姓名。
        user_phone: 收件人手机号。
        user_lng: 收件用户位置经度。
        user_lat: 收件用户位置维度。
        user_address: 收件用户详细地市。
        cargo_name: 商品名称。
        cargo: 商品重量。
        use_sandbox: 是否使用沙箱。
    """

    wx_store_id: str = Field(description="微信门店编号。")
    user_name: str = Field(description="收件人姓名。")
    user_phone: str = Field(description="收件人手机号。")
    user_lng: int = Field(description="收件用户位置经度。")
    user_lat: int = Field(description="收件用户位置维度。")
    user_address: str = Field(description="收件用户详细地市。")
    cargo_name: str = Field(description="商品名称。")
    cargo: RequestObject[IntracityPreAddOrderCargoFields] = Field(
        description="商品重量。"
    )
    use_sandbox: int = Field(description="是否使用沙箱。")


class IntracityQueryFlowRequest(BaseRequest):
    """门店运费流水查询的请求参数.

    Attributes:
        wx_store_id: 微信门店编号。
        flow_type: 流水类型 1:充值流水， 2:消费流水，3:退款流水。
        service_trans_id: 运力ID。
        begin_time: 开始时间戳，不传默认返回最近90天的数据。
        end_time: 结束时间戳，不传默认返回最近90天的数据。
        pay_mode: 扣费主体。
    """

    wx_store_id: str = Field(description="微信门店编号。")
    flow_type: int = Field(description="流水类型 1:充值流水， 2:消费流水，3:退款流水。")
    service_trans_id: Optional[str] = Field(None, description="运力ID。")
    begin_time: Optional[int] = Field(
        None, description="开始时间戳，不传默认返回最近90天的数据。"
    )
    end_time: Optional[int] = Field(
        None, description="结束时间戳，不传默认返回最近90天的数据。"
    )
    pay_mode: str = Field(description="扣费主体。")


class IntracityQueryOrderRequest(BaseRequest):
    """查询配送单的请求参数.

    Attributes:
        wx_store_id: 微信门店编号.wx_store_id和store_order_id需要成对出现。
        store_order_id: wx_store_id和store_order_id需要成对出现。
        wx_order_id: 可以单独使用wx_order_id查询。
    """

    wx_store_id: Optional[str] = Field(
        None, description="微信门店编号.wx_store_id和store_order_id需要成对出现。"
    )
    store_order_id: Optional[str] = Field(
        None, description="wx_store_id和store_order_id需要成对出现。"
    )
    wx_order_id: Optional[str] = Field(
        None, description="可以单独使用wx_order_id查询。"
    )


class IntracityQueryStoreRequest(BaseRequest):
    """查询门店的请求参数.

    Attributes:
        wx_store_id: 微信门店编号。
        out_store_id: 自定义门店编号。
    """

    wx_store_id: Optional[str] = Field(None, description="微信门店编号。")
    out_store_id: Optional[str] = Field(None, description="自定义门店编号。")


class IntracitySetPayModeRequest(BaseRequest):
    """设置扣费主体的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        pay_mode: 扣费主体。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    pay_mode: str = Field(description="扣费主体。")


class IntracityStoreRefundRequest(BaseRequest):
    """门店运费退款的请求参数.

    Attributes:
        wx_store_id: 微信门店编号（pay_mode = PAY_MODE_STORE时必传，不传pay_mode时必传wx_store_id）。
        pay_mode: 充值/扣费主体，不传pay_mode默认pay_mode=PAY_MODE_STORE。
        service_trans_id: 运力ID。
    """

    wx_store_id: Optional[str] = Field(
        None,
        description="微信门店编号（pay_mode = PAY_MODE_STORE时必传，不传pay_mode时必传wx_store_id）。",
    )
    pay_mode: Optional[str] = Field(
        "PAY_MODE_STORE",
        description="充值/扣费主体，不传pay_mode默认pay_mode=PAY_MODE_STORE。",
    )
    service_trans_id: str = Field(description="运力ID。")


class IntracityStoreChargeRequest(BaseRequest):
    """门店运费充值的请求参数.

    Attributes:
        wx_store_id: 微信门店编号 pay_mode = PAY_MODE_STORE时必传，不传pay_mode时必传wx_store_id。
        service_trans_id: 运力ID。
        amount: 充值金额 单位：分, 50元起充。
        pay_mode: 充值主体，默认门店 PAY_MODE_STORE。
    """

    wx_store_id: Optional[str] = Field(
        None,
        description="微信门店编号 pay_mode = PAY_MODE_STORE时必传，不传pay_mode时必传wx_store_id。",
    )
    service_trans_id: str = Field(description="运力ID。")
    amount: int = Field(ge=5000, description="充值金额 单位：分, 50元起充。")
    pay_mode: Optional[str] = Field(
        "PAY_MODE_STORE", description="充值主体，默认门店 PAY_MODE_STORE。"
    )


class IntracityUpdateStoreRequest(BaseRequest):
    """更新门店的请求参数.

    Attributes:
        keys: 门店编号。
        content: 更新内容。
    """

    keys: RequestObject[KeysFields] = Field(description="门店编号。")
    content: RequestObject[ContentFields] = Field(description="更新内容。")
