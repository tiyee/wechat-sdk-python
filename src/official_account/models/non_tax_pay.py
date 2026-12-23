"""公众号非税缴费的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ...core.models import StatusResponse as StatusResponse


class ItemsFields(RequestFields, total=False):
    """缴费子项目详情条目.

    Attributes:
        no: 编号。
        item_id: 条目 ID。
        item_name: 条目名称。
        overdue: 逾期信息。
        penalty: 违约金。
        fee: 费用。
    """

    no: Optional[JSONNumber]
    item_id: Optional[str]
    item_name: Optional[str]
    overdue: Optional[JSONNumber]
    penalty: Optional[JSONNumber]
    fee: Optional[JSONNumber]


class NonTaxGetOrderItems(BaseResponse):
    """缴费子项目详情条目.

    Attributes:
        no: 项目号，如1，2，3。
        item_id: 项目编码。
        item_name: 项目名称。
        overdue: 滞纳金（单位是分）。
        penalty: 加罚金额（单位是分）。
        fee: 金额（包含滞纳金和加罚金额，单位是分）。
    """

    no: Optional[JSONNumber] = Field(None, description="项目号，如1，2，3")
    item_id: Optional[str] = Field(None, description="项目编码")
    item_name: Optional[str] = Field(None, description="项目名称")
    overdue: Optional[JSONNumber] = Field(None, description="滞纳金（单位是分）")
    penalty: Optional[JSONNumber] = Field(None, description="加罚金额（单位是分）")
    fee: Optional[int] = Field(
        None, description="金额（包含滞纳金和加罚金额，单位是分）"
    )


class NonTaxGetOrderPartialRefundInfo(BaseResponse):
    """部分退款信息.

    Attributes:
        refund_order_id: 退款订单号。
        refund_reason: 退款原因。
        refund_fee: 退款金额（单位是分）。
        refund_finish_time: 退款完成时间（时间戳，单位是秒）。
        refund_out_id: 退款时传入的外部单号。
        refund_status: 退款状态;5：已退款;6：退款中。
    """

    refund_order_id: Optional[str] = Field(None, description="退款订单号")
    refund_reason: Optional[str] = Field(None, description="退款原因")
    refund_fee: Optional[int] = Field(None, description="退款金额（单位是分）")
    refund_finish_time: Optional[int] = Field(
        None, description="退款完成时间（时间戳，单位是秒）"
    )
    refund_out_id: Optional[str] = Field(None, description="退款时传入的外部单号")
    refund_status: Optional[int] = Field(
        None, description="退款状态;5：已退款;6：退款中"
    )


class NonTaxGetOrderNotifyHistoryNotifyDetail(BaseResponse):
    """通知详情条目.

    Attributes:
        notify_time: 通知时间（时间戳，单位是秒）。
        ret: 微信后台通知总返回码。
        ret_err_msg: 微信后台通知总返回信息。协议字段为 ret_errmsg。
        cost_time: 耗时（单位是毫秒）。
        wx_non_tax_str: 带在url参数上的一次请求的随机字符串。协议字段为 wxnontaxstr。
        status: 订单状态;3或4：支付成功;5：已退款。
        url: 第三方接收通知的url。
        err_code: 第三方返回码;0– 成功;210 – 数据格式错误;232 – 缴款通知书已缴费;236 – 不允许在该银行缴费;298 – 解密失败;299 – 系统错误;300 – 签名错误。协议字段为 errcode。
        err_msg: 第三方返回信息，如非空，为错误原因。协议字段为 errmsg。
        third_resp: 第三方的返回。
        third_resp_data: 第三方的返回解密出的data。
    """

    notify_time: Optional[int] = Field(None, description="通知时间（时间戳，单位是秒）")
    ret: Optional[JSONNumber] = Field(None, description="微信后台通知总返回码")
    ret_err_msg: Optional[str] = Field(
        None, alias="ret_errmsg", description="微信后台通知总返回信息"
    )
    cost_time: Optional[int] = Field(None, description="耗时（单位是毫秒）")
    wx_non_tax_str: Optional[str] = Field(
        None, alias="wxnontaxstr", description="带在url参数上的一次请求的随机字符串"
    )
    status: Optional[int] = Field(None, description="订单状态;3或4：支付成功;5：已退款")
    url: Optional[str] = Field(None, description="第三方接收通知的url")
    err_code: Optional[Union[int, str]] = Field(
        None,
        alias="errcode",
        description="第三方返回码;0– 成功;210 – 数据格式错误;232 – 缴款通知书已缴费;236 – 不允许在该银行缴费;298 – 解密失败;299 – 系统错误;300 – 签名错误",
    )
    err_msg: Optional[str] = Field(
        None, alias="errmsg", description="第三方返回信息，如非空，为错误原因"
    )
    third_resp: Optional[str] = Field(None, description="第三方的返回")
    third_resp_data: Optional[str] = Field(None, description="第三方的返回解密出的data")


class NonTaxGetOrderNotifyHistory(BaseResponse):
    """通知历史条目.

    Attributes:
        app_id: 第三方appid。
        name: 第三方名字。
        notify_detail: 通知详情（第一次和最后一次通知）。
        notify_cnt: 通知次数。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="第三方appid")
    name: Optional[str] = Field(None, description="第三方名字")
    notify_detail: Optional[
        Union[
            NonTaxGetOrderNotifyHistoryNotifyDetail,
            list[NonTaxGetOrderNotifyHistoryNotifyDetail],
        ]
    ] = Field(None, description="通知详情（第一次和最后一次通知）")
    notify_cnt: Optional[int] = Field(None, description="通知次数")


