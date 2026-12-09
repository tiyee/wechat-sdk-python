import json
from typing import Annotated, List, Optional

from pydantic import AfterValidator, Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    RequestFields,
    RequestObject,
    max_utf8_bytes,
)
from ....core.models import StatusResponse as StatusResponse


class ShopFields(RequestFields, total=False):
    wxa_path: Optional[str]
    img_url: Optional[str]
    goods_name: Optional[str]
    goods_count: Optional[JSONNumber]
    wxa_appid: Optional[str]


class DeliveryContact(RequestFields, total=False):
    name: Optional[Annotated[str, Field(max_length=256)]]
    phone: Optional[Annotated[str, Field(max_length=64)]]


def _goods_detail_length(value: JSONObject) -> JSONObject:
    if len(json.dumps(value, ensure_ascii=False, separators=(",", ":"))) > 10240:
        raise ValueError("货物详情不能超过 10240 个字符")
    return value


class DeliveryCargo(RequestFields, total=False):
    goods_detail: Optional[Annotated[JSONObject, AfterValidator(_goods_detail_length)]]
    goods_pickup_info: Optional[Annotated[str, Field(max_length=100)]]


class DeliveryOrderInfo(RequestFields, total=False):
    poi_seq: Optional[Annotated[str, Field(max_length=32)]]
    note: Optional[Annotated[str, Field(max_length=200)]]


class AbnormalConfirmResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class AddLocalOrderResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )
    fee: Optional[int] = Field(
        None, description="实际运费(单位：元)，运费减去优惠券费用"
    )
    deliver_fee: Optional[JSONNumber] = Field(
        None, alias="deliverfee", description="运费(单位：元)"
    )
    coupon_fee: Optional[JSONNumber] = Field(
        None, alias="couponfee", description="优惠券费用(单位：元)"
    )
    tips: Optional[JSONNumber] = Field(None, description="小费(单位：元)")
    insurance_fee: Optional[JSONNumber] = Field(
        None, alias="insurancfee", description="保价费(单位：元)"
    )
    distance: Optional[int] = Field(None, description="配送距离(整数单位：米)")
    waybill_id: Optional[str] = Field(None, description="配送单号")
    order_status: Optional[int] = Field(None, description="配送状态")
    finish_code: Optional[int] = Field(None, description="收货码")
    pickup_code: Optional[int] = Field(None, description="取货码")
    dispatch_duration: Optional[int] = Field(
        None, description="预计骑手接单时间，单位秒，比如5分钟，就填300, 无法预计填0"
    )


class AddTipsResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class BindLocalAccountResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class CancelLocalOrderResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )
    deduct_fee: Optional[int] = Field(
        None, description="扣除的违约金(单位：元)，精确到分"
    )
    desc: Optional[str] = Field(None, description="说明")


class GetAllImmeDeliveryList(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="配送公司Id")
    delivery_name: Optional[str] = Field(None, description="配送公司名称")


class GetAllImmeDeliveryResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )
    list: Optional[List[GetAllImmeDeliveryList]] = Field(
        None, description="配送公司列表"
    )


class GetBindAccountShopList(BaseResponse):
    shop_id: Optional[str] = Field(None, alias="shopid", description="商家id")
    delivery_id: Optional[str] = Field(None, description="配送公司Id")
    audit_result: Optional[JSONNumber] = Field(
        None, description="审核状态.0表示审核通过；1表示审核中；2表示审核不通过"
    )


class GetBindAccountResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="力返回的错误描述"
    )
    shop_list: Optional[list[GetBindAccountShopList]] = Field(
        None, description="绑定的商家签约账号列表"
    )


class GetLocalOrderResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )
    order_status: Optional[int] = Field(None, description="配送状态")
    waybill_id: Optional[str] = Field(None, description="配送单号")
    rider_name: Optional[str] = Field(None, description="骑手姓名")
    rider_phone: Optional[str] = Field(None, description="骑手电话")
    rider_lng: Optional[JSONNumber] = Field(
        None, description="骑手位置经度, 配送中时返回"
    )
    rider_lat: Optional[JSONNumber] = Field(
        None, description="骑手位置纬度, 配送中时返回"
    )
    reach_time: Optional[int] = Field(
        None,
        description="预计还剩多久送达时间, 配送中时返回，单位秒， 已取货配送中需返回，比如5分钟后送达，填300",
    )


class MockUpdateOrderResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class OpenDeliveryResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class PreAddOrderResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )
    fee: Optional[int] = Field(
        None, description="实际运费(单位：元)，运费减去优惠券费用"
    )
    deliver_fee: Optional[JSONNumber] = Field(
        None, alias="deliverfee", description="运费(单位：元)"
    )
    coupon_fee: Optional[JSONNumber] = Field(
        None, alias="couponFee", description="优惠券费用(单位：元)"
    )
    tips: Optional[JSONNumber] = Field(None, description="小费(单位：元)")
    insurance_fee: Optional[JSONNumber] = Field(
        None, alias="insurancefee", description="保价费(单位：元)"
    )
    distance: Optional[int] = Field(
        None,
        description="配送距离(单位：米)预计骑手接单时间，单位秒，比如5分钟，就填300, 无法预计填0",
    )
    delivery_token: Optional[str] = Field(
        None,
        description="配送公司可以返回此字段，当用户下单时候带上这个字段，保证在一段时间内运费不变",
    )
    dispatch_duration: Optional[int] = Field(
        None, description="预计骑手接单时间，单位秒，比如5分钟，就填300, 无法预计填0"
    )
    coupon_amount: Optional[int] = Field(
        None, alias="couponfee", description="优惠券金额"
    )
    insurance_cost: Optional[int] = Field(
        None, alias="insurancfee", description="保险费用"
    )


class PreCancelOrderResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )
    deduct_fee: Optional[int] = Field(
        None, description="预计扣除的违约金(单位：元)，精确到分"
    )
    desc: Optional[str] = Field(None, description="说明")


class RealMockUpdateOrderResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class ReorderResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )
    fee: Optional[int] = Field(
        None, description="实际运费(单位：元)，运费减去优惠券费用"
    )
    deliver_fee: Optional[JSONNumber] = Field(
        None, alias="deliverfee", description="运费(单位：元)"
    )
    coupon_fee: Optional[JSONNumber] = Field(
        None, alias="couponfee", description="优惠券费用(单位：元)"
    )
    tips: Optional[JSONNumber] = Field(None, description="小费(单位：元)")
    insurance_fee: Optional[JSONNumber] = Field(
        None, alias="insurancfee", description="保价费(单位：元)"
    )
    distance: Optional[int] = Field(None, description="配送距离(整数单位：米)")
    waybill_id: Optional[str] = Field(None, description="配送单号")
    order_status: Optional[int] = Field(None, description="配送状态")
    finish_code: Optional[int] = Field(None, description="收货码")
    pickup_code: Optional[int] = Field(None, description="取货码")
    dispatch_duration: Optional[int] = Field(
        None, description="预计骑手接单时间，单位秒，比如5分钟，就填300, 无法预计填0"
    )


class AbnormalConfirmRequest(BaseRequest):
    shop_id: str = Field(alias="shopid", description="商家id，由配送公司分配的appkey。")
    shop_order_id: str = Field(description="唯一标识订单的 ID，由商户生成。")
    waybill_id: str = Field(description="配送单id。")
    delivery_sign: str = Field(
        description="用配送公司提供的appSecret加密的校验串，见注意事项。"
    )
    shop_no: str = Field(
        description="商家门店编号，在配送公司登记，闪送必填，值为店铺id。"
    )
    remark: Optional[str] = Field(None, description="备注。")


