"""微信支付商户服务消费者投诉的数据模型."""

from datetime import date
from typing import Optional

from pydantic import Field, model_validator

from ....core.models import (
    BaseRequest,
    BaseResponse,
    ISODateString,
    RequestFields,
    RequestObject,
)
from ....core.models import EmptyResponse as EmptyResponse


class MiniProgramJumpInfoFields(RequestFields, total=False):
    """跳转小程序信息.

    Attributes:
        appid: 应用 AppID。
        path: 页面路径。
        text: 文本内容。
    """

    appid: Optional[str]
    path: Optional[str]
    text: Optional[str]


class TextFields(RequestFields, total=False):
    """文本消息内容.

    Attributes:
        text: 文本内容。
        color: 颜色。
        is_bold: 是否加粗。
    """

    text: Optional[str]
    color: Optional[str]
    is_bold: Optional[bool]


class ImageFields(RequestFields, total=False):
    """图片消息内容.

    Attributes:
        media_id: 素材 ID。
        image_style_type: 图片样式类型。
    """

    media_id: Optional[str]
    image_style_type: Optional[str]


class RespondImmediateServiceMessageBlocksLinkActionMiniProgramJumpInfoFields(
    RequestFields, total=False
):
    """即时服务消息中的小程序跳转信息.

    Attributes:
        appid: 应用 AppID。
        path: 页面路径。
    """

    appid: Optional[str]
    path: Optional[str]


class MessageInfoFields(RequestFields, total=False):
    """消息内容与展示信息.

    Attributes:
        content: 正文内容。
        custom_data: 自定义数据。
    """

    content: Optional[str]
    custom_data: Optional[str]


class ActionFields(RequestFields, total=False):
    """用户操作配置.

    Attributes:
        action_type: 操作类型。
        jump_url: 跳转链接。
        mini_program_jump_info: 小程序跳转信息。
        message_info: 消息信息。
        action_id: 操作 ID。
    """

    action_type: Optional[str]
    jump_url: Optional[str]
    mini_program_jump_info: Optional[
        RespondImmediateServiceMessageBlocksLinkActionMiniProgramJumpInfoFields
    ]
    message_info: Optional[MessageInfoFields]
    action_id: Optional[str]


class InvalidInfoFields(RequestFields, total=False):
    """失效信息.

    Attributes:
        expired_time: 失效时间。
        multi_clickable: 是否允许重复点击。
    """

    expired_time: Optional[str]
    multi_clickable: Optional[bool]


class LinkFields(RequestFields, total=False):
    """链接及跳转目标.

    Attributes:
        text: 文本内容。
        action: 操作。
        invalid_info: 无效信息。
    """

    text: Optional[str]
    action: Optional[ActionFields]
    invalid_info: Optional[InvalidInfoFields]


class FaqsFields(RequestFields, total=False):
    """常见问题集合.

    Attributes:
        faq_id: 常见问题 ID。
        faq_title: 常见问题标题。
        action: 操作。
    """

    faq_id: Optional[str]
    faq_title: Optional[str]
    action: Optional[ActionFields]


class FaqListFields(RequestFields, total=False):
    """常见问题条目.

    Attributes:
        faqs: 常见问题集。
    """

    faqs: Optional[list[FaqsFields]]


class ButtonFields(RequestFields, total=False):
    """交互按钮.

    Attributes:
        text: 文本内容。
        action: 操作。
        invalid_info: 无效信息。
    """

    text: Optional[str]
    action: Optional[ActionFields]
    invalid_info: Optional[InvalidInfoFields]


class ButtonsFields(RequestFields, total=False):
    """按钮列表配置.

    Attributes:
        text: 文本内容。
        action: 操作。
    """

    text: Optional[str]
    action: Optional[ActionFields]


class ButtonGroupFields(RequestFields, total=False):
    """消息按钮组.

    Attributes:
        buttons: 按钮列表。
        button_layout: 按钮布局。
        invalid_info: 无效信息。
    """

    buttons: Optional[list[ButtonsFields]]
    button_layout: Optional[str]
    invalid_info: Optional[InvalidInfoFields]


