"""小程序发货信息的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ...core.models import StatusResponse as StatusResponse


class AuditInfoFields(RequestFields, total=False):
    """提交审核的材料.

    Attributes:
        brand_name: 品牌名称。
        brand_type: 品牌类型。
        flagship_in_which_ec_platform: 旗舰店所在电商平台。
        ec_platform_proof_list: 电商平台证明材料列表。
        other_material_list: 其他材料列表。
        authority_certified_proof_list: 权威认证证明列表。
    """

    brand_name: Optional[str]
    brand_type: Optional[JSONNumber]
    flagship_in_which_ec_platform: Optional[str]
    ec_platform_proof_list: Optional[list[JSONValue]]
    other_material_list: Optional[list[JSONValue]]
    authority_certified_proof_list: Optional[list[JSONValue]]


class ApplicationFields(RequestFields, total=False):
    """申请品牌信息.

    Attributes:
        apply_for: 申请事项。
        audit_info: 申请品牌信息，当申请类型为知名品牌时必填。
    """

    apply_for: Optional[JSONNumber]
    audit_info: Optional[AuditInfoFields]


class PayTimeRangeFields(RequestFields, total=False):
    """支付时间所属范围的字段.

    Attributes:
        begin_time: 起始时间，时间戳形式，不填则视为从 0 开始。
    """

    begin_time: Optional[JSONNumber]


class MaterialListFields(RequestFields, total=False):
    """申请材料条目.

    Attributes:
        type: 类型。
        media_id: 素材 ID。
    """

    type: Optional[JSONNumber]
    media_id: Optional[str]


class OrderKeyFields(RequestFields, total=False):
    """合单订单的字段.

    Attributes:
        order_number_type: 订单单号类型，用于确认需要上传详情的订单。
        transaction_id: 原支付交易对应的微信订单号。
        mchid: 支付下单商户的商户号，由微信支付生成并下发。
        out_trade_no: 商户订单号。
    """

    order_number_type: Optional[JSONNumber]
    transaction_id: Optional[str]
    mchid: Optional[str]
    out_trade_no: Optional[str]


class ContactFields(RequestFields, total=False):
    """联系人信息.

    Attributes:
        consignor_contact: 寄件人联系方式。
        receiver_contact: 收件人联系方式。
    """

    consignor_contact: Optional[str]
    receiver_contact: Optional[str]


class ShippingListFields(RequestFields, total=False):
    """订单发货包裹的物流信息.

    Attributes:
        tracking_no: 物流跟踪号。
        express_company: 快递公司。
        item_desc: 条目说明。
        contact: 联系方式，当发货的物流公司为顺丰时，联系方式为必填，收件人或寄件人联系方式二选一。
    """

    tracking_no: Optional[str]
    express_company: Optional[str]
    item_desc: Optional[str]
    contact: Optional[ContactFields]


class SubOrdersFields(RequestFields, total=False):
    """子单物流详情条目.

    Attributes:
        order_key: 需要上传物流详情的子单订单，订单类型与合单订单保持一致。
        logistics_type: 物流类型。
        delivery_mode: 配送模式。
        is_all_delivered: 是否全部发货。
        shipping_list: 发货列表。
    """

    order_key: Optional[OrderKeyFields]
    logistics_type: Optional[JSONNumber]
    delivery_mode: Optional[JSONNumber]
    is_all_delivered: Optional[bool]
    shipping_list: Optional[list[ShippingListFields]]


class PayerFields(RequestFields, total=False):
    """支付者的字段.

    Attributes:
        openid: 用户在当前小程序的 OpenID。
    """

    openid: Optional[str]


class GetFamousBrandApplyStatusProgress(BaseResponse):
    """品牌申请进度的字段.

    Attributes:
        status: 品牌申请状态。
    """

    status: Optional[int] = Field(None, description="品牌申请状态")


class GetFamousBrandApplyStatusApplicationAuditInfo(BaseResponse):
    """申请品牌信息.

    Attributes:
        audit_reason: 审核原因，只有在审核驳回时才有值。
    """

    audit_reason: Optional[str] = Field(
        None, description="审核原因，只有在审核驳回时才有值"
    )


class GetFamousBrandApplyStatusApplication(BaseResponse):
    """申请品牌信息.

    Attributes:
        apply_for: 申请类型。
        audit_info: 申请品牌信息。
        status: 品牌申请状态。
    """

    apply_for: Optional[JSONNumber] = Field(None, description="申请类型")
    audit_info: Optional[GetFamousBrandApplyStatusApplicationAuditInfo] = Field(
        None, description="申请品牌信息"
    )
    status: Optional[int] = Field(None, description="品牌申请状态")


class GetFamousBrandApplyStatusResponse(BaseResponse):
    """小程序品牌申请状态查询的响应数据.

    Attributes:
        progress: 品牌申请进度。
        application: 申请品牌信息。
    """

    progress: Optional[GetFamousBrandApplyStatusProgress] = Field(
        None, description="品牌申请进度"
    )
    application: Optional[GetFamousBrandApplyStatusApplication] = Field(
        None, description="申请品牌信息"
    )


class GetOrderOrderShippingShippingListContact(BaseResponse):
    """联系方式的字段.

    Attributes:
        consignor_contact: 寄件人联系方式。
        receiver_contact: 收件人联系方式。
    """

    consignor_contact: Optional[str] = Field(None, description="寄件人联系方式")
    receiver_contact: Optional[str] = Field(None, description="收件人联系方式")


class GetOrderOrderShippingShippingList(BaseResponse):
    """查询订单返回的发货记录.

    Attributes:
        tracking_no: 物流单号，示例值: "323244567777"。
        express_company: 同城配送公司名或物流公司编码，快递公司ID，参见「获取运力 id 列表get_delivery_list」 示例值: "DHL"。
        goods_desc: 使用上传物流信息 API 录入的该物流信息的商品描述。
        upload_time: 该物流信息的上传时间，时间戳形式。
        contact: 联系方式。
    """

    tracking_no: Optional[str] = Field(
        None, description='物流单号，示例值: "323244567777"'
    )
    express_company: Optional[str] = Field(
        None,
        description='同城配送公司名或物流公司编码，快递公司ID，参见「获取运力 id 列表get_delivery_list」 示例值: "DHL"',
    )
    goods_desc: Optional[str] = Field(
        None, description="使用上传物流信息 API 录入的该物流信息的商品描述"
    )
    upload_time: Optional[int] = Field(
        None, description="该物流信息的上传时间，时间戳形式"
    )
    contact: Optional[GetOrderOrderShippingShippingListContact] = Field(
        None, description="联系方式"
    )


class GetOrderOrderShipping(BaseResponse):
    """发货信息.

    Attributes:
        delivery_mode: 发货模式。
        logistics_type: 物流模式。
        finish_shipping: 是否已完成全部发货。
        goods_desc: 在小程序后台发货信息录入页录入的商品描述。
        finish_shipping_count: 已完成全部发货的次数，未完成时为 0，完成时为 1，重新发货并完成后为 2。
        shipping_list: 物流信息列表，发货物流单列表，支持统一发货（单个物流单）和分拆发货（多个物流单）两种模式。
    """

    delivery_mode: Optional[JSONNumber] = Field(None, description="发货模式")
    logistics_type: Optional[int] = Field(None, description="物流模式")
    finish_shipping: Optional[bool] = Field(None, description="是否已完成全部发货")
    goods_desc: Optional[str] = Field(
        None, description="在小程序后台发货信息录入页录入的商品描述"
    )
    finish_shipping_count: Optional[int] = Field(
        None,
        description="已完成全部发货的次数，未完成时为 0，完成时为 1，重新发货并完成后为 2",
    )
    shipping_list: Optional[list[GetOrderOrderShippingShippingList]] = Field(
        None,
        description="物流信息列表，发货物流单列表，支持统一发货（单个物流单）和分拆发货（多个物流单）两种模式",
    )


class GetOrderOrder(BaseResponse):
    """支付单信息.

    Attributes:
        transaction_id: 原支付交易对应的微信订单号。
        merchant_id: 支付下单商户的商户号，由微信支付生成并下发。
        sub_merchant_id: 二级商户号。
        merchant_trade_no: 商户系统内部订单号，只能是数字、大小写字母INLINECODE_5且在同一个商户号下唯一。
        description: 以分号连接的该支付单的所有商品描述，当超过120字时自动截断并以 “...” 结尾。
        paid_amount: 支付单实际支付金额，整型，单位：分钱。
        open_id: 支付者openid。
        trade_create_time: 交易创建时间，时间戳形式。
        pay_time: 支付时间，时间戳形式。
        order_state: 订单状态枚举：(1) 待发货。
        in_complaint: 是否处在交易纠纷中。
        shipping: 发货信息。
    """

    transaction_id: Optional[str] = Field(
        None, description="原支付交易对应的微信订单号"
    )
    merchant_id: Optional[str] = Field(
        None, description="支付下单商户的商户号，由微信支付生成并下发"
    )
    sub_merchant_id: Optional[str] = Field(None, description="二级商户号")
    merchant_trade_no: Optional[str] = Field(
        None,
        description="商户系统内部订单号，只能是数字、大小写字母INLINECODE_5且在同一个商户号下唯一",
    )
    description: Optional[str] = Field(
        None,
        description="以分号连接的该支付单的所有商品描述，当超过120字时自动截断并以 “...” 结尾",
    )
    paid_amount: Optional[int] = Field(
        None, description="支付单实际支付金额，整型，单位：分钱"
    )
    open_id: Optional[str] = Field(None, alias="openid", description="支付者openid")
    trade_create_time: Optional[int] = Field(
        None, description="交易创建时间，时间戳形式"
    )
    pay_time: Optional[int] = Field(None, description="支付时间，时间戳形式")
    order_state: Optional[JSONNumber] = Field(
        None, description="订单状态枚举：(1) 待发货"
    )
    in_complaint: Optional[bool] = Field(None, description="是否处在交易纠纷中")
    shipping: Optional[GetOrderOrderShipping] = Field(None, description="发货信息")


class GetOrderResponse(BaseResponse):
    """查询订单发货状态的响应数据.

    Attributes:
        order: 支付单信息。
    """

    order: Optional[GetOrderOrder] = Field(None, description="支付单信息")


class GetOrderListOrderList(BaseResponse):
    """支付单信息条目.

    Attributes:
        transaction_id: 原支付交易对应的微信订单号。
        merchant_id: 支付下单商户的商户号，由微信支付生成并下发。
        sub_merchant_id: 二级商户号。
        merchant_trade_no: 商户系统内部订单号，只能是数字、大小写字母INLINECODE_5且在同一个商户号下唯一。
        description: 以分号连接的该支付单的所有商品描述，当超过120字时自动截断并以 “...” 结尾。
        paid_amount: 支付单实际支付金额，整型，单位：分钱。
        open_id: 支付者openid。
        trade_create_time: 交易创建时间，时间戳形式。
        pay_time: 支付时间，时间戳形式。
        order_state: 订单状态枚举：(1) 待发货。
        in_complaint: 是否处在交易纠纷中。
        shipping: 发货信息。
    """

    transaction_id: Optional[str] = Field(
        None, description="原支付交易对应的微信订单号"
    )
    merchant_id: Optional[str] = Field(
        None, description="支付下单商户的商户号，由微信支付生成并下发"
    )
    sub_merchant_id: Optional[str] = Field(None, description="二级商户号")
    merchant_trade_no: Optional[str] = Field(
        None,
        description="商户系统内部订单号，只能是数字、大小写字母INLINECODE_5且在同一个商户号下唯一",
    )
    description: Optional[str] = Field(
        None,
        description="以分号连接的该支付单的所有商品描述，当超过120字时自动截断并以 “...” 结尾",
    )
    paid_amount: Optional[int] = Field(
        None, description="支付单实际支付金额，整型，单位：分钱"
    )
    open_id: Optional[str] = Field(None, alias="openid", description="支付者openid")
    trade_create_time: Optional[int] = Field(
        None, description="交易创建时间，时间戳形式"
    )
    pay_time: Optional[int] = Field(None, description="支付时间，时间戳形式")
    order_state: Optional[JSONNumber] = Field(
        None, description="订单状态枚举：(1) 待发货"
    )
    in_complaint: Optional[bool] = Field(None, description="是否处在交易纠纷中")
    shipping: Optional[GetOrderOrderShipping] = Field(None, description="发货信息")


class GetOrderListResponse(BaseResponse):
    """查询订单列表的响应数据.

    Attributes:
        last_index: 翻页时使用。
        has_more: 是否还有下一页。
        order_list: 支付单信息列表。
    """

    last_index: Optional[str] = Field(None, description="翻页时使用")
    has_more: Optional[bool] = Field(None, description="是否还有更多支付单")
    order_list: Optional[Union[GetOrderListOrderList, list[GetOrderListOrderList]]] = (
        Field(None, description="支付单信息列表")
    )


class IsTradeManagedResponse(BaseResponse):
    """查询小程序是否已开通发货信息管理服务的响应数据.

    Attributes:
        is_trade_managed: 是否已开通小程序发货信息管理服务。
    """

    is_trade_managed: Optional[bool] = Field(
        None, description="是否已开通小程序发货信息管理服务"
    )


class IsTradeManagementConfirmationCompletedResponse(BaseResponse):
    """查询小程序是否已完成交易结算管理确认的响应数据.

    Attributes:
        completed: 是否已完成交易结算管理确认。
    """

    completed: Optional[bool] = Field(None, description="是否已完成交易结算管理确认")


class FamousBrandApplyRequest(BaseRequest):
    """品牌申请的请求参数.

    Attributes:
        application: 申请品牌信息。协议字段为 Application。
    """

    application: RequestObject[ApplicationFields] = Field(
        alias="Application", description="申请品牌信息。"
    )


class GetOrderRequest(BaseRequest):
    """查询订单发货状态的请求参数.

    Attributes:
        transaction_id: 原支付交易对应的微信订单号。
        merchant_id: 支付下单商户的商户号，由微信支付生成并下发。
        sub_merchant_id: 二级商户号。
        merchant_trade_no: 商户系统内部订单号，只能是数字、大小写字母INLINECODE_2且在同一个商户号下唯一。
    """

    transaction_id: Optional[str] = Field(
        None, description="原支付交易对应的微信订单号。"
    )
    merchant_id: Optional[str] = Field(
        None, description="支付下单商户的商户号，由微信支付生成并下发。"
    )
    sub_merchant_id: Optional[str] = Field(None, description="二级商户号。")
    merchant_trade_no: Optional[str] = Field(
        None,
        description="商户系统内部订单号，只能是数字、大小写字母INLINECODE_2且在同一个商户号下唯一。",
    )


class GetOrderListRequest(BaseRequest):
    """查询订单列表的请求参数.

    Attributes:
        pay_time_range: 支付时间所属范围。
        order_state: 订单状态枚举：(1) 待发货。
        open_id: 支付者openid。
        last_index: 翻页时使用，获取第一页时不用传入，如果查询结果中 has_more 字段为 true，则传入该次查询结果中返回的 last_index 字段可获取下一页。
        page_size: 翻页时使用，返回列表的长度，默认为100。
    """

    pay_time_range: Optional[RequestObject[PayTimeRangeFields]] = Field(
        None, description="支付时间所属范围。"
    )
    order_state: Optional[int] = Field(None, description="订单状态枚举：(1) 待发货。")
    open_id: Optional[str] = Field(None, alias="openid", description="支付者openid。")
    last_index: Optional[str] = Field(
        None,
        description="翻页时使用，获取第一页时不用传入，如果查询结果中 has_more 字段为 true，则传入该次查询结果中返回的 last_index 字段可获取下一页。",
    )
    page_size: Optional[int] = Field(
        100, description="翻页时使用，返回列表的长度，默认为100。"
    )


class IsTradeManagedRequest(BaseRequest):
    """查询小程序是否已开通发货信息管理服务的请求参数.

    Attributes:
        app_id: 待查询小程序的 appid，非服务商调用时仅能查询本账号。
    """

    app_id: str = Field(
        alias="appid",
        description="待查询小程序的 appid，非服务商调用时仅能查询本账号。",
    )


class IsTradeManagementConfirmationCompletedRequest(BaseRequest):
    """查询小程序是否已完成交易结算管理确认的请求参数.

    Attributes:
        app_id: 待查询小程序的 appid，非服务商调用时仅能查询本账号。
    """

    app_id: str = Field(
        alias="appid",
        description="待查询小程序的 appid，非服务商调用时仅能查询本账号。",
    )


class NotifyConfirmReceiveRequest(BaseRequest):
    """确认收货提醒的请求参数.

    Attributes:
        transaction_id: 原支付交易对应的微信订单号。
        merchant_id: 支付下单商户的商户号，由微信支付生成并下发。
        sub_merchant_id: 二级商户号。
        merchant_trade_no: 商户系统内部订单号，只能是数字、大小写字母INLINECODE_2且在同一个商户号下唯一。
        received_time: 快递签收时间，时间戳形式。
    """

    transaction_id: Optional[str] = Field(
        None, description="原支付交易对应的微信订单号。"
    )
    merchant_id: Optional[str] = Field(
        None, description="支付下单商户的商户号，由微信支付生成并下发。"
    )
    sub_merchant_id: Optional[str] = Field(None, description="二级商户号。")
    merchant_trade_no: Optional[str] = Field(
        None,
        description="商户系统内部订单号，只能是数字、大小写字母INLINECODE_2且在同一个商户号下唯一。",
    )
    received_time: int = Field(description="快递签收时间，时间戳形式。")


class OpSpecialOrderRequest(BaseRequest):
    """特殊发货报备的请求参数.

    Attributes:
        order_id: 需要特殊发货报备的订单号，可传入微信支付单号或商户单号。
        type: 特殊发货报备类型，1为预售商品订单，2为测试订单。
        delay_to: 预计发货时间的unix时间戳，type为1时必填，type为2可省略。
    """

    order_id: str = Field(
        description="需要特殊发货报备的订单号，可传入微信支付单号或商户单号。"
    )
    type: int = Field(description="特殊发货报备类型，1为预售商品订单，2为测试订单。")
    delay_to: Optional[int] = Field(
        None, description="预计发货时间的unix时间戳，type为1时必填，type为2可省略。"
    )


class SetMsgJumpPathRequest(BaseRequest):
    """消息跳转路径设置的请求参数.

    Attributes:
        path: 商户自定义跳转路径。
    """

    path: str = Field(description="商户自定义跳转路径。")


class SetWxaTradeTypeCgiRequest(BaseRequest):
    """小程序交易类型变更申请的请求参数.

    Attributes:
        trade_type: 申请变更后的目标交易类型。
        material_list: 申请材料列表，最多10个，其中视频最多3个。
        reason: 申请理由。
    """

    trade_type: int = Field(description="申请变更后的目标交易类型。")
    material_list: List[RequestObject[MaterialListFields]] = Field(
        max_length=10, description="申请材料列表，最多10个，其中视频最多3个。"
    )
    reason: str = Field(description="申请理由。")


class UploadCombinedShippingInfoRequest(BaseRequest):
    """发货信息合单录入的请求参数.

    Attributes:
        order_key: 合单订单，需要上传物流详情的合单订单，根据订单类型二选一。
        sub_orders: 子单物流详情。
        upload_time: 上传时间，用于标识请求的先后顺序 示例值: INLINECODE_2。
        payer: 支付者，支付者信息。
    """

    order_key: RequestObject[OrderKeyFields] = Field(
        description="合单订单，需要上传物流详情的合单订单，根据订单类型二选一。"
    )
    sub_orders: Optional[List[RequestObject[SubOrdersFields]]] = Field(
        None, description="子单物流详情。"
    )
    upload_time: str = Field(
        description="上传时间，用于标识请求的先后顺序 示例值: INLINECODE_2。"
    )
    payer: RequestObject[PayerFields] = Field(description="支付者，支付者信息。")


class UploadShippingInfoRequest(BaseRequest):
    """发货信息录入的请求参数.

    Attributes:
        order_key: 订单，需要上传物流信息的订单。
        logistics_type: 物流模式，发货方式枚举值：1、实体物流配送采用快递公司进行实体物流配送形式 2、同城配送 3、虚拟商品，虚拟商品，例如话费充值，点卡等，无实体配送形式 4、用户自提。
        delivery_mode: 发货模式，发货模式枚举值：1、UNIFIED_DELIVERY（统一发货）2、SPLIT_DELIVERY（分拆发货）。
        is_all_delivered: 分拆发货模式时必填，用于标识分拆发货模式下是否已全部发货完成，只有全部发货完成的情况下才会向用户推送发货完成通知。
        shipping_list: 物流信息列表，发货物流单列表，支持统一发货（单个物流单）和分拆发货（多个物流单）两种模式，多重性: [1, 15]。
        upload_time: 上传时间，用于标识请求的先后顺序 示例值: INLINECODE_2。
        payer: 支付者，支付者信息。
    """

    order_key: RequestObject[OrderKeyFields] = Field(
        description="订单，需要上传物流信息的订单。"
    )
    logistics_type: int = Field(
        description="物流模式，发货方式枚举值：1、实体物流配送采用快递公司进行实体物流配送形式 2、同城配送 3、虚拟商品，虚拟商品，例如话费充值，点卡等，无实体配送形式 4、用户自提。"
    )
    delivery_mode: int = Field(
        description="发货模式，发货模式枚举值：1、UNIFIED_DELIVERY（统一发货）2、SPLIT_DELIVERY（分拆发货）。"
    )
    is_all_delivered: Optional[bool] = Field(
        None,
        description="分拆发货模式时必填，用于标识分拆发货模式下是否已全部发货完成，只有全部发货完成的情况下才会向用户推送发货完成通知。",
    )
    shipping_list: List[RequestObject[ShippingListFields]] = Field(
        description="物流信息列表，发货物流单列表，支持统一发货（单个物流单）和分拆发货（多个物流单）两种模式，多重性: [1, 15]。"
    )
    upload_time: str = Field(
        description="上传时间，用于标识请求的先后顺序 示例值: INLINECODE_2。"
    )
    payer: RequestObject[PayerFields] = Field(description="支付者，支付者信息。")
