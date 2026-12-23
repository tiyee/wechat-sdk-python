"""小程序即时配送商家的数据模型."""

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
    """商品信息.

    Attributes:
        wxa_path: 商家小程序的路径，建议为订单页面。
        img_url: 图片地址。
        goods_name: 商品名称。
        goods_count: 商品总数。
        wxa_appid: 小程序 AppID。
    """

    wxa_path: Optional[str]
    img_url: Optional[str]
    goods_name: Optional[str]
    goods_count: Optional[JSONNumber]
    wxa_appid: Optional[str]


class DeliveryContact(RequestFields, total=False):
    """收件人信息.

    Attributes:
        name: 名称，最大长度为 256。
        phone: 联系电话，最大长度为 64。
    """

    name: Optional[Annotated[str, Field(max_length=256)]]
    phone: Optional[Annotated[str, Field(max_length=64)]]


def _goods_detail_length(value: JSONObject) -> JSONObject:
    """校验商品详情的长度.

    Args:
        value (JSONObject): 待序列化的商品详情。

    Returns:
        JSONObject: 符合长度限制的商品详情。
    """
    if len(json.dumps(value, ensure_ascii=False, separators=(",", ":"))) > 10240:
        raise ValueError("货物详情不能超过 10240 个字符")
    return value


class DeliveryCargo(RequestFields, total=False):
    """货物信息.

    Attributes:
        goods_detail: 货物详情，最长不超过 10240 个字符。
        goods_pickup_info: 商品自提信息，最大长度为 100。
    """

    goods_detail: Optional[Annotated[JSONObject, AfterValidator(_goods_detail_length)]]
    goods_pickup_info: Optional[Annotated[str, Field(max_length=100)]]


class DeliveryOrderInfo(RequestFields, total=False):
    """订单信息.

    Attributes:
        poi_seq: 地点序号，最大长度为 32。
        note: 备注，最大长度为 200。
    """

    poi_seq: Optional[Annotated[str, Field(max_length=32)]]
    note: Optional[Annotated[str, Field(max_length=200)]]


class AbnormalConfirmResponse(BaseResponse):
    """异常件退回商家确认的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
    """

    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class AddLocalOrderResponse(BaseResponse):
    """添加配送单的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
        fee: 实际运费(单位：元)，运费减去优惠券费用。
        deliver_fee: 运费(单位：元)。协议字段为 deliverfee。
        coupon_fee: 优惠券费用(单位：元)。协议字段为 couponfee。
        tips: 小费(单位：元)。
        insurance_fee: 保价费(单位：元)。协议字段为 insurancfee。
        distance: 配送距离(整数单位：米)。
        waybill_id: 配送单号。
        order_status: 配送状态。
        finish_code: 收货码。
        pickup_code: 取货码。
        dispatch_duration: 预计骑手接单时间，单位秒，比如5分钟，就填300, 无法预计填0。
    """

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
    """添加小费的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
    """

    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class BindLocalAccountResponse(BaseResponse):
    """发起绑定请求的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
    """

    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class CancelLocalOrderResponse(BaseResponse):
    """取消配送单的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
        deduct_fee: 扣除的违约金(单位：元)，精确到分。
        desc: 说明。
    """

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
    """配送公司条目.

    Attributes:
        delivery_id: 配送公司Id。
        delivery_name: 配送公司名称。
    """

    delivery_id: Optional[str] = Field(None, description="配送公司Id")
    delivery_name: Optional[str] = Field(None, description="配送公司名称")


class GetAllImmeDeliveryResponse(BaseResponse):
    """获取已支持的配送公司列表的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
        list: 配送公司列表。
    """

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
    """绑定的商家签约账号条目.

    Attributes:
        shop_id: 商家id。协议字段为 shopid。
        delivery_id: 配送公司Id。
        audit_result: 审核状态.0表示审核通过；1表示审核中；2表示审核不通过。
    """

    shop_id: Optional[str] = Field(None, alias="shopid", description="商家id")
    delivery_id: Optional[str] = Field(None, description="配送公司Id")
    audit_result: Optional[JSONNumber] = Field(
        None, description="审核状态.0表示审核通过；1表示审核中；2表示审核不通过"
    )


