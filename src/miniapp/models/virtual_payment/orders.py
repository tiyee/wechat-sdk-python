"""小程序虚拟支付订单的数据模型."""

from typing import Optional

from pydantic import Field, model_validator

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
)
from ....core.models import StatusResponse as StatusResponse


class CancelCurrencyPayResponse(BaseResponse):
    """代币支付退款的响应数据.

    Attributes:
        order_id: 退款订单号。
    """

    order_id: Optional[str] = Field(None, description="退款订单号")


class CurrencyPayResponse(BaseResponse):
    """扣减代币的响应数据.

    Attributes:
        order_id: 订单号。
        balance: 总余额，包括有价和赠送部分。
        used_present_amount: 使用赠送部分的代币数量。
    """

    order_id: Optional[str] = Field(None, description="订单号")
    balance: Optional[JSONNumber] = Field(
        None, description="总余额，包括有价和赠送部分"
    )
    used_present_amount: Optional[int] = Field(
        None, description="使用赠送部分的代币数量"
    )


class PresentCurrencyResponse(BaseResponse):
    """代币赠送的响应数据.

    Attributes:
        balance: 赠送后用户的代币余额。
        order_id: 赠送单号。
        present_balance: 用户收到的总赠送金额。
    """

    balance: Optional[JSONNumber] = Field(None, description="赠送后用户的代币余额")
    order_id: Optional[str] = Field(None, description="赠送单号")
    present_balance: Optional[JSONNumber] = Field(
        None, description="用户收到的总赠送金额"
    )


class QueryOrderOrder(BaseResponse):
    """订单信息.

    Attributes:
        order_id: 订单号。
        create_time: 创建时间。
        update_time: 更新时间。
        status: 当前状态。
        biz_type: 业务类型0-短剧。
        order_fee: 订单金额，单位分。
        coupon_fee: 订单优惠金额，单位分(暂无此字段)。
        paid_fee: 用户支付金额。
        order_type: 订单类型。
        refund_fee: 当类型为退款单时表示退款金额，单位分。
        paid_time: 支付/退款时间，unix秒级时间戳。
        provide_time: 发货时间。
        biz_meta: 订单创建时传的信息。
        env_type: 环境类型1-现网 2-沙箱。
        token: 下单时米大师返回的token。
        left_fee: 支付单类型时表示此单经过退款还剩余的金额，单位分。
        wx_order_id: 微信内部单号。
        channel_order_id: 渠道单号，为用户微信支付详情页面上的商户单号。
        wx_pay_order_id: 微信支付交易单号，为用户微信支付详情页面上的交易单号。协议字段为 wxpay_order_id。
        sett_time: 结算时间的秒级时间戳，大于0表示结算成功。
        sett_state: 结算状态0-未开始结算 1-结算中 2-结算成功 3-待结算（与0相同）。
        platform_fee_fen: 虚拟支付技术服务费，单位为分。
        cps_fee_fen: 公众号、视频号平台的cps服务费，单位为分。
    """

    order_id: Optional[str] = Field(None, description="订单号")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    status: Optional[int] = Field(None, description="当前状态")
    biz_type: Optional[int] = Field(None, description="业务类型0-短剧")
    order_fee: Optional[int] = Field(None, description="订单金额，单位分")
    coupon_fee: Optional[int] = Field(
        None, description="订单优惠金额，单位分(暂无此字段)"
    )
    paid_fee: Optional[int] = Field(None, description="用户支付金额")
    order_type: Optional[int] = Field(None, description="订单类型")
    refund_fee: Optional[int] = Field(
        None, description="当类型为退款单时表示退款金额，单位分"
    )
    paid_time: Optional[int] = Field(None, description="支付/退款时间，unix秒级时间戳")
    provide_time: Optional[int] = Field(None, description="发货时间")
    biz_meta: Optional[str] = Field(None, description="订单创建时传的信息")
    env_type: Optional[int] = Field(None, description="环境类型1-现网 2-沙箱")
    token: Optional[str] = Field(None, description="下单时米大师返回的token")
    left_fee: Optional[int] = Field(
        None, description="支付单类型时表示此单经过退款还剩余的金额，单位分"
    )
    wx_order_id: Optional[str] = Field(None, description="微信内部单号")
    channel_order_id: Optional[str] = Field(
        None, description="渠道单号，为用户微信支付详情页面上的商户单号"
    )
    wx_pay_order_id: Optional[str] = Field(
        None,
        alias="wxpay_order_id",
        description="微信支付交易单号，为用户微信支付详情页面上的交易单号",
    )
    sett_time: Optional[int] = Field(
        None, description="结算时间的秒级时间戳，大于0表示结算成功"
    )
    sett_state: Optional[JSONNumber] = Field(
        None, description="结算状态0-未开始结算 1-结算中 2-结算成功 3-待结算（与0相同）"
    )
    platform_fee_fen: Optional[int] = Field(
        None, description="虚拟支付技术服务费，单位为分"
    )
    cps_fee_fen: Optional[int] = Field(
        None, description="公众号、视频号平台的cps服务费，单位为分"
    )


