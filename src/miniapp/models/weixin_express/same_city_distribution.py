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
    item_name: Optional[str]
    item_pic_url: Optional[str]
    count: Optional[JSONNumber]


class CargoFields(RequestFields, total=False):
    cargo_name: Optional[str]
    cargo_weight: Optional[JSONNumber]
    cargo_price: Optional[JSONNumber]
    cargo_type: Optional[JSONNumber]
    cargo_num: Optional[JSONNumber]
    item_list: Optional[ItemListFields]


class AddressInfoFields(RequestFields, total=False):
    province: Optional[str]
    city: Optional[str]
    area: Optional[str]
    street: Optional[str]
    house: Optional[str]
    lat: Optional[float]
    lng: Optional[float]
    phone: Optional[str]


class IntracityPreAddOrderCargoFields(RequestFields, total=False):
    cargo_name: Optional[str]
    cargo_weight: Optional[JSONNumber]
    cargo_price: Optional[JSONNumber]
    cargo_type: Optional[JSONNumber]
    cargo_num: Optional[JSONNumber]


class KeysFields(RequestFields, total=False):
    wx_store_id: Optional[str]
    out_store_id: Optional[str]


class ContentFields(RequestFields, total=False):
    store_name: Optional[str]
    order_pattern: Optional[str]
    service_trans_prefer: Optional[str]
    address_info: Optional[AddressInfoFields]


class IntracityAddOrderResponse(BaseResponse):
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
    wx_store_id: Optional[str] = Field(None, description="门店ID")
    app_id: Optional[str] = Field(None, alias="appid", description="微信应用的 AppID")
    all_balance: Optional[JSONNumber] = Field(None, description="总余额")
    balance_detail: Optional[
        Union[
            IntracityBalanceQueryBalanceDetail, list[IntracityBalanceQueryBalanceDetail]
        ]
    ] = Field(None, description="余额详情")


class IntracityCancelOrderResponse(BaseResponse):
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
    city_code: Optional[int] = Field(None, description="城市行政区域编码")
    city_name: Optional[str] = Field(None, description="城市名称")


class IntracityGetCitySupportList(BaseResponse):
    service_trans_id: Optional[str] = Field(None, description="运力ID")
    city_list: Optional[list[IntracityGetCitySupportListCityList]] = Field(
        None, description="城市列表"
    )


class IntracityGetCityResponse(BaseResponse):
    support_list: Optional[
        Union[IntracityGetCitySupportList, list[IntracityGetCitySupportList]]
    ] = Field(None, description="运力支持的城市信息")


class IntracityGetPayModeResponse(BaseResponse):
    pay_mode: Optional[str] = Field(None, description="扣费主体")
    pay_app_id: Optional[str] = Field(None, alias="pay_appid", description="扣费appid")
    pay_component_app_id: Optional[str] = Field(
        None, alias="pay_component_appid", description="扣费component_appid"
    )


class IntracityQueryFlowFlowList(BaseResponse):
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
    flow_list: Optional[list[IntracityQueryFlowFlowList]] = Field(
        None, description="流水数组"
    )
    total_pay_amt: Optional[int] = Field(None, description="总支付金额")
    total_refund_amt: Optional[int] = Field(None, description="总退款金额")
    total_deduct_amt: Optional[int] = Field(None, description="总违约金，消费流水返回")
    total: Optional[int] = Field(None, ge=0, description="记录总数")


class IntracityQueryOrderTransporterInfo(BaseResponse):
    transporter_name: Optional[str] = Field(None, description="配送员姓名")
    transporter_phone: Optional[str] = Field(None, description="配送员电话")


class IntracityQueryOrderStoreInfo(BaseResponse):
    store_name: Optional[str] = Field(None, description="门店名称")
    wx_store_id: Optional[str] = Field(None, description="门店编号")
    address: Optional[str] = Field(None, description="门店详细地址")
    lng: Optional[float] = Field(None, description="门店经度")
    lat: Optional[float] = Field(None, description="门店维度")
    phone_num: Optional[str] = Field(None, description="门店电话")


