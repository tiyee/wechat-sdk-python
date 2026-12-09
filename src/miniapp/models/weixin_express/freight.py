from typing import List, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class DeliveryPlaceFields(RequestFields, total=False):
    province: Optional[str]
    city: Optional[str]
    county: Optional[str]
    address: Optional[str]


class GoodsListFields(RequestFields, total=False):
    name: Optional[str]
    url: Optional[str]


class ProductInfoFields(RequestFields, total=False):
    order_path: Optional[str]
    goods_list: Optional[list[GoodsListFields]]


class InsuranceFreightApplyPayResponse(BaseResponse):
    pay_url: Optional[str] = Field(None, description="充值链接")


class InsuranceFreightClaimResponse(BaseResponse):
    report_no: Optional[str] = Field(None, description="理赔报案号，成功申请理赔时返回")
    is_home_pick_up: Optional[JSONNumber] = Field(None, description="是否上门取件")


class InsuranceFreightCreateChargeIdResponse(BaseResponse):
    order_id: Optional[int] = Field(None, description="充值订单id")


class InsuranceFreightCreateOrderResponse(BaseResponse):
    policy_no: Optional[str] = Field(None, description="保单号")
    insurance_end_date: Optional[str] = Field(
        None, description="保险止期，格式: yyyy-mm-dd hh24:mi:ss"
    )
    estimate_amount: Optional[int] = Field(
        None, description="保险公司预估理赔金额，单位： 分"
    )
    premium: Optional[int] = Field(None, description="保费，单位： 分")


class InsuranceFreightGetOrderListList(BaseResponse):
    order_no: Optional[str] = Field(None, description="微信支付单号")
    policy_no: Optional[str] = Field(None, description="保单号")
    report_no: Optional[str] = Field(None, description="理赔报案号")
    delivery_no: Optional[str] = Field(None, description="发货运单号")
    refund_delivery_no: Optional[str] = Field(None, description="退款运单号")
    premium: Optional[int] = Field(None, description="保费（单位：分 ）")
    estimate_amount: Optional[int] = Field(
        None, description="预估理赔金额（单位：分 ）"
    )
    status: Optional[int] = Field(None, description="保单状态")
    pay_fail_reason: Optional[str] = Field(None, description="理赔打款失败原因")
    pay_finish_time: Optional[int] = Field(None, description="理赔款打给用户的时间")
    is_home_pick_up: Optional[JSONNumber] = Field(None, description="是否上门取件")
    insurance_end_date: Optional[str] = Field(None, description="保险截止日期")


class InsuranceFreightGetOrderListResponse(BaseResponse):
    total: Optional[int] = Field(None, description="总数")
    list: Optional[List[InsuranceFreightGetOrderListList]] = Field(
        None, description="保单列表"
    )


class InsuranceFreightGetPayOrderListList(BaseResponse):
    order_id: Optional[int] = Field(None, description="充值单号")
    order_status: Optional[int] = Field(None, description="订单状态")
    total_price: Optional[int] = Field(None, description="充值金额")
    create_time: Optional[int] = Field(None, description="订单创建时间")
    pay_time: Optional[int] = Field(None, description="支付时间")
    can_refund: Optional[Union[JSONNumber, bool]] = Field(
        None, description="是否可以退款"
    )
    refund_time: Optional[int] = Field(None, description="退款时间")
    refund_status: Optional[int] = Field(None, description="退款状态")
    refund_amt: Optional[JSONNumber] = Field(None, description="退款金额")


class InsuranceFreightGetPayOrderListResponse(BaseResponse):
    total: Optional[int] = Field(None, description="总数")
    list: Optional[List[InsuranceFreightGetPayOrderListList]] = Field(
        None, description="充值订单列表"
    )


class InsuranceFreightGetSummaryResponse(BaseResponse):
    total: Optional[int] = Field(None, description="投保总数")
    claim_num: Optional[int] = Field(None, description="理赔总数")
    claim_succ_num: Optional[int] = Field(None, description="理赔成功数")
    premium: Optional[int] = Field(None, description="当前保费，单位: 分")
    funds: Optional[int] = Field(None, description="当前账号余额，单位: 分")
    need_close: Optional[bool] = Field(
        None, description="是否不能投保，系统安全原因不能投保"
    )


class InsuranceFreightQueryOpenResponse(BaseResponse):
    is_open: Optional[JSONNumber] = Field(None, description="是否开通")


class InsuranceFreightApplyPayRequest(BaseRequest):
    order_id: int = Field(
        description="充值订单id，与申请充值订单号保持一致，js等语言防止精度错误传string。"
    )


class InsuranceFreightClaimRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="买家openid，与投保保持一致。")
    order_no: str = Field(description="微信支付单号，与投保保持一致。")
    refund_delivery_no: str = Field(description="退款运单号，理赔退款运单号唯一。")
    refund_company: str = Field(description="退款快递公司。")


class InsuranceFreightCreateChargeIdRequest(BaseRequest):
    quota: int = Field(description="充值金额，单位：分。")


class InsuranceFreightCreateOrderRequest(BaseRequest):
    open_id: str = Field(
        alias="openid", description="买家openid，必须和理赔openid一致。"
    )
    order_no: str = Field(description="微信支付单号，一个微信支付单号只能投保一次。")
    pay_time: int = Field(description="微信支付时间，秒级时间戳，时间误差3天内。")
    pay_amount: int = Field(description="微信支付金额（单位：分）。")
    delivery_no: str = Field(description="发货运单号。")
    delivery_place: RequestObject[DeliveryPlaceFields] = Field(description="发货地址。")
    receipt_place: JSONObject = Field(
        description="收货地址对象，必填 province（省）、city（市）、county（区县）和 address（详细地址），均为字符串。"
    )
    product_info: RequestObject[ProductInfoFields] = Field(
        description="投保订单信息，用于微信下发投保和理赔通知给用户，用户点击可查看投保订单，点击订单可跳回商家小程序。"
    )


class InsuranceFreightGetOrderListRequest(BaseRequest):
    open_id: Optional[str] = Field(
        None, alias="openid", description="买家openid，与投保理赔保持一致。"
    )
    order_no: Optional[str] = Field(
        None, description="微信支付单号，与投保理赔保持一致。"
    )
    policy_no: Optional[str] = Field(None, description="保单号。")
    report_no: Optional[str] = Field(None, description="理赔报案号。")
    delivery_no: Optional[str] = Field(None, description="发货运单号。")
    refund_delivery_no: Optional[str] = Field(None, description="退款运单号。")
    begin_time: Optional[int] = Field(None, description="查询开始时间，秒级时间戳。")
    end_time: Optional[int] = Field(None, description="查询结束时间，秒级时间戳。")
    status_list: Optional[List[int]] = Field(None, description="保单状态。")
    offset: Optional[int] = Field(None, description="分页offset。")
    limit: Optional[int] = Field(
        100, le=100, description="分页limit（默认为100，最大为100）。"
    )
    sort_direct: Optional[int] = Field(None, description="排序方式。")


class InsuranceFreightGetPayOrderListRequest(BaseRequest):
    status_list: List[int] = Field(description="订单状态。")
    offset: Optional[int] = Field(None, description="分页offset。")
    limit: Optional[int] = Field(None, description="分页limit。")


class InsuranceFreightGetSummaryRequest(BaseRequest):
    begin_time: int = Field(description="查询开始时间。")
    end_time: int = Field(description="查询结束时间戳，秒级时间戳。")


class InsuranceFreightUpdateNotifyFundsRequest(BaseRequest):
    notify_funds: int = Field(description="通知金额，单位为分。填 0 表示关闭金额通知。")
