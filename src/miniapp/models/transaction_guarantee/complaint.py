"""小程序交易保障投诉的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ....core.models import StatusResponse as StatusResponse


class GetOrderDetailParams(BaseRequest):
    """查询投诉单详情的查询参数.

    Attributes:
        complaint_order_id: 订单id。协议字段为 complaintOrderId。
    """

    complaint_order_id: str = Field(
        alias="complaintOrderId", min_length=1, description="订单id"
    )


class GetOrderDetailComplaintOrderCustomerMaterial(BaseResponse):
    """投诉信息.

    Attributes:
        content: 投诉内容。
        media_id_list: 投诉内容图片cdn(出于安全性考虑，目前该图片url有过期时间，如需查看图片，需每次重新调用该接口获取，防止图片过期导致无法查看)。协议字段为 mediaIdList。
    """

    content: Optional[str] = Field(None, description="投诉内容")
    media_id_list: Optional[list[JSONValue]] = Field(
        None,
        alias="mediaIdList",
        description="投诉内容图片cdn(出于安全性考虑，目前该图片url有过期时间，如需查看图片，需每次重新调用该接口获取，防止图片过期导致无法查看)",
    )


class GetOrderDetailComplaintOrder(BaseResponse):
    """投诉订单信息.

    Attributes:
        complaint_order_id: 订单id。协议字段为 complaintOrderId。
        open_id: 用户的openid。
        create_time: 投诉发起时间。协议字段为 createTime。
        phone_number: 联系方式。协议字段为 phoneNumber。
        type: 投诉问题分类。
        status: 投诉单状态。
        customer_material: 投诉信息。协议字段为 customerMaterial。
        order_id: 微信支付订单号。协议字段为 orderId。
        out_trade_no: 商家订单号。协议字段为 outTradeNo。
        product_name: 商品名称。协议字段为 productName。
        pay_time: 支付时间。协议字段为 payTime。
        total_cost: 交易金额。协议字段为 totalCost。
        expire_time: 投诉单当前状态到期时间,0为不存在。协议字段为 expireTime。
        head_img_url: 头像URL。协议字段为 headImgUrl。
        nick_name: 微信昵称。协议字段为 nickName。
        appeal_state: 申诉状态。协议字段为 appealState。
    """

    complaint_order_id: Optional[str] = Field(
        None, alias="complaintOrderId", description="订单id"
    )
    open_id: Optional[str] = Field(None, alias="openid", description="用户的openid")
    create_time: Optional[JSONNumber] = Field(
        None, alias="createTime", description="投诉发起时间"
    )
    phone_number: Optional[JSONNumber] = Field(
        None, alias="phoneNumber", description="联系方式"
    )
    type: Optional[int] = Field(None, description="投诉问题分类")
    status: Optional[int] = Field(None, description="投诉单状态")
    customer_material: Optional[GetOrderDetailComplaintOrderCustomerMaterial] = Field(
        None, alias="customerMaterial", description="投诉信息"
    )
    order_id: Optional[str] = Field(None, alias="orderId", description="微信支付订单号")
    out_trade_no: Optional[str] = Field(
        None, alias="outTradeNo", description="商家订单号"
    )
    product_name: Optional[str] = Field(
        None, alias="productName", description="商品名称"
    )
    pay_time: Optional[JSONNumber] = Field(
        None, alias="payTime", description="支付时间"
    )
    total_cost: Optional[str] = Field(None, alias="totalCost", description="交易金额")
    expire_time: Optional[JSONNumber] = Field(
        None, alias="expireTime", description="投诉单当前状态到期时间,0为不存在"
    )
    head_img_url: Optional[str] = Field(None, alias="headImgUrl", description="头像URL")
    nick_name: Optional[str] = Field(None, alias="nickName", description="微信昵称")
    appeal_state: Optional[JSONNumber] = Field(
        None, alias="appealState", description="申诉状态"
    )


class GetOrderDetailItem(BaseResponse):
    """投诉进度的字段.

    Attributes:
        item_type: 投诉节点状态。协议字段为 itemType。
        time: 时间。
        content: 内容文本。
        media_id_list: 图片cdn资源列表。协议字段为 mediaIdList。
        phone_number: 手机号。协议字段为 phoneNumber。
        blame_result: itemType 为（31， 32）时，判断是否经过退货的描述， 1对应文案为待用户退货中，0则对应文案为待上传处理凭证。协议字段为 blameResult。
        nick_name: 操作者昵称。协议字段为 nickName。
        appeal_item_type: 处于申诉阶段节点的申诉状态。协议字段为 appealItemType。
    """

    item_type: Optional[JSONNumber] = Field(
        None, alias="itemType", description="投诉节点状态"
    )
    time: Optional[int] = Field(None, description="时间")
    content: Optional[str] = Field(None, description="内容文本")
    media_id_list: Optional[list[JSONValue]] = Field(
        None, alias="mediaIdList", description="图片cdn资源列表"
    )
    phone_number: Optional[JSONNumber] = Field(
        None, alias="phoneNumber", description="手机号"
    )
    blame_result: Optional[JSONNumber] = Field(
        None,
        alias="blameResult",
        description="itemType 为（31， 32）时，判断是否经过退货的描述， 1对应文案为待用户退货中，0则对应文案为待上传处理凭证",
    )
    nick_name: Optional[str] = Field(None, alias="nickName", description="操作者昵称")
    appeal_item_type: Optional[JSONNumber] = Field(
        None, alias="appealItemType", description="处于申诉阶段节点的申诉状态"
    )


class GetOrderDetailReturnBill(BaseResponse):
    """退单信息.

    Attributes:
        return_id: 退货id。协议字段为 returnId。
        waybill_id: 运单号。协议字段为 waybillId。
        delivery_name: 运力公司。协议字段为 deliveryName。
        order_status: 运单状态。协议字段为 orderStatus。
    """

    return_id: Optional[str] = Field(None, alias="returnId", description="退货id")
    waybill_id: Optional[str] = Field(None, alias="waybillId", description="运单号")
    delivery_name: Optional[str] = Field(
        None, alias="deliveryName", description="运力公司"
    )
    order_status: Optional[JSONNumber] = Field(
        None, alias="orderStatus", description="运单状态"
    )


class GetOrderDetailResponse(BaseResponse):
    """查询投诉单详情的响应数据.

    Attributes:
        complaint_order: 投诉订单信息。协议字段为 complaintOrder。
        item: 投诉进度。
        return_bill: 退单信息。协议字段为 returnBill。
    """

    complaint_order: Optional[GetOrderDetailComplaintOrder] = Field(
        None, alias="complaintOrder", description="投诉订单信息"
    )
    item: Optional[GetOrderDetailItem] = Field(None, description="投诉进度")
    return_bill: Optional[GetOrderDetailReturnBill] = Field(
        None, alias="returnBill", description="退单信息"
    )


class BusiAppealRequest(BaseRequest):
    """商家申诉的请求参数.

    Attributes:
        content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        complaint_order_id: 单号。协议字段为 complaintOrderId。
        media_id_list: 图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。
    """

    content: Optional[str] = Field(
        None, description="回应的内容（图片数组mediaIdList跟内容content二选一）。"
    )
    complaint_order_id: int = Field(alias="complaintOrderId", description="单号。")
    media_id_list: Optional[List[JSONValue]] = Field(
        None,
        alias="mediaIdList",
        description="图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。",
    )


class RespondComplaintRequest(BaseRequest):
    """商家回应投诉的请求参数.

    Attributes:
        content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        complaint_order_id: 单号。协议字段为 complaintOrderId。
        media_id_list: 图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。
        bussi_handle: 操作：1是同意和解，2是拒绝和解。协议字段为 bussiHandle。
    """

    content: Optional[str] = Field(
        None, description="回应的内容（图片数组mediaIdList跟内容content二选一）。"
    )
    complaint_order_id: int = Field(alias="complaintOrderId", description="单号。")
    media_id_list: Optional[List[JSONValue]] = Field(
        None,
        alias="mediaIdList",
        description="图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。",
    )
    bussi_handle: int = Field(
        alias="bussiHandle", description="操作：1是同意和解，2是拒绝和解。"
    )


class SubmitRefundRequest(BaseRequest):
    """商家提交退款凭证的请求参数.

    Attributes:
        content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        complaint_order_id: 单号。协议字段为 complaintOrderId。
        media_id_list: 图片的id list 图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。
        accept_return: 确认是否收货（退货状态下必填）。协议字段为 acceptReturn。
        return_id: 退货单号，需要通过查询投诉单详情接口获取（退货状态下必填）。协议字段为 returnId。
    """

    content: Optional[str] = Field(
        None, description="回应的内容（图片数组mediaIdList跟内容content二选一）。"
    )
    complaint_order_id: int = Field(alias="complaintOrderId", description="单号。")
    media_id_list: Optional[List[JSONValue]] = Field(
        None,
        alias="mediaIdList",
        description="图片的id list 图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。",
    )
    accept_return: int = Field(
        alias="acceptReturn", description="确认是否收货（退货状态下必填）。"
    )
    return_id: int = Field(
        alias="returnId",
        description="退货单号，需要通过查询投诉单详情接口获取（退货状态下必填）。",
    )


class SupplyProofRequest(BaseRequest):
    """商家补充凭证的请求参数.

    Attributes:
        content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        complaint_order_id: 单号。协议字段为 complaintOrderId。
        media_id_list: 图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。
    """

    content: Optional[str] = Field(
        None, description="回应的内容（图片数组mediaIdList跟内容content二选一）。"
    )
    complaint_order_id: int = Field(alias="complaintOrderId", description="单号。")
    media_id_list: Optional[List[JSONValue]] = Field(
        None,
        alias="mediaIdList",
        description="图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。",
    )