class AddLocalOrderRequest(BaseRequest):
    shop_id: str = Field(alias="shopid", description="商家id，由配送公司分配的appkey。")
    shop_order_id: Annotated[str, max_utf8_bytes(128)] = Field(
        description="唯一标识订单的 ID，由商户生成, 不超过128字节。"
    )
    delivery_id: str = Field(description="配送公司ID。")
    open_id: str = Field(alias="openid", description="下单用户的openid。")
    sender: Optional[RequestObject[DeliveryContact]] = Field(
        None,
        description="发件人信息，顺丰同城急送必须填写，美团配送、达达、闪送，若传了shop_no的值可不填该字段。",
    )
    receiver: RequestObject[DeliveryContact] = Field(description="收件人信息。")
    cargo: RequestObject[DeliveryCargo] = Field(description="货物信息。")
    order_info: RequestObject[DeliveryOrderInfo] = Field(description="订单信息。")
    shop: RequestObject[ShopFields] = Field(
        description="商品信息，会展示到物流通知消息中。"
    )
    delivery_token: str = Field(
        description="预下单接口返回的参数，配送公司可保证在一段时间内运费不变。"
    )
    delivery_sign: str = Field(
        description="用配送公司提供的appSecret加密的校验串，见注意事项。"
    )
    shop_no: str = Field(
        description="商家门店编号，在配送公司登记，如果只有一个门店，美团闪送必填, 值为店铺id。"
    )
    sub_biz_id: Optional[str] = Field(
        None, description="子商户id，区分小程序内部多个子商户。"
    )


class AddTipsRequest(BaseRequest):
    shop_id: str = Field(
        alias="shopid", description="商家id， 由配送公司分配的appkey。"
    )
    shop_order_id: str = Field(description="唯一标识订单的 ID，由商户生成。")
    waybill_id: str = Field(description="配送单id。")
    tips: int = Field(description="小费金额(单位：元) 各家配送公司最大值不同。")
    remark: str = Field(description="备注。")
    delivery_sign: str = Field(
        description="用配送公司提供的appSecret加密的校验串说明。"
    )
    shop_no: str = Field(
        description="商家门店编号，在配送公司登记，如果只有一个门店，闪送shop_no必填，值为店铺id。"
    )


class BindLocalAccountRequest(BaseRequest):
    delivery_id: str = Field(description="配送公司ID。")


class CancelLocalOrderRequest(BaseRequest):
    shop_id: str = Field(
        alias="shopid", description="商家id， 由配送公司分配的appkey。"
    )
    shop_order_id: str = Field(description="唯一标识订单的 ID，由商户生成。")
    delivery_id: str = Field(description="快递公司ID。")
    waybill_id: Optional[str] = Field(None, description="配送单id（顺丰同城必填）。")
    cancel_reason_id: int = Field(
        description="取消原因Id。1表示暂时不需要邮寄；2表示价格不合适；3表示订单信息有误，重新下单；4表示骑手取货不及时；5表示骑手配送不及时；6表示其他原因( 如果选择6，需要填写取消原因，否则不需要填写 )。"
    )
    cancel_reason: str = Field(description="取消原因。")
    shop_no: str = Field(
        description="商家门店编号，如果只有一个门店，闪送shop_no必填，值为店铺id。"
    )
    delivery_sign: str = Field(
        description="用配送公司提供的appSecret加密的校验串，见注意事项。"
    )


class GetLocalOrderRequest(BaseRequest):
    shop_id: str = Field(
        alias="shopid", description="商家id， 由配送公司分配的appkey。"
    )
    shop_order_id: str = Field(description="唯一标识订单的 ID，由商户生成。")
    shop_no: Optional[str] = Field(
        None, description="商家门店编号， 在配送公司登记，如果只有一个门店，可以不填。"
    )
    delivery_sign: str = Field(
        description="用配送公司提供的appSecret加密的校验串，见注意事项。"
    )


class MockUpdateOrderRequest(BaseRequest):
    shop_id: str = Field(alias="shopid", description='商家id, 必须是 "test_shop_id"。')
    shop_order_id: str = Field(description="唯一标识订单的 ID，由商户生成。")
    order_status: int = Field(description="配送状态。")
    action_time: int = Field(description="状态变更时间点，Unix秒级时间戳。")
    action_msg: Optional[str] = Field(None, description="附加信息。")