class BlocksFields(RequestFields, total=False):
    """消息内容区块.

    Attributes:
        type: 类型。
        text: 文本内容。
        image: 图片。
        link: 链接。
        faq_list: 常见问题列表。
        button: 菜单按钮。
        button_group: 按钮组。
    """

    type: Optional[str]
    text: Optional[TextFields]
    image: Optional[ImageFields]
    link: Optional[LinkFields]
    faq_list: Optional[FaqListFields]
    button: Optional[ButtonFields]
    button_group: Optional[ButtonGroupFields]


class MessageFields(RequestFields, total=False):
    """消息内容.

    Attributes:
        blocks: 数据块列表。
        sender_identity: 发送人身份。
        custom_data: 自定义数据。
    """

    blocks: Optional[list[BlocksFields]]
    sender_identity: Optional[str]
    custom_data: Optional[str]


class GetComplaintsParams(BaseRequest):
    """查询投诉单列表的查询参数.

    Attributes:
        limit: 分页大小。
        offset: 分页开始位置。
        begin_date: 开始日期，格式为 YYYY-MM-DD。
        end_date: 结束日期，格式为 YYYY-MM-DD。
        complainted_mch_id: 被诉商户号。协议字段为 complainted_mchid。
    """

    limit: Optional[int] = Field(None, ge=1, le=50, description="分页大小")
    offset: Optional[int] = Field(None, ge=0, description="分页开始位置")
    begin_date: ISODateString = Field(description="开始日期，格式为 YYYY-MM-DD")
    end_date: ISODateString = Field(description="结束日期，格式为 YYYY-MM-DD")
    complainted_mch_id: Optional[str] = Field(
        None, alias="complainted_mchid", max_length=64, description="被诉商户号"
    )

    @model_validator(mode="after")
    def check_date_range(self):
        """校验投诉查询的结束日期与开始日期相差 0 至 30 天.

        Returns:
            通过校验的 GetComplaintsParams 实例。
        """
        days = (
            date.fromisoformat(self.end_date) - date.fromisoformat(self.begin_date)
        ).days
        if not 0 <= days <= 30:
            raise ValueError("结束日期须在开始日期当天或之后的 30 天内")
        return self


class GetNegotiationHistoryParams(BaseRequest):
    """查询投诉单协商历史的查询参数.

    Attributes:
        limit: 分页大小。
        offset: 分页开始位置。
    """

    limit: Optional[int] = Field(None, ge=1, le=300, description="分页大小")
    offset: Optional[int] = Field(None, ge=0, description="分页开始位置")


class GetComplaintsDataComplaintOrderInfo(BaseResponse):
    """投诉单关联订单信息条目.

    Attributes:
        transaction_id: 微信订单号。
        out_trade_no: 商户订单号。
        amount: 订单金额。
    """

    transaction_id: str = Field(max_length=64, description="微信订单号")
    out_trade_no: str = Field(max_length=64, description="商户订单号")
    amount: int = Field(description="订单金额")


class GetComplaintsDataComplaintMediaList(BaseResponse):
    """投诉资料条目.

    Attributes:
        media_type: 媒体文件业务类型。
        media_url: 媒体文件请求url。
    """

    media_type: str = Field(description="媒体文件业务类型")
    media_url: list[str] = Field(description="媒体文件请求url")


class GetComplaintsDataServiceOrderInfo(BaseResponse):
    """投诉单关联服务单信息条目.

    Attributes:
        order_id: 微信支付服务订单号。
        out_order_no: 商户服务订单号。
        state: 支付分服务单状态。
    """

    order_id: Optional[str] = Field(
        None, max_length=128, description="微信支付服务订单号"
    )
    out_order_no: Optional[str] = Field(
        None, max_length=128, description="商户服务订单号"
    )
    state: Optional[str] = Field(None, description="支付分服务单状态")


