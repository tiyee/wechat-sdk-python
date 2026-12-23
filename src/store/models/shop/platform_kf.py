"""微信小店平台客服的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ....core.models import StatusResponse as StatusResponse


class GetTicketClassConfigMchReplyOptionsConfListOptionList(BaseResponse):
    """可选回复配置条目.

    Attributes:
        option_id: 工单回复选项。
        option_name: 工单回复名称。
        is_must_description: 补充说明是否必填。
        is_must_urls: 图片/视频凭证是否必填。
        is_must_confer_time: 协商时间是否必填。
    """

    option_id: Optional[int] = Field(None, description="工单回复选项")
    option_name: Optional[str] = Field(None, description="工单回复名称")
    is_must_description: Optional[bool] = Field(None, description="补充说明是否必填")
    is_must_urls: Optional[bool] = Field(None, description="图片/视频凭证是否必填")
    is_must_confer_time: Optional[bool] = Field(None, description="协商时间是否必填")


class GetTicketClassConfigMchReplyOptionsConfList(BaseResponse):
    """分类配置条目.

    Attributes:
        ticket_class_type: 工单分类类型（目前只开放催发货一种类型）。
        ticket_class_name: 工单分类名称。
        option_list: 可选回复配置。
    """

    ticket_class_type: Optional[int] = Field(
        None, description="工单分类类型（目前只开放催发货一种类型）"
    )
    ticket_class_name: Optional[str] = Field(None, description="工单分类名称")
    option_list: Optional[
        list[GetTicketClassConfigMchReplyOptionsConfListOptionList]
    ] = Field(None, description="可选回复配置")


class GetTicketClassConfigMchReplyOptions(BaseResponse):
    """商家回复选项配置.

    Attributes:
        conf_list: 分类配置列表。
    """

    conf_list: Optional[list[GetTicketClassConfigMchReplyOptionsConfList]] = Field(
        None, description="分类配置列表"
    )


class GetTicketClassConfigResponse(BaseResponse):
    """查询工单分类配置的响应数据.

    Attributes:
        mch_reply_options: 商家回复选项配置。
    """

    mch_reply_options: Optional[GetTicketClassConfigMchReplyOptions] = Field(
        None, description="商家回复选项配置"
    )


class GetMchTicketListTicketItemListOrderInfoGoodsList(BaseResponse):
    """商品条目.

    Attributes:
        good_name: 商品名称。
        good_count: 商品数量。
        product_id: 商品 ID。
        sku_id: 商品 SKU ID。
        thumb_img: 商品缩略图 URL。
    """

    good_name: Optional[str] = Field(None, description="商品名称")
    good_count: Optional[int] = Field(None, description="商品数量")
    product_id: Optional[int] = Field(None, description="商品 ID")
    sku_id: Optional[int] = Field(None, description="商品 SKU ID")
    thumb_img: Optional[str] = Field(None, description="商品缩略图 URL")


class GetMchTicketListTicketItemListOrderInfo(BaseResponse):
    """订单信息.

    Attributes:
        order_id: 小店订单 ID。
        actual_price: 实付款，单位：分。
        goods_list: 商品列表。
    """

    order_id: Optional[str] = Field(None, description="小店订单 ID")
    actual_price: Optional[int] = Field(None, description="实付款，单位：分")
    goods_list: Optional[list[GetMchTicketListTicketItemListOrderInfoGoodsList]] = (
        Field(None, description="商品列表")
    )


class GetMchTicketListTicketItemListUserInfo(BaseResponse):
    """用户信息.

    Attributes:
        description: 用户问题描述。
    """

    description: Optional[str] = Field(None, description="用户问题描述")


class GetMchTicketListTicketItemListMerchantOperate(BaseResponse):
    """商户处理记录.

    Attributes:
        merchant_reply: 商家回复选项 ID，对应 OptionSet 中的 option_id。
        description: 商家补充说明。
        confer_time: 商家与用户协商的时间（Unix 时间戳，秒）。
    """

    merchant_reply: Optional[JSONNumber] = Field(
        None, description="商家回复选项 ID，对应 OptionSet 中的 option_id"
    )
    description: Optional[str] = Field(None, description="商家补充说明")
    confer_time: Optional[int] = Field(
        None, description="商家与用户协商的时间（Unix 时间戳，秒）"
    )


class GetMchTicketListTicketItemListPlatformOperate(BaseResponse):
    """平台处理记录.

    Attributes:
        audit_result: 平台审核结果（1：审核通过，协商一致支持用户，2：审核不通过，默认判支持用户，3：平台介入处理，判支持商家，4：平台接入处理，判支持用户，5：平台关闭工单）。
        reason: 对商家的说明（审核不通过原因）。
        is_agree: 用户是否认可。
        reply_description: 回复用户话术。
        platform_reply_time: 平台答复时间（Unix 时间戳，秒）。
    """

    audit_result: Optional[JSONNumber] = Field(
        None,
        description="平台审核结果（1：审核通过，协商一致支持用户，2：审核不通过，默认判支持用户，3：平台介入处理，判支持商家，4：平台接入处理，判支持用户，5：平台关闭工单）",
    )
    reason: Optional[str] = Field(None, description="对商家的说明（审核不通过原因）")
    is_agree: Optional[JSONNumber] = Field(None, description="用户是否认可")
    reply_description: Optional[str] = Field(None, description="回复用户话术")
    platform_reply_time: Optional[int] = Field(
        None, description="平台答复时间（Unix 时间戳，秒）"
    )


class GetMchTicketListTicketItemList(BaseResponse):
    """工单条目.

    Attributes:
        ticket_id: 商家工单 ID。
        ticket_class_type: 工单分类类型（当前仅支持「9:催发货」）。
        ticket_state: 工单状态(（1：待商家处理，2：待平台处理，3：已完结）)。
        ticket_begin_time: 工单开始时间（Unix 时间戳，秒）。
        ticket_deal_end_time: 工单处理截止时间（Unix 时间戳，秒)）。
        merchant_operate_time: 商户处理时间（Unix 时间戳，秒）。
        platform_operate_time: 平台处理时间（Unix 时间戳，秒）。
        description: 工单问题描述。
        order_id: 关联订单 ID。
        after_sale_id: 关联售后 ID。协议字段为 aftersale_id。
        platform_review_result: 平台审核结果（1：审核通过，协商一致支持用户，2：审核不通过，默认判支持用户，3：平台介入处理，判支持商家，4：平台接入处理，判支持用户，5：平台关闭工单）。
        order_info: 订单信息，见 OrderInfo 结构。
        user_info: 用户信息，见 UserInfo 结构。
        merchant_operate: 商户处理记录，见 MerchantOperate 结构。
        platform_operate: 平台处理记录，见 PlatformOperate 结构。
        create_time: 创建时间（Unix 时间戳，秒）。
        update_time: 更新时间（Unix 时间戳，秒）。
    """

    ticket_id: Optional[str] = Field(None, description="商家工单 ID")
    ticket_class_type: Optional[int] = Field(
        None, description="工单分类类型（当前仅支持「9:催发货」）"
    )
    ticket_state: Optional[JSONNumber] = Field(
        None, description="工单状态(（1：待商家处理，2：待平台处理，3：已完结）)"
    )
    ticket_begin_time: Optional[int] = Field(
        None, description="工单开始时间（Unix 时间戳，秒）"
    )
    ticket_deal_end_time: Optional[int] = Field(
        None, description="工单处理截止时间（Unix 时间戳，秒)"
    )
    merchant_operate_time: Optional[int] = Field(
        None, description="商户处理时间（Unix 时间戳，秒）"
    )
    platform_operate_time: Optional[int] = Field(
        None, description="平台处理时间（Unix 时间戳，秒）"
    )
    description: Optional[str] = Field(None, description="工单问题描述")
    order_id: Optional[str] = Field(None, description="关联订单 ID")
    after_sale_id: Optional[str] = Field(
        None, alias="aftersale_id", description="关联售后 ID"
    )
    platform_review_result: Optional[JSONNumber] = Field(
        None,
        description="平台审核结果（1：审核通过，协商一致支持用户，2：审核不通过，默认判支持用户，3：平台介入处理，判支持商家，4：平台接入处理，判支持用户，5：平台关闭工单）",
    )
    order_info: Optional[GetMchTicketListTicketItemListOrderInfo] = Field(
        None, description="订单信息，见 OrderInfo 结构"
    )
    user_info: Optional[GetMchTicketListTicketItemListUserInfo] = Field(
        None, description="用户信息，见 UserInfo 结构"
    )
    merchant_operate: Optional[GetMchTicketListTicketItemListMerchantOperate] = Field(
        None, description="商户处理记录，见 MerchantOperate 结构"
    )
    platform_operate: Optional[GetMchTicketListTicketItemListPlatformOperate] = Field(
        None, description="平台处理记录，见 PlatformOperate 结构"
    )
    create_time: Optional[int] = Field(None, description="创建时间（Unix 时间戳，秒）")
    update_time: Optional[int] = Field(None, description="更新时间（Unix 时间戳，秒）")


class GetMchTicketListResponse(BaseResponse):
    """获取商家工单列表的响应数据.

    Attributes:
        ticket_item_list: 工单列表。
        total: 工单总数。
    """

    ticket_item_list: Optional[list[GetMchTicketListTicketItemList]] = Field(
        None, description="工单列表"
    )
    total: Optional[int] = Field(None, description="工单总数")


class GetMchTicketDetailResponse(BaseResponse):
    """查询工单详情的响应数据.

    Attributes:
        merchant_ticket: 工单详细信息，结构同工单列表中的ticket_item_list中的元素。
    """

    merchant_ticket: Optional[dict[str, JSONValue]] = Field(
        None, description="工单详细信息，结构同工单列表中的ticket_item_list中的元素"
    )


class GetMchTicketListRequest(BaseRequest):
    """获取商家工单列表的请求参数.

    Attributes:
        ticket_state: 工单状态（1：待商家处理，2：待平台处理，3：已完结），不传则返回所有状态。
        ticket_class_type: 工单类型 (当前仅支持「9:催发货」)。
        search_ticket_id: 工单id、订单id，任意其一。
        search_start_time: 查询起始时间（Unix 时间戳，秒）-工单的创建时间。
        search_end_time: 查询结束时间（Unix 时间戳，秒）-工单的创建时间。
        sort_order_type: 排序方式（1：按创建时间排序，2：按工单截止时间升序）。
        limit: 每页数量，默认 10，最大建议不超过 50。
        start: 分页起始偏移量，从 0 开始。
    """

    ticket_state: Optional[int] = Field(
        None,
        description="工单状态（1：待商家处理，2：待平台处理，3：已完结），不传则返回所有状态。",
    )
    ticket_class_type: Optional[int] = Field(
        None, description="工单类型 (当前仅支持「9:催发货」)。"
    )
    search_ticket_id: Optional[str] = Field(
        None, description="工单id、订单id，任意其一。"
    )
    search_start_time: Optional[int] = Field(
        None, description="查询起始时间（Unix 时间戳，秒）-工单的创建时间。"
    )
    search_end_time: Optional[int] = Field(
        None, description="查询结束时间（Unix 时间戳，秒）-工单的创建时间。"
    )
    sort_order_type: Optional[int] = Field(
        None, description="排序方式（1：按创建时间排序，2：按工单截止时间升序）。"
    )
    limit: Optional[int] = Field(
        10, description="每页数量，默认 10，最大建议不超过 50。"
    )
    start: Optional[int] = Field(None, ge=0, description="分页起始偏移量，从 0 开始。")


class GetMchTicketDetailRequest(BaseRequest):
    """查询工单详情的请求参数.

    Attributes:
        ticket_id: 工单id。
    """

    ticket_id: str = Field(description="工单id。")


class OperateMchTicketRequest(BaseRequest):
    """商户处理商家工单的请求参数.

    Attributes:
        ticket_id: 工单 ID。
        reply_option: 回复选项 ID，对应查询工单分类配置接口返回的 option_id。
        description: 补充说明文字。
        confer_time: 商家与用户协商的时间（Unix 时间戳，秒）。
    """

    ticket_id: str = Field(description="工单 ID。")
    reply_option: int = Field(
        description="回复选项 ID，对应查询工单分类配置接口返回的 option_id。"
    )
    description: Optional[str] = Field(None, description="补充说明文字。")
    confer_time: Optional[int] = Field(
        None, description="商家与用户协商的时间（Unix 时间戳，秒）。"
    )
