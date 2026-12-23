"""小程序微信物流运费的数据模型."""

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
    """发货地址的字段.

    Attributes:
        province: 省份。
        city: 城市。
        county: 区县。
        address: 详细地址。
    """

    province: Optional[str]
    city: Optional[str]
    county: Optional[str]
    address: Optional[str]


class GoodsListFields(RequestFields, total=False):
    """商品清单中的条目.

    Attributes:
        name: 名称。
        url: 链接地址。
    """

    name: Optional[str]
    url: Optional[str]


class ProductInfoFields(RequestFields, total=False):
    """商品详情.

    Attributes:
        order_path: 订单页面路径。
        goods_list: 商品列表。
    """

    order_path: Optional[str]
    goods_list: Optional[list[GoodsListFields]]


class InsuranceFreightApplyPayResponse(BaseResponse):
    """申请支付的响应数据.

    Attributes:
        pay_url: 充值链接。
    """

    pay_url: Optional[str] = Field(None, description="充值链接")


class InsuranceFreightClaimResponse(BaseResponse):
    """无忧退理赔的响应数据.

    Attributes:
        report_no: 理赔报案号，成功申请理赔时返回。
        is_home_pick_up: 是否上门取件。
    """

    report_no: Optional[str] = Field(None, description="理赔报案号，成功申请理赔时返回")
    is_home_pick_up: Optional[JSONNumber] = Field(None, description="是否上门取件")


class InsuranceFreightCreateChargeIdResponse(BaseResponse):
    """申请充值订单号的响应数据.

    Attributes:
        order_id: 充值订单id。
    """

    order_id: Optional[int] = Field(None, description="充值订单id")


class InsuranceFreightCreateOrderResponse(BaseResponse):
    """发货时投保的响应数据.

    Attributes:
        policy_no: 保单号。
        insurance_end_date: 保险止期，格式: yyyy-mm-dd hh24:mi:ss。
        estimate_amount: 保险公司预估理赔金额，单位： 分。
        premium: 保费，单位： 分。
    """

    policy_no: Optional[str] = Field(None, description="保单号")
    insurance_end_date: Optional[str] = Field(
        None, description="保险止期，格式: yyyy-mm-dd hh24:mi:ss"
    )
    estimate_amount: Optional[int] = Field(
        None, description="保险公司预估理赔金额，单位： 分"
    )
    premium: Optional[int] = Field(None, description="保费，单位： 分")


class InsuranceFreightGetOrderListList(BaseResponse):
    """保单条目.

    Attributes:
        order_no: 微信支付单号。
        policy_no: 保单号。
        report_no: 理赔报案号。
        delivery_no: 发货运单号。
        refund_delivery_no: 退款运单号。
        premium: 保费（单位：分 ）。
        estimate_amount: 预估理赔金额（单位：分 ）。
        status: 保单状态。
        pay_fail_reason: 理赔打款失败原因。
        pay_finish_time: 理赔款打给用户的时间。
        is_home_pick_up: 是否上门取件。
        insurance_end_date: 保险截止日期。
    """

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
    """拉取保单信息的响应数据.

    Attributes:
        total: 总数。
        list: 保单列表。
    """

    total: Optional[int] = Field(None, description="总数")
    list: Optional[List[InsuranceFreightGetOrderListList]] = Field(
        None, description="保单列表"
    )


class InsuranceFreightGetPayOrderListList(BaseResponse):
    """充值订单条目.

    Attributes:
        order_id: 充值单号。
        order_status: 订单状态。
        total_price: 充值金额。
        create_time: 订单创建时间。
        pay_time: 支付时间。
        can_refund: 是否可以退款。
        refund_time: 退款时间。
        refund_status: 退款状态。
        refund_amt: 退款金额。
    """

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
    """拉取充值订单信息的响应数据.

    Attributes:
        total: 总数。
        list: 充值订单列表。
    """

    total: Optional[int] = Field(None, description="总数")
    list: Optional[List[InsuranceFreightGetPayOrderListList]] = Field(
        None, description="充值订单列表"
    )