class NonTaxGetOrderResponse(BaseResponse):
    """查询一笔非税缴费订单的详情的响应数据.

    Attributes:
        app_id: 微信应用的 AppID。协议字段为 appid。
        open_id: 用户标识。协议字段为 openid。
        order_id: 订单号。
        create_time: 订单创建时间（时间戳，单位是秒）。
        pay_finish_time: 订单支付成功时间（时间戳，单位是秒）。
        desc: 描述（服务名称）。
        fee: 总金额(单位是分)。
        fee_type: 币种1：人民币2：美元。
        trans_id: 支付交易单号。
        status: 订单总状态1：还没支付;3或4：支付成功;5：已退款;6：退款中;12：超时未支付订单自动关闭（若部分退款只退了一部分金额）。
        bank_id: 银行id（由微信非税平台分配的全局唯一id）。
        bank_name: 银行名称。
        bank_account: 银行账号。
        refund_finish_time: 退款完成时间（时间戳，单位是秒）。
        refund_reason: 退款原因。
        refund_order_id: 退款订单号。
        refund_out_id: 退款时传入的外部单号。
        payment_notice_no: 缴费通知书编号（根据下单请求的参数返回）。
        order_no: 订单号。
        department_code: 执收单位编码。
        department_name: 执收单位名称。
        payment_notice_type: 通知书类型。
        region_code: 行政区划代码。
        items: 缴费子项目详情。
        bill_type_code: 票据类型编码。
        bill_no: 票据号码。
        payment_info_source: 应收款信息来源，1：财政2：委办局。
        partial_refund_info: 部分退款信息。
        notify_history: 通知历史。
        scene: 场景。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="微信应用的 AppID")
    open_id: Optional[str] = Field(None, alias="openid", description="用户标识")
    order_id: Optional[str] = Field(None, description="订单号")
    create_time: Optional[int] = Field(
        None, description="订单创建时间（时间戳，单位是秒）"
    )
    pay_finish_time: Optional[int] = Field(
        None, description="订单支付成功时间（时间戳，单位是秒）"
    )
    desc: Optional[str] = Field(None, description="描述（服务名称）")
    fee: Optional[int] = Field(None, description="总金额(单位是分)")
    fee_type: Optional[int] = Field(None, description="币种1：人民币2：美元")
    trans_id: Optional[str] = Field(None, description="支付交易单号")
    status: Optional[int] = Field(
        None,
        description="订单总状态1：还没支付;3或4：支付成功;5：已退款;6：退款中;12：超时未支付订单自动关闭（若部分退款只退了一部分金额",
    )
    bank_id: Optional[str] = Field(
        None, description="银行id（由微信非税平台分配的全局唯一id）"
    )
    bank_name: Optional[str] = Field(None, description="银行名称")
    bank_account: Optional[str] = Field(None, description="银行账号")
    refund_finish_time: Optional[int] = Field(
        None, description="退款完成时间（时间戳，单位是秒）"
    )
    refund_reason: Optional[str] = Field(None, description="退款原因")
    refund_order_id: Optional[str] = Field(None, description="退款订单号")
    refund_out_id: Optional[str] = Field(None, description="退款时传入的外部单号")
    payment_notice_no: Optional[str] = Field(
        None, description="缴费通知书编号（根据下单请求的参数返回）"
    )
    order_no: Optional[str] = Field(None, description="订单号")
    department_code: Optional[str] = Field(None, description="执收单位编码")
    department_name: Optional[str] = Field(None, description="执收单位名称")
    payment_notice_type: Optional[int] = Field(None, description="通知书类型")
    region_code: Optional[str] = Field(None, description="行政区划代码")
    items: Optional[Union[NonTaxGetOrderItems, list[NonTaxGetOrderItems]]] = Field(
        None, description="缴费子项目详情"
    )
    bill_type_code: Optional[str] = Field(None, description="票据类型编码")
    bill_no: Optional[str] = Field(None, description="票据号码")
    payment_info_source: Optional[JSONNumber] = Field(
        None, description="应收款信息来源，1：财政2：委办局"
    )
    partial_refund_info: Optional[NonTaxGetOrderPartialRefundInfo] = Field(
        None, description="部分退款信息"
    )
    notify_history: Optional[
        Union[NonTaxGetOrderNotifyHistory, list[NonTaxGetOrderNotifyHistory]]
    ] = Field(None, description="通知历史")
    scene: Optional[str] = Field(None, description="场景")


class NonTaxGetOrderListResponse(BaseResponse):
    """按条件查询非税缴费订单列表的响应数据.

    Attributes:
        order_id_list: 已下单的订单id列表。
        paid_order_id: 已支付的订单id。
    """

    order_id_list: Optional[list[str]] = Field(None, description="已下单的订单id列表")
    paid_order_id: Optional[str] = Field(None, description="已支付的订单id")


class NonTaxMicroPayResponse(BaseResponse):
    """使用付款码提交非税缴费刷卡支付，并获取支付结果的响应数据.

    Attributes:
        order_id: 订单号。
    """

    order_id: Optional[str] = Field(None, description="订单号")


class NonTaxQueryFeeResponse(BaseResponse):
    """查询非税缴费业务的应收信息的响应数据.

    Attributes:
        user_name: 用户姓名。
        fee: 总金额（单位是分）。
        items: 缴费子项目详情。
        payment_notice_no: 缴费通知书编号。
        department_code: 执收单位编码。
        department_name: 执收单位名称。
        payment_notice_type: 通知书类型。
        region_code: 行政区划代码。
        payment_notice_create_time: 缴费通知书创建时间（时间戳，单位是秒）。
        payment_expire_date: 限缴日期，格式YYYYMMDD。
    """

    user_name: Optional[str] = Field(None, description="用户姓名")
    fee: Optional[int] = Field(None, description="总金额（单位是分）")
    items: Optional[Union[NonTaxGetOrderItems, list[NonTaxGetOrderItems]]] = Field(
        None, description="缴费子项目详情"
    )
    payment_notice_no: Optional[str] = Field(None, description="缴费通知书编号")
    department_code: Optional[str] = Field(None, description="执收单位编码")
    department_name: Optional[str] = Field(None, description="执收单位名称")
    payment_notice_type: Optional[int] = Field(None, description="通知书类型")
    region_code: Optional[str] = Field(None, description="行政区划代码")
    payment_notice_create_time: Optional[int] = Field(
        None, description="缴费通知书创建时间（时间戳，单位是秒"
    )
    payment_expire_date: Optional[str] = Field(
        None, description="限缴日期，格式YYYYMMDD"
    )


class NonTaxRefundResponse(BaseResponse):
    """为指定的非税缴费订单发起退款的响应数据.

    Attributes:
        refund_order_id: 退款订单号。
    """

    refund_order_id: Optional[str] = Field(None, description="退款订单号")


class NonTaxUnifiedOrderResponse(BaseResponse):
    """为非税缴费业务创建支付订单的响应数据.

    Attributes:
        user_name: 用户姓名。
        fee: 总金额（单位是分）。
        items: 缴费子项目详情。
        payment_notice_no: 缴费通知书编号。
        department_code: 执收单位编码。
        department_name: 执收单位名称。
        payment_notice_type: 通知书类型。
        region_code: 行政区划代码。
        payment_notice_create_time: 缴费通知书创建时间（时间戳，单位是秒）。
        payment_expire_date: 限缴日期，格式YYYYMMDD。
    """

    user_name: Optional[str] = Field(None, description="用户姓名")
    fee: Optional[int] = Field(None, description="总金额（单位是分）")
    items: Optional[Union[NonTaxGetOrderItems, list[NonTaxGetOrderItems]]] = Field(
        None, description="缴费子项目详情"
    )
    payment_notice_no: Optional[str] = Field(None, description="缴费通知书编号")
    department_code: Optional[str] = Field(None, description="执收单位编码")
    department_name: Optional[str] = Field(None, description="执收单位名称")
    payment_notice_type: Optional[int] = Field(None, description="通知书类型")
    region_code: Optional[str] = Field(None, description="行政区划代码")
    payment_notice_create_time: Optional[int] = Field(
        None, description="缴费通知书创建时间（时间戳，单位是秒）"
    )
    payment_expire_date: Optional[str] = Field(
        None, description="限缴日期，格式YYYYMMDD"
    )


class NonTaxDownloadBillRequest(BaseRequest):
    """下载指定日期的非税缴费对账单的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        mch_id: 调用账号的商户号。
        bill_date: 对账单日期，格式：20170903。
        bill_type: ALL，返回当日所有订单信息，默认值。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    mch_id: str = Field(description="调用账号的商户号")
    bill_date: str = Field(description="对账单日期，格式：20170903。")
    bill_type: Optional[str] = Field(
        "ALL", description="ALL，返回当日所有订单信息，默认值。"
    )