class QueryOrderResponse(BaseResponse):
    """查询创建的订单的响应数据.

    Attributes:
        order: 订单信息。
    """

    order: Optional[QueryOrderOrder] = Field(None, description="订单信息")


class QueryOrderIdByIosOrderOrderInfoList(BaseResponse):
    """查询到的订单条目.

    Attributes:
        out_trade_no: 商家订单号。
        transaction_id: 平台交易单号。
        web_order_line_item_id: 苹果订阅支付单号（可选）。
        original_transaction_id: 原始平台交易单号。
        paid_time: 支付时间，秒级时间戳。
        paid_fee: 实付金额，单位为分。
        paid_currency: 实付币种。
    """

    out_trade_no: Optional[str] = Field(None, description="商家订单号")
    transaction_id: Optional[str] = Field(None, description="平台交易单号")
    web_order_line_item_id: Optional[str] = Field(
        None, description="苹果订阅支付单号（可选）"
    )
    original_transaction_id: Optional[str] = Field(None, description="原始平台交易单号")
    paid_time: Optional[str] = Field(None, description="支付时间，秒级时间戳")
    paid_fee: Optional[str] = Field(None, description="实付金额，单位为分")
    paid_currency: Optional[str] = Field(None, description="实付币种")


class QueryOrderIdByIosOrderResponse(BaseResponse):
    """查询苹果订单对应单号的响应数据.

    Attributes:
        order_info_list: 查询到的订单列表，可能为空数组。
    """

    order_info_list: Optional[list[QueryOrderIdByIosOrderOrderInfoList]] = Field(
        None, description="查询到的订单列表，可能为空数组"
    )


class QueryUserBalanceResponse(BaseResponse):
    """查询代币余额的响应数据.

    Attributes:
        balance: 代币总余额，包括有价和赠送部分。
        present_balance: 赠送账户的代币余额。
        sum_save: 累计有价货币充值数量。
        sum_present: 累计赠送无价货币数量。
        sum_balance: 历史总增加的代币金额。
        sum_cost: 历史总消耗代币金额。
        first_save_flag: 是否满足首充活动标记。0:不满足。1:满足。
    """

    balance: Optional[JSONNumber] = Field(
        None, description="代币总余额，包括有价和赠送部分"
    )
    present_balance: Optional[JSONNumber] = Field(
        None, description="赠送账户的代币余额"
    )
    sum_save: Optional[int] = Field(None, description="累计有价货币充值数量")
    sum_present: Optional[int] = Field(None, description="累计赠送无价货币数量")
    sum_balance: Optional[JSONNumber] = Field(None, description="历史总增加的代币金额")
    sum_cost: Optional[JSONNumber] = Field(None, description="历史总消耗代币金额")
    first_save_flag: Optional[bool] = Field(
        None, description="是否满足首充活动标记。0:不满足。1:满足"
    )


class RefundOrderResponse(BaseResponse):
    """启动订单退款任务的响应数据.

    Attributes:
        refund_order_id: 退款单号。
        refund_wx_order_id: 退款单的微信侧单号。
        pay_order_id: 该退款单对应的支付单单号。
        pay_wx_order_id: 该退款单对应的支付单微信侧单号。
    """

    refund_order_id: Optional[str] = Field(None, description="退款单号")
    refund_wx_order_id: Optional[str] = Field(None, description="退款单的微信侧单号")
    pay_order_id: Optional[str] = Field(None, description="该退款单对应的支付单单号")
    pay_wx_order_id: Optional[str] = Field(
        None, description="该退款单对应的支付单微信侧单号"
    )


class CancelCurrencyPayRequest(BaseRequest):
    """代币支付退款的请求参数.

    Attributes:
        open_id: 用户的openid。
        env: 0-正式环境 1-沙箱环境。
        user_ip: 用户ip，例如1.1.1.1。
        pay_order_id: 代币支付(调用currency_pay接口时)时传的order_id。
        order_id: 本次退款单的单号。
        amount: 退款金额。
    """

    open_id: str = Field(alias="openid", description="用户的openid。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")
    user_ip: str = Field(description="用户ip，例如1.1.1.1。")
    pay_order_id: str = Field(
        description="代币支付(调用currency_pay接口时)时传的order_id。"
    )
    order_id: str = Field(description="本次退款单的单号。")
    amount: int = Field(description="退款金额。")


class CurrencyPayRequest(BaseRequest):
    """扣减代币的请求参数.

    Attributes:
        open_id: 用户的openid。
        env: 0-正式环境 1-沙箱环境。
        user_ip: 用户ip，例如:1.1.1.1。
        amount: 支付的代币数量。
        order_id: 订单号。
        pay_item: 物品信息。协议字段为 payitem。
        remark: 备注。
    """

    open_id: Optional[str] = Field(None, alias="openid", description="用户的openid。")
    env: Optional[int] = Field(None, description="0-正式环境 1-沙箱环境。")
    user_ip: Optional[str] = Field(None, description="用户ip，例如:1.1.1.1。")
    amount: Optional[int] = Field(None, description="支付的代币数量。")
    order_id: Optional[str] = Field(None, description="订单号。")
    pay_item: Optional[str] = Field(None, alias="payitem", description="物品信息。")
    remark: Optional[str] = Field(None, description="备注。")


