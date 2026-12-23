"""微信小店团长与供货商余额的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetBalanceResponse(BaseResponse):
    """获取机构账户余额的响应数据.

    Attributes:
        available_amount: 可提现余额（分）。
        pending_amount: 待结算余额（分）。
    """

    available_amount: Optional[JSONNumber] = Field(None, description="可提现余额（分）")
    pending_amount: Optional[JSONNumber] = Field(None, description="待结算余额（分）")


class GetFundsFlowDetailFundsFlow(BaseResponse):
    """流水信息.

    Attributes:
        flow_id: 流水id。
        funds_type: 资金类型，1：提现，2：分账，3：联盟技术服务费，4：分账回退。
        amount: 流水金额 单位：分。
        balance: 余额 单位：分。
        bookkeeping_time: 记账时间。
        remark: 备注。
        order_id: 关联订单号。
        withdraw_id: 关联提现单号。
    """

    flow_id: Optional[str] = Field(None, description="流水id")
    funds_type: Optional[int] = Field(
        None, description="资金类型，1：提现，2：分账，3：联盟技术服务费，4：分账回退"
    )
    amount: Optional[int] = Field(None, description="流水金额 单位：分")
    balance: Optional[int] = Field(None, description="余额 单位：分")
    bookkeeping_time: Optional[str] = Field(None, description="记账时间")
    remark: Optional[str] = Field(None, description="备注")
    order_id: Optional[str] = Field(None, description="关联订单号")
    withdraw_id: Optional[str] = Field(None, description="关联提现单号")


class GetFundsFlowDetailResponse(BaseResponse):
    """获取资金流水详情的响应数据.

    Attributes:
        funds_flow: 流水信息。
    """

    funds_flow: Optional[GetFundsFlowDetailFundsFlow] = Field(
        None, description="流水信息"
    )


class GetFundsFlowListResponse(BaseResponse):
    """获取资金流水列表的响应数据.

    Attributes:
        flow_ids: 流水单号列表。
        has_more: 是否还有下一页。
        next_key: 分页参数，深翻页时使用。
    """

    flow_ids: Optional[list[str]] = Field(None, description="流水单号列表")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    next_key: Optional[str] = Field(None, description="分页参数，深翻页时使用")


class GetFundsFlowDetailRequest(BaseRequest):
    """获取资金流水详情的请求参数.

    Attributes:
        flow_id: 流水id。
    """

    flow_id: str = Field(description="流水id。")


class GetFundsFlowListRequest(BaseRequest):
    """获取资金流水列表的请求参数.

    Attributes:
        page: 页码，从1开始。
        page_size: 页数，不填默认为10。
        next_key: 分页参数。
        start_time: 流水产生的开始时间。
        end_time: 流水产生的结束时间。
        funds_type: 资金类型, 1：提现，2：分账，3：联盟技术服务费，4：分账回退。
    """

    page: Optional[int] = Field(None, ge=1, description="页码，从1开始。")
    page_size: Optional[int] = Field(10, description="页数，不填默认为10。")
    next_key: Optional[str] = Field(None, description="分页参数。")
    start_time: Optional[int] = Field(None, description="流水产生的开始时间。")
    end_time: Optional[int] = Field(None, description="流水产生的结束时间。")
    funds_type: Optional[int] = Field(
        None, description="资金类型, 1：提现，2：分账，3：联盟技术服务费，4：分账回退。"
    )