class GetComplaintsDataAdditionalInfoSharePowerInfoReturnAddressInfo(BaseResponse):
    """归还地点信息.

    Attributes:
        return_address: 归还地点。
        longitude: 归还地点经度。
        latitude: 归还地点纬度。
    """

    return_address: Optional[str] = Field(None, max_length=256, description="归还地点")
    longitude: Optional[str] = Field(None, max_length=32, description="归还地点经度")
    latitude: Optional[str] = Field(None, max_length=32, description="归还地点纬度")


class GetComplaintsDataAdditionalInfoSharePowerInfo(BaseResponse):
    """充电宝投诉相关信息.

    Attributes:
        return_time: 归还时间。
        return_address_info: 归还地点信息。
        is_returned_to_same_machine: 是否归还同一柜机。
    """

    return_time: Optional[str] = Field(None, description="归还时间")
    return_address_info: Optional[
        GetComplaintsDataAdditionalInfoSharePowerInfoReturnAddressInfo
    ] = Field(None, description="归还地点信息")
    is_returned_to_same_machine: Optional[bool] = Field(
        None, description="是否归还同一柜机"
    )


class GetComplaintsDataAdditionalInfo(BaseResponse):
    """补充信息.

    Attributes:
        type: 补充信息类型。
        share_power_info: 充电宝投诉相关信息。
    """

    type: Optional[str] = Field(None, description="补充信息类型")
    share_power_info: Optional[GetComplaintsDataAdditionalInfoSharePowerInfo] = Field(
        None, description="充电宝投诉相关信息"
    )


class GetComplaintsData(BaseResponse):
    """用户投诉信息详情条目.

    Attributes:
        complaint_id: 投诉单号。
        complaint_time: 投诉时间。
        complaint_detail: 投诉详情。
        complaint_state: 投诉单状态。
        payer_phone: 投诉人联系方式。
        complaint_order_info: 投诉单关联订单信息。
        complaint_full_refunded: 投诉单是否已全额退款。
        incoming_user_response: 是否有待回复的用户留言。
        user_complaint_times: 用户投诉次数。
        complaint_media_list: 投诉资料列表。
        problem_description: 问题描述。
        problem_type: 问题类型。
        apply_refund_amount: 申请退款金额，单位为分。
        user_tag_list: 用户标签列表。
        service_order_info: 投诉单关联服务单信息。
        additional_info: 补充信息。
        in_platform_service: 是否在平台协助中。
        need_immediate_service: 是否需即时服务用户。
        is_agent_mode: 是否是智能体投诉。
    """

    complaint_id: str = Field(max_length=64, description="投诉单号")
    complaint_time: str = Field(max_length=32, description="投诉时间")
    complaint_detail: str = Field(max_length=300, description="投诉详情")
    complaint_state: str = Field(max_length=30, description="投诉单状态")
    payer_phone: Optional[str] = Field(
        None, max_length=512, description="投诉人联系方式"
    )
    complaint_order_info: Optional[list[GetComplaintsDataComplaintOrderInfo]] = Field(
        None, description="投诉单关联订单信息"
    )
    complaint_full_refunded: bool = Field(description="投诉单是否已全额退款")
    incoming_user_response: bool = Field(description="是否有待回复的用户留言")
    user_complaint_times: int = Field(description="用户投诉次数")
    complaint_media_list: Optional[list[GetComplaintsDataComplaintMediaList]] = Field(
        None, description="投诉资料列表"
    )
    problem_description: str = Field(max_length=256, description="问题描述")
    problem_type: Optional[str] = Field(None, description="问题类型")
    apply_refund_amount: Optional[int] = Field(
        None, description="申请退款金额，单位为分"
    )
    user_tag_list: Optional[list[str]] = Field(None, description="用户标签列表")
    service_order_info: Optional[list[GetComplaintsDataServiceOrderInfo]] = Field(
        None, description="投诉单关联服务单信息"
    )
    additional_info: Optional[GetComplaintsDataAdditionalInfo] = Field(
        None, description="补充信息"
    )
    in_platform_service: Optional[bool] = Field(None, description="是否在平台协助中")
    need_immediate_service: Optional[bool] = Field(
        None, description="是否需即时服务用户"
    )
    is_agent_mode: Optional[bool] = Field(None, description="是否是智能体投诉")