class PreAddOrderRequest(BaseRequest):
    shop_id: str = Field(
        alias="shopid", description="商家id， 由配送公司分配的appkey。"
    )
    shop_order_id: Annotated[str, max_utf8_bytes(128)] = Field(
        description="唯一标识订单的 ID，由商户生成, 不超过128字节。"
    )
    delivery_id: str = Field(description="配送公司ID。")
    open_id: str = Field(alias="openid", description="下单用户的openid。")
    sender: Optional[RequestObject[DeliveryContact]] = Field(
        None,
        description="发件人信息，闪送、顺丰同城急送必须填写，美团配送、达达，若传了shop_no的值可不填该字段。",
    )
    receiver: RequestObject[DeliveryContact] = Field(description="收件人信息。")
    cargo: RequestObject[DeliveryCargo] = Field(description="货物信息。")
    order_info: RequestObject[DeliveryOrderInfo] = Field(description="订单信息。")
    shop: RequestObject[ShopFields] = Field(
        description="商品信息，会展示到物流通知消息中。"
    )
    delivery_sign: str = Field(
        description="用配送公司提供的appSecret加密的校验串说明。"
    )
    shop_no: str = Field(description="商家门店编号，在配送公司登记，美团、闪送必填。")
    sub_biz_id: str = Field(description="子商户id，区分小程序内部多个子商户。")


class PreCancelOrderRequest(BaseRequest):
    shop_id: str = Field(
        alias="shopid", description="商家id， 由配送公司分配的appkey。"
    )
    shop_order_id: str = Field(description="唯一标识订单的 ID，由商户生成。")
    delivery_id: str = Field(description="快递公司ID。")
    waybill_id: str = Field(description="配送单id。")
    cancel_reason_id: Optional[int] = Field(None, description="取消原因Id。")
    cancel_reason: Optional[str] = Field(None, description="取消原因。")
    shop_no: str = Field(
        description="商家门店编号，在配送公司登记，闪送shop_no必填，值为店铺id。"
    )
    delivery_sign: str = Field(
        description="用配送公司提供的appSecret加密的校验串说明。"
    )


class RealMockUpdateOrderRequest(BaseRequest):
    shop_id: str = Field(alias="shopid", description="商家id。")
    shop_order_id: str = Field(description="唯一标识订单的 ID，由商户生成。")
    order_status: int = Field(description="配送状态，详见下文。")
    action_time: int = Field(description="状态变更时间点，Unix秒级时间戳。")
    action_msg: Optional[str] = Field(None, description="附加信息。")
    delivery_sign: str = Field(
        description="用配送公司提供的appSecret加密的校验串说明。"
    )


class ReorderRequest(BaseRequest):
    shop_id: str = Field(alias="shopid", description="商家id，由配送公司分配的appkey。")
    shop_order_id: Annotated[str, max_utf8_bytes(128)] = Field(
        description="唯一标识订单的 ID，由商户生成, 不超过128字节。"
    )
    delivery_id: str = Field(description="配送公司ID。")
    open_id: str = Field(alias="openid", description="下单用户的openid。")
    sender: Optional[RequestObject[DeliveryContact]] = Field(
        None,
        description="发件人信息，顺丰同城急送必须填写，美团配送、达达、闪送，若传了shop_no的值可不填该字段。",
    )
    receiver: RequestObject[DeliveryContact] = Field(description="收件人信息。")
    cargo: RequestObject[DeliveryCargo] = Field(description="货物信息。")
    order_info: RequestObject[DeliveryOrderInfo] = Field(description="订单信息。")
    shop: RequestObject[ShopFields] = Field(
        description="商品信息，会展示到物流通知消息中。"
    )
    delivery_token: str = Field(
        description="预下单接口返回的参数，配送公司可保证在一段时间内运费不变。"
    )
    delivery_sign: str = Field(
        description="用配送公司提供的appSecret加密的校验串说明。"
    )
    shop_no: str = Field(
        description="商家门店编号，在配送公司登记，如果只有一个门店，美团闪送必填, 值为店铺id。"
    )
    sub_biz_id: Optional[str] = Field(
        None, description="子商户id，区分小程序内部多个子商户。"
    )