class GetBindAccountResponse(BaseResponse):
    """拉取已绑定账号的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 力返回的错误描述。协议字段为 resultmsg。
        shop_list: 绑定的商家签约账号列表。
    """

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
    """拉取配送单信息的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
        order_status: 配送状态。
        waybill_id: 配送单号。
        rider_name: 骑手姓名。
        rider_phone: 骑手电话。
        rider_lng: 骑手位置经度, 配送中时返回。
        rider_lat: 骑手位置纬度, 配送中时返回。
        reach_time: 预计还剩多久送达时间, 配送中时返回，单位秒， 已取货配送中需返回，比如5分钟后送达，填300。
    """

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
    """模拟配送公司更新配送单状态的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
    """

    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class OpenDeliveryResponse(BaseResponse):
    """申请开通即时配送的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
    """

    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class PreAddOrderResponse(BaseResponse):
    """预下配送单的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
        fee: 实际运费(单位：元)，运费减去优惠券费用。
        deliver_fee: 运费(单位：元)。协议字段为 deliverfee。
        coupon_fee: 优惠券费用(单位：元)。协议字段为 couponFee。
        tips: 小费(单位：元)。
        insurance_fee: 保价费(单位：元)。协议字段为 insurancefee。
        distance: 配送距离(单位：米)预计骑手接单时间，单位秒，比如5分钟，就填300, 无法预计填0。
        delivery_token: 配送公司可以返回此字段，当用户下单时候带上这个字段，保证在一段时间内运费不变。
        dispatch_duration: 预计骑手接单时间，单位秒，比如5分钟，就填300, 无法预计填0。
        coupon_amount: 优惠券金额。协议字段为 couponfee。
        insurance_cost: 保险费用。协议字段为 insurancfee。
    """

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
    """预取消配送单的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
        deduct_fee: 预计扣除的违约金(单位：元)，精确到分。
        desc: 说明。
    """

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
    """模拟更新配送单状态的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
    """

    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="运力返回的错误码"
    )
    result_msg: Optional[str] = Field(
        None, alias="resultmsg", description="运力返回的错误描述"
    )


class ReorderResponse(BaseResponse):
    """重新下单的响应数据.

    Attributes:
        result_code: 运力返回的错误码。协议字段为 resultcode。
        result_msg: 运力返回的错误描述。协议字段为 resultmsg。
        fee: 实际运费(单位：元)，运费减去优惠券费用。
        deliver_fee: 运费(单位：元)。协议字段为 deliverfee。
        coupon_fee: 优惠券费用(单位：元)。协议字段为 couponfee。
        tips: 小费(单位：元)。
        insurance_fee: 保价费(单位：元)。协议字段为 insurancfee。
        distance: 配送距离(整数单位：米)。
        waybill_id: 配送单号。
        order_status: 配送状态。
        finish_code: 收货码。
        pickup_code: 取货码。
        dispatch_duration: 预计骑手接单时间，单位秒，比如5分钟，就填300, 无法预计填0。
    """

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
    """异常件退回商家确认的请求参数.

    Attributes:
        shop_id: 商家id，由配送公司分配的appkey。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成。
        waybill_id: 配送单id。
        delivery_sign: 用配送公司提供的appSecret加密的校验串，见注意事项。
        shop_no: 商家门店编号，在配送公司登记，闪送必填，值为店铺id。
        remark: 备注。
    """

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
    """添加配送单的请求参数.

    Attributes:
        shop_id: 商家id，由配送公司分配的appkey。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成, 不超过128字节。
        delivery_id: 配送公司ID。
        open_id: 下单用户的openid。
        sender: 发件人信息，顺丰同城急送必须填写，美团配送、达达、闪送，若传了shop_no的值可不填该字段。
        receiver: 收件人信息。
        cargo: 货物信息。
        order_info: 订单信息。
        shop: 商品信息，会展示到物流通知消息中。
        delivery_token: 预下单接口返回的参数，配送公司可保证在一段时间内运费不变。
        delivery_sign: 用配送公司提供的appSecret加密的校验串，见注意事项。
        shop_no: 商家门店编号，在配送公司登记，如果只有一个门店，美团闪送必填, 值为店铺id。
        sub_biz_id: 子商户id，区分小程序内部多个子商户。
    """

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
    """添加小费的请求参数.

    Attributes:
        shop_id: 商家id， 由配送公司分配的appkey。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成。
        waybill_id: 配送单id。
        tips: 小费金额(单位：元) 各家配送公司最大值不同。
        remark: 备注。
        delivery_sign: 用配送公司提供的appSecret加密的校验串说明。
        shop_no: 商家门店编号，在配送公司登记，如果只有一个门店，闪送shop_no必填，值为店铺id。
    """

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
    """发起绑定请求的请求参数.

    Attributes:
        delivery_id: 配送公司ID。
    """

    delivery_id: str = Field(description="配送公司ID。")