class GetComplaintsResponse(BaseResponse):
    """查询投诉单列表的响应数据.

    Attributes:
        data: 用户投诉信息详情。
        limit: 分页大小。
        offset: 分页开始位置。
        total_count: 投诉总条数。
    """

    data: Optional[list[GetComplaintsData]] = Field(
        None, description="用户投诉信息详情"
    )
    limit: int = Field(description="分页大小")
    offset: int = Field(description="分页开始位置")
    total_count: Optional[int] = Field(None, description="投诉总条数")


class GetComplaintResponse(BaseResponse):
    """查询投诉单详情的响应数据.

    Attributes:
        complaint_id: 投诉单号。
        complaint_time: 投诉时间。
        complaint_detail: 投诉详情。
        complaint_state: 投诉单状态。
        payer_phone: 投诉人联系方式。
        payer_open_id: 投诉人OpenID。协议字段为 payer_openid。
        complaint_order_info: 投诉单关联订单信息。
        complaint_full_refunded: 投诉单是否已全额退款。
        incoming_user_response: 是否有待回复的用户留言。
        user_complaint_times: 用户投诉次数。
        complaint_media_list: 投诉资料列表。
        problem_description: 问题描述。
        problem_type: 问题类型。
        apply_refund_amount: 申请退款金额，单位为分。
        user_tag_list: 用户标签列表。
        service_order_info: 投诉单关联服务单信息。
        additional_info: 补充信息。
        in_platform_service: 是否在平台协助中。
        need_immediate_service: 是否需即时服务用户。
        is_agent_mode: 是否是智能体投诉。
    """

    complaint_id: str = Field(max_length=64, description="投诉单号")
    complaint_time: str = Field(max_length=32, description="投诉时间")
    complaint_detail: str = Field(max_length=300, description="投诉详情")
    complaint_state: str = Field(max_length=30, description="投诉单状态")
    payer_phone: Optional[str] = Field(
        None, max_length=512, description="投诉人联系方式"
    )
    payer_open_id: Optional[str] = Field(
        None, alias="payer_openid", max_length=128, description="投诉人OpenID"
    )
    complaint_order_info: Optional[list[GetComplaintsDataComplaintOrderInfo]] = Field(
        None, description="投诉单关联订单信息"
    )
    complaint_full_refunded: bool = Field(description="投诉单是否已全额退款")
    incoming_user_response: bool = Field(description="是否有待回复的用户留言")
    user_complaint_times: int = Field(description="用户投诉次数")
    complaint_media_list: Optional[list[GetComplaintsDataComplaintMediaList]] = Field(
        None, description="投诉资料列表"
    )
    problem_description: str = Field(max_length=256, description="问题描述")
    problem_type: Optional[str] = Field(None, description="问题类型")
    apply_refund_amount: Optional[int] = Field(
        None, description="申请退款金额，单位为分"
    )
    user_tag_list: Optional[list[str]] = Field(None, description="用户标签列表")
    service_order_info: Optional[list[GetComplaintsDataServiceOrderInfo]] = Field(
        None, description="投诉单关联服务单信息"
    )
    additional_info: Optional[GetComplaintsDataAdditionalInfo] = Field(
        None, description="补充信息"
    )
    in_platform_service: Optional[bool] = Field(None, description="是否在平台协助中")
    need_immediate_service: Optional[bool] = Field(
        None, description="是否需即时服务用户"
    )
    is_agent_mode: Optional[bool] = Field(None, description="是否是智能体投诉")


class GetNegotiationHistoryDataNormalMessageBlocksText(BaseResponse):
    """文本的字段.

    Attributes:
        text: 文字内容。
        color: 文本颜色。
        is_bold: 是否粗体。
    """

    text: Optional[str] = Field(None, description="文字内容")
    color: Optional[str] = Field(None, description="文本颜色")
    is_bold: Optional[bool] = Field(None, description="是否粗体")


class GetNegotiationHistoryDataNormalMessageBlocksImage(BaseResponse):
    """图片的字段.

    Attributes:
        media_id: 媒体ID。
        image_style_type: 图片样式类型。
    """

    media_id: Optional[str] = Field(None, description="媒体ID")
    image_style_type: Optional[str] = Field(None, description="图片样式类型")


