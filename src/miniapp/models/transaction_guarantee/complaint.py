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
    complaint_order_id: str = Field(
        alias="complaintOrderId", min_length=1, description="订单id"
    )


class GetOrderDetailComplaintOrderCustomerMaterial(BaseResponse):
    content: Optional[str] = Field(None, description="投诉内容")
    media_id_list: Optional[list[JSONValue]] = Field(
        None,
        alias="mediaIdList",
        description="投诉内容图片cdn(出于安全性考虑，目前该图片url有过期时间，如需查看图片，需每次重新调用该接口获取，防止图片过期导致无法查看)",
    )


class GetOrderDetailComplaintOrder(BaseResponse):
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
    return_id: Optional[str] = Field(None, alias="returnId", description="退货id")
    waybill_id: Optional[str] = Field(None, alias="waybillId", description="运单号")
    delivery_name: Optional[str] = Field(
        None, alias="deliveryName", description="运力公司"
    )
    order_status: Optional[JSONNumber] = Field(
        None, alias="orderStatus", description="运单状态"
    )


class GetOrderDetailResponse(BaseResponse):
    complaint_order: Optional[GetOrderDetailComplaintOrder] = Field(
        None, alias="complaintOrder", description="投诉订单信息"
    )
    item: Optional[GetOrderDetailItem] = Field(None, description="投诉进度")
    return_bill: Optional[GetOrderDetailReturnBill] = Field(
        None, alias="returnBill", description="退单信息"
    )


class BusiAppealRequest(BaseRequest):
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
    content: Optional[str] = Field(
        None, description="回应的内容（图片数组mediaIdList跟内容content二选一）。"
    )
    complaint_order_id: int = Field(alias="complaintOrderId", description="单号。")
    media_id_list: Optional[List[JSONValue]] = Field(
        None,
        alias="mediaIdList",
        description="图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。",
    )
