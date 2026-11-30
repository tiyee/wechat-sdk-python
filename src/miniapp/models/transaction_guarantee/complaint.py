from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetOrderDetailParams(BaseRequest):
    complaintOrderId: str = Field(min_length=1, description="订单id")


class GetOrderDetailComplaintOrderCustomerMaterial(BaseResponse):
    content: Optional[str] = Field(None, description="投诉内容")
    mediaIdList: Optional[list[JSONValue]] = Field(
        None,
        description="投诉内容图片cdn(出于安全性考虑，目前该图片url有过期时间，如需查看图片，需每次重新调用该接口获取，防止图片过期导致无法查看)",
    )


class GetOrderDetailComplaintOrder(BaseResponse):
    complaintOrderId: Optional[str] = Field(None, description="订单id")
    openid: Optional[str] = Field(None, description="用户的openid")
    createTime: Optional[JSONNumber] = Field(None, description="投诉发起时间")
    phoneNumber: Optional[JSONNumber] = Field(None, description="联系方式")
    type: Optional[int] = Field(None, description="投诉问题分类")
    status: Optional[int] = Field(None, description="投诉单状态")
    customerMaterial: Optional[GetOrderDetailComplaintOrderCustomerMaterial] = Field(
        None, description="投诉信息"
    )
    orderId: Optional[str] = Field(None, description="微信支付订单号")
    outTradeNo: Optional[str] = Field(None, description="商家订单号")
    productName: Optional[str] = Field(None, description="商品名称")
    payTime: Optional[JSONNumber] = Field(None, description="支付时间")
    totalCost: Optional[str] = Field(None, description="交易金额")
    expireTime: Optional[JSONNumber] = Field(
        None, description="投诉单当前状态到期时间,0为不存在"
    )
    headImgUrl: Optional[str] = Field(None, description="头像URL")
    nickName: Optional[str] = Field(None, description="微信昵称")
    appealState: Optional[JSONNumber] = Field(None, description="申诉状态")


class GetOrderDetailItem(BaseResponse):
    itemType: Optional[JSONNumber] = Field(None, description="投诉节点状态")
    time: Optional[int] = Field(None, description="时间")
    content: Optional[str] = Field(None, description="内容文本")
    mediaIdList: Optional[list[JSONValue]] = Field(None, description="图片cdn资源列表")
    phoneNumber: Optional[JSONNumber] = Field(None, description="手机号")
    blameResult: Optional[JSONNumber] = Field(
        None,
        description="itemType 为（31， 32）时，判断是否经过退货的描述， 1对应文案为待用户退货中，0则对应文案为待上传处理凭证",
    )
    nickName: Optional[str] = Field(None, description="操作者昵称")
    appealItemType: Optional[JSONNumber] = Field(
        None, description="处于申诉阶段节点的申诉状态"
    )


class GetOrderDetailReturnBill(BaseResponse):
    returnId: Optional[str] = Field(None, description="退货id")
    waybillId: Optional[str] = Field(None, description="运单号")
    deliveryName: Optional[str] = Field(None, description="运力公司")
    orderStatus: Optional[JSONNumber] = Field(None, description="运单状态")


class GetOrderDetailResponse(BaseResponse):
    complaintOrder: Optional[GetOrderDetailComplaintOrder] = Field(
        None, description="投诉订单信息"
    )
    item: Optional[GetOrderDetailItem] = Field(None, description="投诉进度")
    returnBill: Optional[GetOrderDetailReturnBill] = Field(None, description="退单信息")


class BusiAppealRequest(BaseRequest):
    content: Optional[str] = Field(
        None, description="回应的内容（图片数组mediaIdList跟内容content二选一）。"
    )
    complaintOrderId: int = Field(description="单号。")
    mediaIdList: Optional[List[JSONValue]] = Field(
        None,
        description="图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。",
    )


class RespondComplaintRequest(BaseRequest):
    content: Optional[str] = Field(
        None, description="回应的内容（图片数组mediaIdList跟内容content二选一）。"
    )
    complaintOrderId: int = Field(description="单号。")
    mediaIdList: Optional[List[JSONValue]] = Field(
        None,
        description="图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。",
    )
    bussiHandle: int = Field(description="操作：1是同意和解，2是拒绝和解。")


class SubmitRefundRequest(BaseRequest):
    content: Optional[str] = Field(
        None, description="回应的内容（图片数组mediaIdList跟内容content二选一）。"
    )
    complaintOrderId: int = Field(description="单号。")
    mediaIdList: Optional[List[JSONValue]] = Field(
        None,
        description="图片的id list 图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。",
    )
    acceptReturn: int = Field(description="确认是否收货（退货状态下必填）。")
    returnId: int = Field(
        description="退货单号，需要通过查询投诉单详情接口获取（退货状态下必填）。"
    )


class SupplyProofRequest(BaseRequest):
    content: Optional[str] = Field(
        None, description="回应的内容（图片数组mediaIdList跟内容content二选一）。"
    )
    complaintOrderId: int = Field(description="单号。")
    mediaIdList: Optional[List[JSONValue]] = Field(
        None,
        description="图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。",
    )