class NonTaxGetOrderRequest(BaseRequest):
    """查询一笔非税缴费订单的详情的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        service_id: 服务id。
        order_id: 订单id。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    service_id: Optional[int] = Field(None, description="服务id。")
    order_id: str = Field(description="订单id。")


class NonTaxGetOrderListRequest(BaseRequest):
    """按条件查询非税缴费订单列表的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        region_code: 行政区划代码。
        department_code: 执收单位编码。
        payment_notice_no: 按缴费通知书编号筛选。本方法仅提供 payment_notice_no 作为单据筛选参数。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    region_code: str = Field(description="行政区划代码。")
    department_code: str = Field(description="执收单位编码。")
    payment_notice_no: Optional[str] = Field(
        None,
        description="按缴费通知书编号筛选。本方法仅提供 payment_notice_no 作为单据筛选参数。",
    )


class NonTaxMicroPayRequest(BaseRequest):
    """使用付款码提交非税缴费刷卡支付，并获取支付结果的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        bank_id: 银行id（由微信非税平台分配的全局唯一id），不指定时在已配置的银行列表中随机选择。
        bank_account: 清分银行账号（不使用清分机制的不用填）。
        mch_id: 调用账号的商户号。
        desc: 描述（服务名称）。
        fee: 总金额（单位是分）。
        user_name: 用户姓名。
        items: 缴费子项目详情。
        payment_notice_create_time: 缴款通知书创建时间（时间戳，单位是秒）。
        payment_expire_date: 限缴日期，格式YYYYMMDD。
        payment_notice_no: 缴费通知书编号，与 order_no 二选一。
        order_no: 订单号。
        department_code: 执收单位编码。
        department_name: 执收单位名称。
        payment_notice_type: 通知书类型。
        region_code: 行政区划代码。
        auth_code: 扫码支付授权码，设备读取用户微信中的条码或者二维码信息（注：用户刷卡条形码规则：18位纯数字，以10、11、12、13、14、15开头）。
        order_id: 订单号（之前请求有返回订单号则填上）。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    bank_id: Optional[str] = Field(
        None,
        description="银行id（由微信非税平台分配的全局唯一id），不指定时在已配置的银行列表中随机选择。",
    )
    bank_account: Optional[str] = Field(
        None, description="清分银行账号（不使用清分机制的不用填）。"
    )
    mch_id: Optional[str] = Field(None, description="调用账号的商户号")
    desc: str = Field(description="描述（服务名称）。")
    fee: int = Field(description="总金额（单位是分）。")
    user_name: Optional[str] = Field(None, description="用户姓名。")
    items: List[RequestObject[ItemsFields]] = Field(description="缴费子项目详情。")
    payment_notice_create_time: int = Field(
        description="缴款通知书创建时间（时间戳，单位是秒）。"
    )
    payment_expire_date: Optional[str] = Field(
        None, description="限缴日期，格式YYYYMMDD。"
    )
    payment_notice_no: Optional[str] = Field(
        None, description="缴费通知书编号，与 order_no 二选一。"
    )
    order_no: Optional[str] = Field(None, description="订单号。")
    department_code: str = Field(description="执收单位编码。")
    department_name: str = Field(description="执收单位名称。")
    payment_notice_type: Optional[int] = Field(None, description="通知书类型。")
    region_code: str = Field(description="行政区划代码。")
    auth_code: str = Field(
        description="扫码支付授权码，设备读取用户微信中的条码或者二维码信息（注：用户刷卡条形码规则：18位纯数字，以10、11、12、13、14、15开头）。"
    )
    order_id: Optional[str] = Field(
        None, description="订单号（之前请求有返回订单号则填上）。"
    )


class NonTaxMockNotificationRequest(BaseRequest):
    """向接入方发送模拟支付通知，供联调时验证通知处理逻辑的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        url: 接收通知的url。
        version: 协议版本号，默认为1。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    url: str = Field(description="接收通知的url。")
    version: int = Field(1, description="协议版本号，默认为1。")


