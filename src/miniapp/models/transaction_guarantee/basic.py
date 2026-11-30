from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetPenaltyListParams(BaseRequest):
    offset: int = Field(
        ge=0,
        description="获取从第offset条开始的limit条记录（序号从 0 开始），最大不超过总记录数",
    )
    limit: int = Field(
        ge=0,
        le=100,
        description="获取从第offset条开始的limit条记录（序号从 0 开始），最大不超过 100",
    )


class GetGuaranteeStatusResponse(BaseResponse):
    isActived: Optional[bool] = Field(None, description="是否激活交易保障标")
    msg: Optional[str] = Field(None, description="保障标状态相关信息")
    reasons: Optional[list[JSONValue]] = Field(None, description="未能开通保障标的原因")


class GetPenaltyListAppealList(BaseResponse):
    illegalOrderId: Optional[Union[JSONNumber, str]] = Field(
        None, description="扣分记录ID"
    )
    complaintOrderId: Optional[Union[JSONNumber, str]] = Field(
        None, description="投诉单ID"
    )
    illegalWording: Optional[str] = Field(None, description="违规行为")
    status: Optional[int] = Field(None, description="扣分记录状态")
    minusScore: Optional[JSONNumber] = Field(None, description="扣除分数")
    orderId: Optional[Union[JSONNumber, str]] = Field(None, description="订单号")
    illegalTime: Optional[JSONNumber] = Field(None, description="扣分记录创建时间")
    updateTime: Optional[JSONNumber] = Field(None, description="更新时间")


class GetPenaltyListResponse(BaseResponse):
    appealList: Optional[list[GetPenaltyListAppealList]] = Field(
        None, description="记录列表"
    )
    currentScore: Optional[JSONNumber] = Field(
        None, description="当前小程序的交易体验分"
    )
    totalNum: Optional[JSONNumber] = Field(None, description="当前小程序的总扣分记录数")