class InsuranceFreightGetSummaryResponse(BaseResponse):
    """拉取理赔摘要的响应数据.

    Attributes:
        total: 投保总数。
        claim_num: 理赔总数。
        claim_succ_num: 理赔成功数。
        premium: 当前保费，单位: 分。
        funds: 当前账号余额，单位: 分。
        need_close: 是否不能投保，系统安全原因不能投保。
    """

    total: Optional[int] = Field(None, description="投保总数")
    claim_num: Optional[int] = Field(None, description="理赔总数")
    claim_succ_num: Optional[int] = Field(None, description="理赔成功数")
    premium: Optional[int] = Field(None, description="当前保费，单位: 分")
    funds: Optional[int] = Field(None, description="当前账号余额，单位: 分")
    need_close: Optional[bool] = Field(
        None, description="是否不能投保，系统安全原因不能投保"
    )


class InsuranceFreightQueryOpenResponse(BaseResponse):
    """查询开通状态的响应数据.

    Attributes:
        is_open: 是否开通。
    """

    is_open: Optional[JSONNumber] = Field(None, description="是否开通")


class InsuranceFreightApplyPayRequest(BaseRequest):
    """申请支付的请求参数.

    Attributes:
        order_id: 充值订单id，与申请充值订单号保持一致，js等语言防止精度错误传string。
    """

    order_id: int = Field(
        description="充值订单id，与申请充值订单号保持一致，js等语言防止精度错误传string。"
    )


class InsuranceFreightClaimRequest(BaseRequest):
    """无忧退理赔的请求参数.

    Attributes:
        open_id: 买家openid，与投保保持一致。
        order_no: 微信支付单号，与投保保持一致。
        refund_delivery_no: 退款运单号，理赔退款运单号唯一。
        refund_company: 退款快递公司。
    """

    open_id: str = Field(alias="openid", description="买家openid，与投保保持一致。")
    order_no: str = Field(description="微信支付单号，与投保保持一致。")
    refund_delivery_no: str = Field(description="退款运单号，理赔退款运单号唯一。")
    refund_company: str = Field(description="退款快递公司。")


class InsuranceFreightCreateChargeIdRequest(BaseRequest):
    """申请充值订单号的请求参数.

    Attributes:
        quota: 充值金额，单位：分。
    """

    quota: int = Field(description="充值金额，单位：分。")


class InsuranceFreightCreateOrderRequest(BaseRequest):
    """发货时投保的请求参数.

    Attributes:
        open_id: 买家openid，必须和理赔openid一致。
        order_no: 微信支付单号，一个微信支付单号只能投保一次。
        pay_time: 微信支付时间，秒级时间戳，时间误差3天内。
        pay_amount: 微信支付金额（单位：分）。
        delivery_no: 发货运单号。
        delivery_place: 发货地址。
        receipt_place: 收货地址对象，必填 province（省）、city（市）、county（区县）和 address（详细地址），均为字符串。
        product_info: 投保订单信息，用于微信下发投保和理赔通知给用户，用户点击可查看投保订单，点击订单可跳回商家小程序。
    """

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
    """拉取保单信息的请求参数.

    Attributes:
        open_id: 买家openid，与投保理赔保持一致。
        order_no: 微信支付单号，与投保理赔保持一致。
        policy_no: 保单号。
        report_no: 理赔报案号。
        delivery_no: 发货运单号。
        refund_delivery_no: 退款运单号。
        begin_time: 查询开始时间，秒级时间戳。
        end_time: 查询结束时间，秒级时间戳。
        status_list: 保单状态。
        offset: 分页offset。
        limit: 分页limit（默认为100，最大为100）。
        sort_direct: 排序方式。
    """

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
    """拉取充值订单信息的请求参数.

    Attributes:
        status_list: 订单状态。
        offset: 分页offset。
        limit: 分页limit。
    """

    status_list: List[int] = Field(description="订单状态。")
    offset: Optional[int] = Field(None, description="分页offset。")
    limit: Optional[int] = Field(None, description="分页limit。")


class InsuranceFreightGetSummaryRequest(BaseRequest):
    """拉取理赔摘要的请求参数.

    Attributes:
        begin_time: 查询开始时间。
        end_time: 查询结束时间戳，秒级时间戳。
    """

    begin_time: int = Field(description="查询开始时间。")
    end_time: int = Field(description="查询结束时间戳，秒级时间戳。")


class InsuranceFreightUpdateNotifyFundsRequest(BaseRequest):
    """设置保费告警余额的请求参数.

    Attributes:
        notify_funds: 通知金额，单位为分。填 0 表示关闭金额通知。
    """

    notify_funds: int = Field(description="通知金额，单位为分。填 0 表示关闭金额通知。")