class NonTaxMockQueryFeeRequest(BaseRequest):
    """模拟微信查询应收信息的请求，供接入方调试回调接口的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        url: 接收通知的url。
        version: 协议版本号，默认为1。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    url: str = Field(description="接收通知的url。")
    version: int = Field(1, description="协议版本号，默认为1。")


class NonTaxNotifyInconsistentOrderRequest(BaseRequest):
    """针对状态不一致且尚未通知成功的订单，再次触发支付通知的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        order_id: 订单号。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    order_id: str = Field(description="订单号。")


class NonTaxQueryFeeRequest(BaseRequest):
    """查询非税缴费业务的应收信息的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        service_id: 服务id。
        bank_id: 银行id（由微信非税平台分配的全局唯一id），不指定时在已配置的银行列表中随机选择。
        payment_notice_no: 缴费通知书编号。
        department_code: 执收单位编码。
        payment_notice_type: 通知书类型，1：普通通知书类型；2：处罚通知书类型。
        region_code: 行政区划代码。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    service_id: int = Field(description="服务id。")
    bank_id: Optional[str] = Field(
        None,
        description="银行id（由微信非税平台分配的全局唯一id），不指定时在已配置的银行列表中随机选择。",
    )
    payment_notice_no: str = Field(description="缴费通知书编号。")
    department_code: str = Field(description="执收单位编码。")
    payment_notice_type: Optional[int] = Field(
        None, description="通知书类型，1：普通通知书类型；2：处罚通知书类型。"
    )
    region_code: str = Field(description="行政区划代码。")


class NonTaxRefundRequest(BaseRequest):
    """为指定的非税缴费订单发起退款的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        order_id: 订单号。
        reason: 退款原因。
        refund_fee: 退款金额（单位是分），部分退款时必填。
        refund_out_id: 退款单号（每笔部分退款唯一），部分退款时必填。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    order_id: str = Field(description="订单号。")
    reason: str = Field(description="退款原因。")
    refund_fee: Optional[int] = Field(
        None, description="退款金额（单位是分），部分退款时必填。"
    )
    refund_out_id: Optional[str] = Field(
        None, description="退款单号（每笔部分退款唯一），部分退款时必填。"
    )


