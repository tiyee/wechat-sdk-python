"""小程序交易保障基础服务的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ....core.models import StatusResponse as StatusResponse


class GetPenaltyListParams(BaseRequest):
    """获取小程序交易体验分违规记录的查询参数.

    Attributes:
        offset: 获取从第offset条开始的limit条记录（序号从 0 开始），最大不超过总记录数。
        limit: 获取从第offset条开始的limit条记录（序号从 0 开始），最大不超过 100。
    """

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
    """获取交易保障标状态的响应数据.

    Attributes:
        is_actived: 是否激活交易保障标。协议字段为 isActived。
        msg: 保障标状态相关信息。
        reasons: 未能开通保障标的原因。
    """

    is_actived: Optional[bool] = Field(
        None, alias="isActived", description="是否激活交易保障标"
    )
    msg: Optional[str] = Field(None, description="保障标状态相关信息")
    reasons: Optional[list[JSONValue]] = Field(None, description="未能开通保障标的原因")


class GetPenaltyListAppealList(BaseResponse):
    """记录条目.

    Attributes:
        illegal_order_id: 扣分记录ID。协议字段为 illegalOrderId。
        complaint_order_id: 投诉单ID。协议字段为 complaintOrderId。
        illegal_wording: 违规行为。协议字段为 illegalWording。
        status: 扣分记录状态。
        minus_score: 扣除分数。协议字段为 minusScore。
        order_id: 订单号。协议字段为 orderId。
        illegal_time: 扣分记录创建时间。协议字段为 illegalTime。
        update_time: 更新时间。协议字段为 updateTime。
    """

    illegal_order_id: Optional[Union[JSONNumber, str]] = Field(
        None, alias="illegalOrderId", description="扣分记录ID"
    )
    complaint_order_id: Optional[Union[JSONNumber, str]] = Field(
        None, alias="complaintOrderId", description="投诉单ID"
    )
    illegal_wording: Optional[str] = Field(
        None, alias="illegalWording", description="违规行为"
    )
    status: Optional[int] = Field(None, description="扣分记录状态")
    minus_score: Optional[JSONNumber] = Field(
        None, alias="minusScore", description="扣除分数"
    )
    order_id: Optional[Union[JSONNumber, str]] = Field(
        None, alias="orderId", description="订单号"
    )
    illegal_time: Optional[JSONNumber] = Field(
        None, alias="illegalTime", description="扣分记录创建时间"
    )
    update_time: Optional[JSONNumber] = Field(
        None, alias="updateTime", description="更新时间"
    )


class GetPenaltyListResponse(BaseResponse):
    """获取小程序交易体验分违规记录的响应数据.

    Attributes:
        appeal_list: 记录列表。协议字段为 appealList。
        current_score: 当前小程序的交易体验分。协议字段为 currentScore。
        total_num: 当前小程序的总扣分记录数。协议字段为 totalNum。
    """

    appeal_list: Optional[list[GetPenaltyListAppealList]] = Field(
        None, alias="appealList", description="记录列表"
    )
    current_score: Optional[JSONNumber] = Field(
        None, alias="currentScore", description="当前小程序的交易体验分"
    )
    total_num: Optional[JSONNumber] = Field(
        None, alias="totalNum", description="当前小程序的总扣分记录数"
    )
