"""微信支付有礼满额赠送活动的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)


class AvailableTimeFields(RequestFields, total=False):
    """活动可用时间.

    Attributes:
        begin_time: 活动开始时间。
        end_time: 活动结束时间。
    """

    begin_time: Optional[str]
    end_time: Optional[str]


class AvailableDayTimeFields(RequestFields, total=False):
    """每日可用时间段.

    Attributes:
        begin_day_time: 起始时刻。
        end_day_time: 当天结束时刻。
    """

    begin_day_time: Optional[str]
    end_day_time: Optional[str]


class AvailablePeriodsFields(RequestFields, total=False):
    """活动可用周期.

    Attributes:
        available_time: 可用时间。
        available_day_time: 每日可用时段。
    """

    available_time: Optional[list[AvailableTimeFields]]
    available_day_time: Optional[list[AvailableDayTimeFields]]


class ActivityBaseInfoFields(RequestFields, total=False):
    """活动基本信息.

    Attributes:
        activity_name: 活动名称。
        activity_second_title: 活动副标题。
        merchant_logo_url: 商户标志图片地址。
        background_color: 背景色。
        begin_time: 活动开始时间。
        end_time: 活动结束时间。
        available_periods: 可用时段。
        out_request_no: 商户请求单号。
        delivery_purpose: 配送用途。
        mini_programs_appid: 小程序 AppID。
        mini_programs_path: 小程序页面路径。
    """

    activity_name: Optional[str]
    activity_second_title: Optional[str]
    merchant_logo_url: Optional[str]
    background_color: Optional[str]
    begin_time: Optional[str]
    end_time: Optional[str]
    available_periods: Optional[AvailablePeriodsFields]
    out_request_no: Optional[str]
    delivery_purpose: Optional[str]
    mini_programs_appid: Optional[str]
    mini_programs_path: Optional[str]


class AwardListFields(RequestFields, total=False):
    """奖励列表中的奖项.

    Attributes:
        stock_id: 库存 ID。
        original_image_url: 原图地址。
        thumbnail_url: 缩略图地址。
    """

    stock_id: Optional[str]
    original_image_url: Optional[str]
    thumbnail_url: Optional[str]


class AwardSendRuleFields(RequestFields, total=False):
    """活动奖品发放规则.

    Attributes:
        transaction_amount_minimum: 消费金额门槛。
        send_content: 发送内容。
        award_type: 奖品类型。
        award_list: 奖品基本信息列表。
        merchant_option: 发券商户号选项。
        merchant_id_list: 商户 ID 列表。
    """

    transaction_amount_minimum: Optional[int]
    send_content: Optional[str]
    award_type: Optional[str]
    award_list: Optional[list[AwardListFields]]
    merchant_option: Optional[str]
    merchant_id_list: Optional[list[str]]


class PaymentModeFields(RequestFields, total=False):
    """支付模式配置.

    Attributes:
        payment_scene_list: 支付场景列表。
    """

    payment_scene_list: Optional[list[str]]


class PaymentMethodInformationFields(RequestFields, total=False):
    """支付方式的详细信息.

    Attributes:
        payment_method: 付款方式。
        bank_abbreviation: 银行简称。
    """

    payment_method: Optional[str]
    bank_abbreviation: Optional[str]


class AdvancedSettingFields(RequestFields, total=False):
    """活动高级设置.

    Attributes:
        delivery_user_category: 投放用户类别。
        merchant_member_appid: 商户会员应用 ID。
        payment_mode: 支付模式。
        payment_method_information: 支付方式信息。
        goods_tags: 订单优惠标记。
    """

    delivery_user_category: Optional[str]
    merchant_member_appid: Optional[str]
    payment_mode: Optional[PaymentModeFields]
    payment_method_information: Optional[PaymentMethodInformationFields]
    goods_tags: Optional[list[str]]


class CreateActivityResponse(BaseResponse):
    """创建全场满额送活动的响应数据.

    Attributes:
        activity_id: 活动id。
        create_time: 创建时间。
    """

    activity_id: str = Field(max_length=20, description="活动id")
    create_time: str = Field(max_length=32, description="创建时间")


class CreateActivityRequest(BaseRequest):
    """创建全场满额送活动的请求参数.

    Attributes:
        activity_base_info: 活动基本信息。
        award_send_rule: 活动奖品发放规则。
        advanced_setting: 活动高级设置。
    """

    activity_base_info: RequestObject[ActivityBaseInfoFields] = Field(
        description="活动基本信息。"
    )
    award_send_rule: RequestObject[AwardSendRuleFields] = Field(
        description="活动奖品发放规则。"
    )
    advanced_setting: Optional[RequestObject[AdvancedSettingFields]] = Field(
        None, description="活动高级设置。"
    )