class IntracityQueryOrderReceiverInfo(BaseResponse):
    receiver_name: Optional[str] = Field(None, description="收件人姓名")
    address: Optional[str] = Field(None, description="收件人详细地址")
    phone_num: Optional[str] = Field(None, description="收件人电话")
    lng: Optional[float] = Field(None, description="收件地址经度")
    lat: Optional[float] = Field(None, description="收件地址维度")


class IntracityQueryOrderCargoInfoItemList(BaseResponse):
    item_name: Optional[str] = Field(None, description="物品名称")
    item_pic_url: Optional[str] = Field(None, description="物品图片")
    num: Optional[int] = Field(None, description="物品数量")


class IntracityQueryOrderCargoInfo(BaseResponse):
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
    province: Optional[str] = Field(None, description="省/自治区/直辖市")
    city: Optional[str] = Field(None, description="地级市")
    area: Optional[str] = Field(None, description="县/县级市/区")
    street: Optional[str] = Field(None, description="街道")
    house: Optional[str] = Field(None, description="具体门牌号或详细地址")
    lat: Optional[float] = Field(None, description="门店所在地纬度")
    lng: Optional[float] = Field(None, description="门店所在地经度")
    phone: Optional[str] = Field(None, description="门店联系电话")


class IntracityQueryStoreStoreList(BaseResponse):
    wx_store_id: Optional[str] = Field(None, description="微信门店编号")
    out_store_id: Optional[str] = Field(None, description="自定义门店编号")
    city_id: Optional[Union[str, int]] = Field(None, description="门店所在城市ID")
    order_pattern: Optional[JSONNumber] = Field(None, description="运力偏好")
    service_trans_prefer: Optional[str] = Field(None, description="优先使用的运力ID")
    address_info: Optional[IntracityQueryStoreStoreListAddressInfo] = Field(
        None, description="门店地址信息"
    )


class IntracityQueryStoreResponse(BaseResponse):
    store_list: Optional[list[IntracityQueryStoreStoreList]] = Field(
        None, description="门店信息列表，在请求成功时返回"
    )
    total: Optional[int] = Field(None, description="符合条件的门店总数")
    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid")


class IntracityStoreRefundResponse(BaseResponse):
    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid")
    wx_store_id: Optional[str] = Field(None, description="微信门店编号")
    refund_amount: Optional[int] = Field(None, description="退款金额（单位：分）")


class IntracityStoreChargeResponse(BaseResponse):
    pay_url: Optional[str] = Field(
        None, alias="payurl", description="充值页面地址，请求成功时返回"
    )
    app_id: Optional[str] = Field(
        None, alias="appid", description="小程序appid，请求成功时返回"
    )
    wx_store_id: Optional[str] = Field(None, description="微信门店编号，请求成功时返回")


class IntracityAddOrderRequest(BaseRequest):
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
    wx_store_id: Optional[str] = Field(None, description="微信门店编号。")
    service_trans_id: Optional[str] = Field(None, description="运力ID。")
    pay_mode: Optional[str] = Field(None, description="充值/扣费主体。")


class IntracityCancelOrderRequest(BaseRequest):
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
    service_trans_id: Optional[str] = Field(
        None, description="返回指定运力的支持城市信息。"
    )


class IntracityGetPayModeRequest(BaseRequest):
    app_id: str = Field(alias="appid", description="调用账号的 AppID")


class IntracityMockNotifyRequest(BaseRequest):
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
    wx_store_id: Optional[str] = Field(None, description="微信门店编号。")
    out_store_id: Optional[str] = Field(None, description="自定义门店编号。")


class IntracitySetPayModeRequest(BaseRequest):
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    pay_mode: str = Field(description="扣费主体。")


class IntracityStoreRefundRequest(BaseRequest):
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
    keys: RequestObject[KeysFields] = Field(description="门店编号。")
    content: RequestObject[ContentFields] = Field(description="更新内容。")
