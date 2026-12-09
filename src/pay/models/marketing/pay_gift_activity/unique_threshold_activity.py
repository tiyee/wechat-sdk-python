from typing import Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)


class AvailableTimeFields(RequestFields, total=False):
    begin_time: Optional[str]
    end_time: Optional[str]


class AvailableDayTimeFields(RequestFields, total=False):
    begin_day_time: Optional[str]
    end_day_time: Optional[str]


class AvailablePeriodsFields(RequestFields, total=False):
    available_time: Optional[list[AvailableTimeFields]]
    available_day_time: Optional[list[AvailableDayTimeFields]]


class ActivityBaseInfoFields(RequestFields, total=False):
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
    stock_id: Optional[str]
    original_image_url: Optional[str]
    thumbnail_url: Optional[str]


class AwardSendRuleFields(RequestFields, total=False):
    transaction_amount_minimum: Optional[int]
    send_content: Optional[str]
    award_type: Optional[str]
    award_list: Optional[list[AwardListFields]]
    merchant_option: Optional[str]
    merchant_id_list: Optional[list[str]]


class PaymentModeFields(RequestFields, total=False):
    payment_scene_list: Optional[list[str]]


class PaymentMethodInformationFields(RequestFields, total=False):
    payment_method: Optional[str]
    bank_abbreviation: Optional[str]


class AdvancedSettingFields(RequestFields, total=False):
    delivery_user_category: Optional[str]
    merchant_member_appid: Optional[str]
    payment_mode: Optional[PaymentModeFields]
    payment_method_information: Optional[PaymentMethodInformationFields]
    goods_tags: Optional[list[str]]


class CreateActivityResponse(BaseResponse):
    activity_id: str = Field(max_length=20, description="活动id")
    create_time: str = Field(max_length=32, description="创建时间")


class CreateActivityRequest(BaseRequest):
    activity_base_info: RequestObject[ActivityBaseInfoFields] = Field(
        description="活动基本信息。"
    )
    award_send_rule: RequestObject[AwardSendRuleFields] = Field(
        description="活动奖品发放规则。"
    )
    advanced_setting: Optional[RequestObject[AdvancedSettingFields]] = Field(
        None, description="活动高级设置。"
    )
