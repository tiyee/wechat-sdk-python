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
    appid: Optional[str]
    path: Optional[str]
    text: Optional[str]


class TextFields(RequestFields, total=False):
    text: Optional[str]
    color: Optional[str]
    is_bold: Optional[bool]


class ImageFields(RequestFields, total=False):
    media_id: Optional[str]
    image_style_type: Optional[str]


class RespondImmediateServiceMessageBlocksLinkActionMiniProgramJumpInfoFields(
    RequestFields, total=False
):
    appid: Optional[str]
    path: Optional[str]


class MessageInfoFields(RequestFields, total=False):
    content: Optional[str]
    custom_data: Optional[str]


class ActionFields(RequestFields, total=False):
    action_type: Optional[str]
    jump_url: Optional[str]
    mini_program_jump_info: Optional[
        RespondImmediateServiceMessageBlocksLinkActionMiniProgramJumpInfoFields
    ]
    message_info: Optional[MessageInfoFields]
    action_id: Optional[str]


class InvalidInfoFields(RequestFields, total=False):
    expired_time: Optional[str]
    multi_clickable: Optional[bool]


class LinkFields(RequestFields, total=False):
    text: Optional[str]
    action: Optional[ActionFields]
    invalid_info: Optional[InvalidInfoFields]


class FaqsFields(RequestFields, total=False):
    faq_id: Optional[str]
    faq_title: Optional[str]
    action: Optional[ActionFields]


class FaqListFields(RequestFields, total=False):
    faqs: Optional[list[FaqsFields]]


class ButtonFields(RequestFields, total=False):
    text: Optional[str]
    action: Optional[ActionFields]
    invalid_info: Optional[InvalidInfoFields]


class ButtonsFields(RequestFields, total=False):
    text: Optional[str]
    action: Optional[ActionFields]


class ButtonGroupFields(RequestFields, total=False):
    buttons: Optional[list[ButtonsFields]]
    button_layout: Optional[str]
    invalid_info: Optional[InvalidInfoFields]


class BlocksFields(RequestFields, total=False):
    type: Optional[str]
    text: Optional[TextFields]
    image: Optional[ImageFields]
    link: Optional[LinkFields]
    faq_list: Optional[FaqListFields]
    button: Optional[ButtonFields]
    button_group: Optional[ButtonGroupFields]


class MessageFields(RequestFields, total=False):
    blocks: Optional[list[BlocksFields]]
    sender_identity: Optional[str]
    custom_data: Optional[str]


class GetComplaintsParams(BaseRequest):
    limit: Optional[int] = Field(None, ge=1, le=50, description="分页大小")
    offset: Optional[int] = Field(None, ge=0, description="分页开始位置")
    begin_date: ISODateString = Field(description="开始日期，格式为 YYYY-MM-DD")
    end_date: ISODateString = Field(description="结束日期，格式为 YYYY-MM-DD")
    complainted_mch_id: Optional[str] = Field(
        None, alias="complainted_mchid", max_length=64, description="被诉商户号"
    )

    @model_validator(mode="after")
    def check_date_range(self):
        days = (
            date.fromisoformat(self.end_date) - date.fromisoformat(self.begin_date)
        ).days
        if not 0 <= days <= 30:
            raise ValueError("结束日期须在开始日期当天或之后的 30 天内")
        return self


class GetNegotiationHistoryParams(BaseRequest):
    limit: Optional[int] = Field(None, ge=1, le=300, description="分页大小")
    offset: Optional[int] = Field(None, ge=0, description="分页开始位置")


class GetComplaintsDataComplaintOrderInfo(BaseResponse):
    transaction_id: str = Field(max_length=64, description="微信订单号")
    out_trade_no: str = Field(max_length=64, description="商户订单号")
    amount: int = Field(description="订单金额")


class GetComplaintsDataComplaintMediaList(BaseResponse):
    media_type: str = Field(description="媒体文件业务类型")
    media_url: list[str] = Field(description="媒体文件请求url")


class GetComplaintsDataServiceOrderInfo(BaseResponse):
    order_id: Optional[str] = Field(
        None, max_length=128, description="微信支付服务订单号"
    )
    out_order_no: Optional[str] = Field(
        None, max_length=128, description="商户服务订单号"
    )
    state: Optional[str] = Field(None, description="支付分服务单状态")


class GetComplaintsDataAdditionalInfoSharePowerInfoReturnAddressInfo(BaseResponse):
    return_address: Optional[str] = Field(None, max_length=256, description="归还地点")
    longitude: Optional[str] = Field(None, max_length=32, description="归还地点经度")
    latitude: Optional[str] = Field(None, max_length=32, description="归还地点纬度")


class GetComplaintsDataAdditionalInfoSharePowerInfo(BaseResponse):
    return_time: Optional[str] = Field(None, description="归还时间")
    return_address_info: Optional[
        GetComplaintsDataAdditionalInfoSharePowerInfoReturnAddressInfo
    ] = Field(None, description="归还地点信息")
    is_returned_to_same_machine: Optional[bool] = Field(
        None, description="是否归还同一柜机"
    )


class GetComplaintsDataAdditionalInfo(BaseResponse):
    type: Optional[str] = Field(None, description="补充信息类型")
    share_power_info: Optional[GetComplaintsDataAdditionalInfoSharePowerInfo] = Field(
        None, description="充电宝投诉相关信息"
    )