class NonTaxUnifiedOrderRequest(BaseRequest):
    """为非税缴费业务创建支付订单的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        service_id: 服务id。
        bank_id: 银行id（由微信非税平台分配的全局唯一id），不指定时在已配置的银行列表中随机选择。
        bank_account: 清分银行账号（不使用清分机制的不用填）。
        mch_id: 调用账号的商户号。
        open_id: 用户标识。协议字段为 openid。
        desc: 描述（服务名称）。
        fee: 总金额（单位是分）。
        return_url: 支付中间页支付完成后跳转的页面（小程序下单非必填，其他必填）。
        ip: 用户端ip。
        order_no: 订单号。
        payment_notice_no: 缴费通知书编号，与 order_no 二选一。
        department_code: 执收单位编码。
        department_name: 执收单位名称。
        payment_notice_type: 通知书类型。
        region_code: 行政区划代码。
        user_name: 用户姓名。
        items: 缴费子项目详情。
        payment_notice_create_time: 缴款通知书创建时间（时间戳，单位是秒）。
        payment_expire_date: 限缴日期，格式YYYYMMDD。
        scene: 场景。
        app_app_id: app的appid，app下单时必填。协议字段为 app_appid。
        trade_type: 默认是JSAPI类型，非微信浏览器的H5下单请填MWEB。
        auto_call_pay: 支付中间页/小程序是否自动调起支付。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    service_id: Optional[int] = Field(None, description="服务id。")
    bank_id: Optional[str] = Field(
        None,
        description="银行id（由微信非税平台分配的全局唯一id），不指定时在已配置的银行列表中随机选择。",
    )
    bank_account: Optional[str] = Field(
        None, description="清分银行账号（不使用清分机制的不用填）。"
    )
    mch_id: Optional[str] = Field(None, description="调用账号的商户号")
    open_id: Optional[str] = Field(None, alias="openid", description="用户标识。")
    desc: str = Field(description="描述（服务名称）。")
    fee: int = Field(description="总金额（单位是分）。")
    return_url: Optional[str] = Field(
        None,
        description="支付中间页支付完成后跳转的页面（小程序下单非必填，其他必填）。",
    )
    ip: str = Field(description="用户端ip。")
    order_no: Optional[str] = Field(None, description="订单号。")
    payment_notice_no: Optional[str] = Field(
        None, description="缴费通知书编号，与 order_no 二选一。"
    )
    department_code: str = Field(description="执收单位编码。")
    department_name: str = Field(description="执收单位名称。")
    payment_notice_type: Optional[int] = Field(None, description="通知书类型。")
    region_code: str = Field(description="行政区划代码。")
    user_name: Optional[str] = Field(None, description="用户姓名。")
    items: List[RequestObject[ItemsFields]] = Field(description="缴费子项目详情。")
    payment_notice_create_time: int = Field(
        description="缴款通知书创建时间（时间戳，单位是秒）。"
    )
    payment_expire_date: Optional[str] = Field(
        None, description="限缴日期，格式YYYYMMDD。"
    )
    scene: str = Field(description="场景。")
    app_app_id: Optional[str] = Field(
        None, alias="app_appid", description="app的appid，app下单时必填。"
    )
    trade_type: Optional[str] = Field(
        "JSAPI", description="默认是JSAPI类型，非微信浏览器的H5下单请填MWEB。"
    )
    auto_call_pay: Optional[bool] = Field(
        None, description="支付中间页/小程序是否自动调起支付。"
    )