class CancelLocalOrderRequest(BaseRequest):
    """取消配送单的请求参数.

    Attributes:
        shop_id: 商家id， 由配送公司分配的appkey。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成。
        delivery_id: 快递公司ID。
        waybill_id: 配送单id（顺丰同城必填）。
        cancel_reason_id: 取消原因Id。1表示暂时不需要邮寄；2表示价格不合适；3表示订单信息有误，重新下单；4表示骑手取货不及时；5表示骑手配送不及时；6表示其他原因( 如果选择6，需要填写取消原因，否则不需要填写 )。
        cancel_reason: 取消原因。
        shop_no: 商家门店编号，如果只有一个门店，闪送shop_no必填，值为店铺id。
        delivery_sign: 用配送公司提供的appSecret加密的校验串，见注意事项。
    """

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
    """拉取配送单信息的请求参数.

    Attributes:
        shop_id: 商家id， 由配送公司分配的appkey。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成。
        shop_no: 商家门店编号， 在配送公司登记，如果只有一个门店，可以不填。
        delivery_sign: 用配送公司提供的appSecret加密的校验串，见注意事项。
    """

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
    """模拟配送公司更新配送单状态的请求参数.

    Attributes:
        shop_id: 商家id, 必须是 "test_shop_id"。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成。
        order_status: 配送状态。
        action_time: 状态变更时间点，Unix秒级时间戳。
        action_msg: 附加信息。
    """

    shop_id: str = Field(alias="shopid", description='商家id, 必须是 "test_shop_id"。')
    shop_order_id: str = Field(description="唯一标识订单的 ID，由商户生成。")
    order_status: int = Field(description="配送状态。")
    action_time: int = Field(description="状态变更时间点，Unix秒级时间戳。")
    action_msg: Optional[str] = Field(None, description="附加信息。")


class PreAddOrderRequest(BaseRequest):
    """预下配送单的请求参数.

    Attributes:
        shop_id: 商家id， 由配送公司分配的appkey。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成, 不超过128字节。
        delivery_id: 配送公司ID。
        open_id: 下单用户的openid。
        sender: 发件人信息，闪送、顺丰同城急送必须填写，美团配送、达达，若传了shop_no的值可不填该字段。
        receiver: 收件人信息。
        cargo: 货物信息。
        order_info: 订单信息。
        shop: 商品信息，会展示到物流通知消息中。
        delivery_sign: 用配送公司提供的appSecret加密的校验串说明。
        shop_no: 商家门店编号，在配送公司登记，美团、闪送必填。
        sub_biz_id: 子商户id，区分小程序内部多个子商户。
    """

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
    """预取消配送单的请求参数.

    Attributes:
        shop_id: 商家id， 由配送公司分配的appkey。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成。
        delivery_id: 快递公司ID。
        waybill_id: 配送单id。
        cancel_reason_id: 取消原因Id。
        cancel_reason: 取消原因。
        shop_no: 商家门店编号，在配送公司登记，闪送shop_no必填，值为店铺id。
        delivery_sign: 用配送公司提供的appSecret加密的校验串说明。
    """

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
    """模拟更新配送单状态的请求参数.

    Attributes:
        shop_id: 商家id。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成。
        order_status: 配送状态，详见下文。
        action_time: 状态变更时间点，Unix秒级时间戳。
        action_msg: 附加信息。
        delivery_sign: 用配送公司提供的appSecret加密的校验串说明。
    """

    shop_id: str = Field(alias="shopid", description="商家id。")
    shop_order_id: str = Field(description="唯一标识订单的 ID，由商户生成。")
    order_status: int = Field(description="配送状态，详见下文。")
    action_time: int = Field(description="状态变更时间点，Unix秒级时间戳。")
    action_msg: Optional[str] = Field(None, description="附加信息。")
    delivery_sign: str = Field(
        description="用配送公司提供的appSecret加密的校验串说明。"
    )


class ReorderRequest(BaseRequest):
    """重新下单的请求参数.

    Attributes:
        shop_id: 商家id，由配送公司分配的appkey。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成, 不超过128字节。
        delivery_id: 配送公司ID。
        open_id: 下单用户的openid。
        sender: 发件人信息，顺丰同城急送必须填写，美团配送、达达、闪送，若传了shop_no的值可不填该字段。
        receiver: 收件人信息。
        cargo: 货物信息。
        order_info: 订单信息。
        shop: 商品信息，会展示到物流通知消息中。
        delivery_token: 预下单接口返回的参数，配送公司可保证在一段时间内运费不变。
        delivery_sign: 用配送公司提供的appSecret加密的校验串说明。
        shop_no: 商家门店编号，在配送公司登记，如果只有一个门店，美团闪送必填, 值为店铺id。
        sub_biz_id: 子商户id，区分小程序内部多个子商户。
    """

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