class GetNegotiationHistoryDataNormalMessageBlocksLinkActionMiniProgramJumpInfo(
    BaseResponse
):
    """跳转的小程序的字段.

    Attributes:
        app_id: 小程序appid。
        path: 小程序path。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid")
    path: Optional[str] = Field(None, description="小程序path")


class GetNegotiationHistoryDataNormalMessageBlocksLinkActionMessageInfo(BaseResponse):
    """回复消息内容.

    Attributes:
        content: 回复的消息内容。
        custom_data: 自定义透传字段。
    """

    content: str = Field(description="回复的消息内容")
    custom_data: Optional[str] = Field(None, description="自定义透传字段")


class GetNegotiationHistoryDataNormalMessageBlocksLinkAction(BaseResponse):
    """动作的字段.

    Attributes:
        action_type: ActionType 动作类型。
        jump_url: 跳转链接。
        mini_program_jump_info: 跳转的小程序。
        message_info: 回复消息内容。
        action_id: 动作id。
    """

    action_type: Optional[str] = Field(None, description="ActionType 动作类型")
    jump_url: Optional[str] = Field(None, description="跳转链接")
    mini_program_jump_info: Optional[
        GetNegotiationHistoryDataNormalMessageBlocksLinkActionMiniProgramJumpInfo
    ] = Field(None, description="跳转的小程序")
    message_info: Optional[
        GetNegotiationHistoryDataNormalMessageBlocksLinkActionMessageInfo
    ] = Field(None, description="回复消息内容")
    action_id: Optional[str] = Field(None, description="动作id")


class GetNegotiationHistoryDataNormalMessageBlocksLinkInValidInfo(BaseResponse):
    """失效配置.

    Attributes:
        expired_time: 过期时间。
        multi_clickable: 是否可以多次点击。
    """

    expired_time: Optional[str] = Field(None, description="过期时间")
    multi_clickable: Optional[bool] = Field(None, description="是否可以多次点击")


class GetNegotiationHistoryDataNormalMessageBlocksLink(BaseResponse):
    """链接的字段.

    Attributes:
        text: 链接文案。
        action: 动作。
        invalid_info: 失效配置。
    """

    text: Optional[str] = Field(None, description="链接文案")
    action: Optional[GetNegotiationHistoryDataNormalMessageBlocksLinkAction] = Field(
        None, description="动作"
    )
    invalid_info: Optional[
        GetNegotiationHistoryDataNormalMessageBlocksLinkInValidInfo
    ] = Field(None, description="失效配置")


class GetNegotiationHistoryDataNormalMessageBlocksFaqListFaqs(BaseResponse):
    """FAQ条目.

    Attributes:
        faq_id: faq的id。
        faq_title: faq内容。
        action: 动作。
    """

    faq_id: Optional[str] = Field(None, description="faq的id")
    faq_title: Optional[str] = Field(None, description="faq内容")
    action: Optional[GetNegotiationHistoryDataNormalMessageBlocksLinkAction] = Field(
        None, description="动作"
    )


class GetNegotiationHistoryDataNormalMessageBlocksFaqList(BaseResponse):
    """FAQ列表的字段.

    Attributes:
        faqs: FAQ列表。
    """

    faqs: Optional[list[GetNegotiationHistoryDataNormalMessageBlocksFaqListFaqs]] = (
        Field(None, description="FAQ列表")
    )


class GetNegotiationHistoryDataNormalMessageBlocksButton(BaseResponse):
    """按钮的字段.

    Attributes:
        text: 按钮文本。
        action: 动作。
        invalid_info: 失效配置。
    """

    text: Optional[str] = Field(None, description="按钮文本")
    action: Optional[GetNegotiationHistoryDataNormalMessageBlocksLinkAction] = Field(
        None, description="动作"
    )
    invalid_info: Optional[
        GetNegotiationHistoryDataNormalMessageBlocksLinkInValidInfo
    ] = Field(None, description="失效配置")


class GetNegotiationHistoryDataNormalMessageBlocksButtonGroupButtons(BaseResponse):
    """按钮组条目.

    Attributes:
        text: 按钮文本。
        action: 动作。
    """

    text: Optional[str] = Field(None, description="按钮文本")
    action: Optional[GetNegotiationHistoryDataNormalMessageBlocksLinkAction] = Field(
        None, description="动作"
    )


class GetNegotiationHistoryDataNormalMessageBlocksButtonGroup(BaseResponse):
    """按钮组的字段.

    Attributes:
        buttons: 按钮组。
        button_layout: 按钮布局方式。
        invalid_info: 失效配置。
    """

    buttons: Optional[
        list[GetNegotiationHistoryDataNormalMessageBlocksButtonGroupButtons]
    ] = Field(None, description="按钮组")
    button_layout: Optional[str] = Field(None, description="按钮布局方式")
    invalid_info: Optional[
        GetNegotiationHistoryDataNormalMessageBlocksLinkInValidInfo
    ] = Field(None, description="失效配置")


class GetNegotiationHistoryDataNormalMessageBlocks(BaseResponse):
    """消息内容条目.

    Attributes:
        type: 消息块类型。
        text: 文本。
        image: 图片。
        link: 链接。
        faq_list: FAQ列表。
        button: 按钮。
        button_group: 按钮组。
    """

    type: Optional[str] = Field(None, description="消息块类型")
    text: Optional[GetNegotiationHistoryDataNormalMessageBlocksText] = Field(
        None, description="文本"
    )
    image: Optional[GetNegotiationHistoryDataNormalMessageBlocksImage] = Field(
        None, description="图片"
    )
    link: Optional[GetNegotiationHistoryDataNormalMessageBlocksLink] = Field(
        None, description="链接"
    )
    faq_list: Optional[GetNegotiationHistoryDataNormalMessageBlocksFaqList] = Field(
        None, description="FAQ列表"
    )
    button: Optional[GetNegotiationHistoryDataNormalMessageBlocksButton] = Field(
        None, description="按钮"
    )
    button_group: Optional[GetNegotiationHistoryDataNormalMessageBlocksButtonGroup] = (
        Field(None, description="按钮组")
    )


class GetNegotiationHistoryDataNormalMessage(BaseResponse):
    """普通消息内容.

    Attributes:
        blocks: 消息内容。
        sender_identity: 发送者身份类别。
        custom_data: 自定义透传信息。
    """

    blocks: Optional[list[GetNegotiationHistoryDataNormalMessageBlocks]] = Field(
        None, description="消息内容"
    )
    sender_identity: Optional[str] = Field(None, description="发送者身份类别")
    custom_data: Optional[str] = Field(
        None, max_length=4096, description="自定义透传信息"
    )


class GetNegotiationHistoryDataClickMessage(BaseResponse):
    """用户点击回复消息的字段.

    Attributes:
        message_content: 回复的消息内容。
        action_id: 自定义透传数据。
        clicked_log_id: 被点击的操作流水号。
    """

    message_content: Optional[str] = Field(
        None, max_length=1024, description="回复的消息内容"
    )
    action_id: Optional[str] = Field(
        None, max_length=4096, description="自定义透传数据"
    )
    clicked_log_id: Optional[str] = Field(
        None, max_length=128, description="被点击的操作流水号"
    )


class GetNegotiationHistoryData(BaseResponse):
    """投诉协商历史条目.

    Attributes:
        log_id: 操作流水号。
        operator: 操作人。
        operate_time: 操作时间。
        operate_type: 操作类型。
        operate_details: 操作内容。
        image_list: 图片凭证。
        complaint_media_list: 操作资料列表。
        user_appy_platform_service_reason: 用户申请平台协助原因。
        user_appy_platform_service_reason_description: 用户申请平台协助原因描述。
        normal_message: 普通消息内容。
        click_message: 用户点击回复消息。
    """

    log_id: str = Field(max_length=64, description="操作流水号")
    operator: str = Field(max_length=64, description="操作人")
    operate_time: str = Field(max_length=64, description="操作时间")
    operate_type: str = Field(description="操作类型")
    operate_details: Optional[str] = Field(None, max_length=500, description="操作内容")
    image_list: Optional[list[str]] = Field(None, description="图片凭证")
    complaint_media_list: Optional[GetComplaintsDataComplaintMediaList] = Field(
        None, description="操作资料列表"
    )
    user_appy_platform_service_reason: Optional[str] = Field(
        None, description="用户申请平台协助原因"
    )
    user_appy_platform_service_reason_description: Optional[str] = Field(
        None, description="用户申请平台协助原因描述"
    )
    normal_message: Optional[GetNegotiationHistoryDataNormalMessage] = Field(
        None, description="普通消息内容"
    )
    click_message: Optional[GetNegotiationHistoryDataClickMessage] = Field(
        None, description="用户点击回复消息"
    )


class GetNegotiationHistoryResponse(BaseResponse):
    """查询投诉单协商历史的响应数据.

    Attributes:
        data: 投诉协商历史。
        limit: 分页大小。
        offset: 分页开始位置。
        total_count: 投诉协商历史总条数。
    """

    data: Optional[list[GetNegotiationHistoryData]] = Field(
        None, description="投诉协商历史"
    )
    limit: int = Field(description="分页大小")
    offset: int = Field(description="分页开始位置")
    total_count: Optional[int] = Field(None, description="投诉协商历史总条数")


class RespondImmediateServiceResponse(BaseResponse):
    """回复需要即时服务的投诉单的响应数据.

    Attributes:
        log_id: 操作流水号。
    """

    log_id: str = Field(max_length=64, description="操作流水号")


class RespondRequest(BaseRequest):
    """回复用户的请求参数.

    Attributes:
        complainted_mch_id: 被诉商户号。协议字段为 complainted_mchid。
        response_content: 回复内容。
        response_images: 回复图片。
        jump_url: 跳转链接。
        jump_url_text: 跳转链接文案。
        mini_program_jump_info: 跳转小程序信息。
    """

    complainted_mch_id: str = Field(
        alias="complainted_mchid", description="被诉商户号。"
    )
    response_content: str = Field(description="回复内容。")
    response_images: Optional[list[str]] = Field(None, description="回复图片。")
    jump_url: Optional[str] = Field(None, description="跳转链接。")
    jump_url_text: Optional[str] = Field(None, description="跳转链接文案。")
    mini_program_jump_info: Optional[RequestObject[MiniProgramJumpInfoFields]] = Field(
        None, description="跳转小程序信息。"
    )


class CompleteRequest(BaseRequest):
    """反馈处理完成的请求参数.

    Attributes:
        complainted_mch_id: 被诉商户号。协议字段为 complainted_mchid。
    """

    complainted_mch_id: str = Field(
        alias="complainted_mchid", description="被诉商户号。"
    )


class UpdateRefundProgressRequest(BaseRequest):
    """更新退款审批结果的请求参数.

    Attributes:
        action: 审批动作。
        launch_refund_day: 预计发起退款时间。
        reject_reason: 拒绝退款原因。
        reject_media_list: 拒绝退款的举证图片列表。
        remark: 备注。
    """

    action: str = Field(description="审批动作。")
    launch_refund_day: Optional[int] = Field(None, description="预计发起退款时间。")
    reject_reason: Optional[str] = Field(None, description="拒绝退款原因。")
    reject_media_list: Optional[list[str]] = Field(
        None, description="拒绝退款的举证图片列表。"
    )
    remark: Optional[str] = Field(None, description="备注。")


class RespondImmediateServiceRequest(BaseRequest):
    """回复需要即时服务的投诉单的请求参数.

    Attributes:
        complainted_mch_id: 被诉商户号。协议字段为 complainted_mchid。
        message: 消息内容。
        idempotent_id: 幂等ID。
    """

    complainted_mch_id: str = Field(
        alias="complainted_mchid", description="被诉商户号。"
    )
    message: RequestObject[MessageFields] = Field(description="消息内容。")
    idempotent_id: str = Field(description="幂等ID。")