class NotifyProvideGoodsRequest(BaseRequest):
    """通知已发货完成的请求参数.

    Attributes:
        order_id: 下单时传的单号。
        wx_order_id: 微信内部单号(与order_id二选一)。
        env: 0-正式环境 1-沙箱环境。
    """

    order_id: Optional[str] = Field(None, description="下单时传的单号。")
    wx_order_id: Optional[str] = Field(
        None, description="微信内部单号(与order_id二选一)。"
    )
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class PresentCurrencyRequest(BaseRequest):
    """代币赠送的请求参数.

    Attributes:
        open_id: 用户的openid。
        env: 0-正式环境 1-沙箱环境。
        order_id: 赠送单号。
        amount: 赠送金额。
    """

    open_id: str = Field(alias="openid", description="用户的openid。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")
    order_id: str = Field(description="赠送单号。")
    amount: int = Field(description="赠送金额。")


class QueryOrderRequest(BaseRequest):
    """查询创建的订单的请求参数.

    Attributes:
        open_id: 用户的openid。
        env: 0-正式环境 1-沙箱环境。
        order_id: 创建的订单号。
        wx_order_id: 微信内部单号(与order_id二选一)。
    """

    open_id: str = Field(alias="openid", description="用户的openid。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")
    order_id: Optional[str] = Field(None, description="创建的订单号。")
    wx_order_id: Optional[str] = Field(
        None, description="微信内部单号(与order_id二选一)。"
    )


class QueryOrderIdByIosOrderRequest(BaseRequest):
    """查询苹果订单对应单号的请求参数.

    Attributes:
        ios_order_id: ios 订单侧订单号。
    """

    ios_order_id: str = Field(min_length=1, description="ios 订单侧订单号。")


class QueryUserBalanceRequest(BaseRequest):
    """查询代币余额的请求参数.

    Attributes:
        open_id: 用户的openid。
        env: 0-正式环境 1-沙箱环境。
        user_ip: 用户ip，例如:1.1.1.1。
    """

    open_id: str = Field(alias="openid", description="用户的openid。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")
    user_ip: str = Field(description="用户ip，例如:1.1.1.1。")


class RefundOrderRequest(BaseRequest):
    """启动订单退款任务的请求参数.

    Attributes:
        open_id: 下单时的用户openid。
        order_id: 下单时的单号，即jsapi接口传入的OutTradeNo，与wx_order_id字段二选一。
        wx_order_id: 支付单对应的微信侧单号，与order_id字段二选一。
        refund_order_id: 本次退款时需要传的单号，长度为[8,32]，字符只允许使用字母、数字、'_'、'-'。
        left_fee: 当前单剩余可退金额，单位分，可以通过调用query_order接口查到。
        refund_fee: 本次退款金额（分），必须大于 0 且不超过 left_fee。
        biz_meta: 商家自定义数据，传入后可在query_order接口查询时原样返回，长度需要[0,1024]。
        refund_reason: 退款原因：0 暂无描述，1 产品问题，2 售后问题，3 用户意愿，4 价格问题，5 其他。
        req_from: 退款来源，当前仅支持以下值 1-人工客服退款，即用户电话给客服，由客服发起退款流程 2-用户自己发起退款流程 3-其它。
        env: 0-正式环境 1-沙箱环境。
    """

    open_id: str = Field(alias="openid", description="下单时的用户openid。")
    order_id: Optional[str] = Field(
        None,
        description="下单时的单号，即jsapi接口传入的OutTradeNo，与wx_order_id字段二选一。",
    )
    wx_order_id: Optional[str] = Field(
        None, description="支付单对应的微信侧单号，与order_id字段二选一。"
    )
    refund_order_id: str = Field(
        min_length=8,
        max_length=32,
        description="本次退款时需要传的单号，长度为[8,32]，字符只允许使用字母、数字、'_'、'-'。",
    )
    left_fee: int = Field(
        description="当前单剩余可退金额，单位分，可以通过调用query_order接口查到。"
    )
    refund_fee: int = Field(
        gt=0, description="本次退款金额（分），必须大于 0 且不超过 left_fee。"
    )
    biz_meta: str = Field(
        max_length=1024,
        description="商家自定义数据，传入后可在query_order接口查询时原样返回，长度需要[0,1024]。",
    )
    refund_reason: str = Field(
        description="退款原因：0 暂无描述，1 产品问题，2 售后问题，3 用户意愿，4 价格问题，5 其他。"
    )
    req_from: str = Field(
        description="退款来源，当前仅支持以下值 1-人工客服退款，即用户电话给客服，由客服发起退款流程 2-用户自己发起退款流程 3-其它。"
    )
    env: int = Field(description="0-正式环境 1-沙箱环境。")

    @model_validator(mode="after")
    def check_refund_amount(self):
        """检查订单退款金额.

        Returns:
            通过校验的 RefundOrderRequest 实例。
        """
        if self.refund_fee > self.left_fee:
            raise ValueError("退款金额不能超过当前单剩余可退金额")
        return self