class GetComplaintsData(BaseResponse):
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
    data: Optional[list[GetComplaintsData]] = Field(
        None, description="用户投诉信息详情"
    )
    limit: int = Field(description="分页大小")
    offset: int = Field(description="分页开始位置")
    total_count: Optional[int] = Field(None, description="投诉总条数")


class GetComplaintResponse(BaseResponse):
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
    text: Optional[str] = Field(None, description="文字内容")
    color: Optional[str] = Field(None, description="文本颜色")
    is_bold: Optional[bool] = Field(None, description="是否粗体")


class GetNegotiationHistoryDataNormalMessageBlocksImage(BaseResponse):
    media_id: Optional[str] = Field(None, description="媒体ID")
    image_style_type: Optional[str] = Field(None, description="图片样式类型")


class GetNegotiationHistoryDataNormalMessageBlocksLinkActionMiniProgramJumpInfo(
    BaseResponse
):
    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid")
    path: Optional[str] = Field(None, description="小程序path")


class GetNegotiationHistoryDataNormalMessageBlocksLinkActionMessageInfo(BaseResponse):
    content: str = Field(description="回复的消息内容")
    custom_data: Optional[str] = Field(None, description="自定义透传字段")


class GetNegotiationHistoryDataNormalMessageBlocksLinkAction(BaseResponse):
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
    expired_time: Optional[str] = Field(None, description="过期时间")
    multi_clickable: Optional[bool] = Field(None, description="是否可以多次点击")


class GetNegotiationHistoryDataNormalMessageBlocksLink(BaseResponse):
    text: Optional[str] = Field(None, description="链接文案")
    action: Optional[GetNegotiationHistoryDataNormalMessageBlocksLinkAction] = Field(
        None, description="动作"
    )
    invalid_info: Optional[
        GetNegotiationHistoryDataNormalMessageBlocksLinkInValidInfo
    ] = Field(None, description="失效配置")


class GetNegotiationHistoryDataNormalMessageBlocksFaqListFaqs(BaseResponse):
    faq_id: Optional[str] = Field(None, description="faq的id")
    faq_title: Optional[str] = Field(None, description="faq内容")
    action: Optional[GetNegotiationHistoryDataNormalMessageBlocksLinkAction] = Field(
        None, description="动作"
    )


class GetNegotiationHistoryDataNormalMessageBlocksFaqList(BaseResponse):
    faqs: Optional[list[GetNegotiationHistoryDataNormalMessageBlocksFaqListFaqs]] = (
        Field(None, description="FAQ列表")
    )


class GetNegotiationHistoryDataNormalMessageBlocksButton(BaseResponse):
    text: Optional[str] = Field(None, description="按钮文本")
    action: Optional[GetNegotiationHistoryDataNormalMessageBlocksLinkAction] = Field(
        None, description="动作"
    )
    invalid_info: Optional[
        GetNegotiationHistoryDataNormalMessageBlocksLinkInValidInfo
    ] = Field(None, description="失效配置")


class GetNegotiationHistoryDataNormalMessageBlocksButtonGroupButtons(BaseResponse):
    text: Optional[str] = Field(None, description="按钮文本")
    action: Optional[GetNegotiationHistoryDataNormalMessageBlocksLinkAction] = Field(
        None, description="动作"
    )


class GetNegotiationHistoryDataNormalMessageBlocksButtonGroup(BaseResponse):
    buttons: Optional[
        list[GetNegotiationHistoryDataNormalMessageBlocksButtonGroupButtons]
    ] = Field(None, description="按钮组")
    button_layout: Optional[str] = Field(None, description="按钮布局方式")
    invalid_info: Optional[
        GetNegotiationHistoryDataNormalMessageBlocksLinkInValidInfo
    ] = Field(None, description="失效配置")


class GetNegotiationHistoryDataNormalMessageBlocks(BaseResponse):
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
    blocks: Optional[list[GetNegotiationHistoryDataNormalMessageBlocks]] = Field(
        None, description="消息内容"
    )
    sender_identity: Optional[str] = Field(None, description="发送者身份类别")
    custom_data: Optional[str] = Field(
        None, max_length=4096, description="自定义透传信息"
    )


class GetNegotiationHistoryDataClickMessage(BaseResponse):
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
    data: Optional[list[GetNegotiationHistoryData]] = Field(
        None, description="投诉协商历史"
    )
    limit: int = Field(description="分页大小")
    offset: int = Field(description="分页开始位置")
    total_count: Optional[int] = Field(None, description="投诉协商历史总条数")


class RespondImmediateServiceResponse(BaseResponse):
    log_id: str = Field(max_length=64, description="操作流水号")


class RespondRequest(BaseRequest):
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
    complainted_mch_id: str = Field(
        alias="complainted_mchid", description="被诉商户号。"
    )


class UpdateRefundProgressRequest(BaseRequest):
    action: str = Field(description="审批动作。")
    launch_refund_day: Optional[int] = Field(None, description="预计发起退款时间。")
    reject_reason: Optional[str] = Field(None, description="拒绝退款原因。")
    reject_media_list: Optional[list[str]] = Field(
        None, description="拒绝退款的举证图片列表。"
    )
    remark: Optional[str] = Field(None, description="备注。")


class RespondImmediateServiceRequest(BaseRequest):
    complainted_mch_id: str = Field(
        alias="complainted_mchid", description="被诉商户号。"
    )
    message: RequestObject[MessageFields] = Field(description="消息内容。")
    idempotent_id: str = Field(description="幂等ID。")
