from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONValue


class GetActivitiesParams(BaseRequest):
    offset: int = Field(ge=0, description="分页页码")
    limit: int = Field(ge=0, description="分页大小")
    activity_name: Optional[str] = Field(None, max_length=10, description="活动名称")
    activity_status: Optional[str] = Field(None, description="活动状态")
    award_type: Optional[str] = Field(None, description="奖品类型")


class ActivityPageParams(BaseRequest):
    offset: Optional[int] = Field(None, ge=0, description="分页页码")
    limit: Optional[int] = Field(None, ge=0, description="分页大小")


class GetActivitiesDataActivityBaseInfoAvailablePeriodsAvailableTime(BaseResponse):
    begin_time: str = Field(max_length=32, description="可用开始时间")
    end_time: str = Field(max_length=32, description="可用结束时间")


class GetActivitiesDataActivityBaseInfoAvailablePeriodsAvailableDayTime(BaseResponse):
    begin_day_time: str = Field(max_length=6, description="每日可用开始时间")
    end_day_time: str = Field(max_length=6, description="每日可用结束时间")


class GetActivitiesDataActivityBaseInfoAvailablePeriods(BaseResponse):
    available_time: Optional[
        list[GetActivitiesDataActivityBaseInfoAvailablePeriodsAvailableTime]
    ] = Field(None, description="可用时间")
    available_day_time: Optional[
        list[GetActivitiesDataActivityBaseInfoAvailablePeriodsAvailableDayTime]
    ] = Field(None, description="每日可用时间")


class GetActivitiesDataActivityBaseInfo(BaseResponse):
    activity_name: str = Field(max_length=10, description="活动名称")
    activity_second_title: str = Field(max_length=9, description="活动副标题")
    merchant_logo_url: str = Field(max_length=128, description="商户logo")
    background_color: Optional[str] = Field(None, description="背景颜色")
    begin_time: str = Field(max_length=32, description="活动开始时间")
    end_time: str = Field(max_length=32, description="活动结束时间")
    available_periods: Optional[GetActivitiesDataActivityBaseInfoAvailablePeriods] = (
        Field(None, description="可用时间段")
    )
    out_request_no: str = Field(max_length=128, description="商户请求单号")
    delivery_purpose: str = Field(description="投放目的")
    mini_programs_app_id: Optional[str] = Field(
        None, alias="mini_programs_appid", max_length=32, description="商家小程序appid"
    )
    mini_programs_path: Optional[str] = Field(
        None, max_length=128, description="商家小程序path"
    )


class GetActivitiesDataAwardSendRuleFullSendRuleAwardList(BaseResponse):
    stock_id: str = Field(max_length=20, description="代金券批次Id")
    original_image_url: str = Field(max_length=128, description="奖品原始图（大图）")
    thumbnail_url: Optional[str] = Field(
        None, max_length=128, description="奖品缩略图（小图）"
    )


class GetActivitiesDataAwardSendRuleFullSendRule(BaseResponse):
    transaction_amount_minimum: int = Field(description="消费金额门槛，单位为分")
    send_content: str = Field(description="发放内容")
    award_type: str = Field(description="奖品类型")
    award_list: list[GetActivitiesDataAwardSendRuleFullSendRuleAwardList] = Field(
        description="奖品基本信息列表"
    )
    merchant_option: str = Field(description="发券商户号选项")
    merchant_id_list: Optional[list[str]] = Field(None, description="发券商户号")


class GetActivitiesDataAwardSendRule(BaseResponse):
    full_send_rule: Optional[GetActivitiesDataAwardSendRuleFullSendRule] = Field(
        None, description="满送活动奖品发放规则"
    )


class GetActivitiesDataAdvancedSettingPaymentMode(BaseResponse):
    payment_scene_list: Optional[list[str]] = Field(None, description="支付场景列表")


class GetActivitiesDataAdvancedSettingPaymentMethodInformation(BaseResponse):
    payment_method: str = Field(description="支付方式")
    bank_abbreviation: Optional[str] = Field(None, description="银行简称")


class GetActivitiesDataAdvancedSetting(BaseResponse):
    delivery_user_category: Optional[str] = Field(None, description="投放用户类别")
    merchant_member_app_id: Optional[str] = Field(
        None, alias="merchant_member_appid", max_length=32, description="商家会员appid"
    )
    payment_mode: Optional[GetActivitiesDataAdvancedSettingPaymentMode] = Field(
        None, description="支付模式"
    )
    payment_method_information: Optional[
        GetActivitiesDataAdvancedSettingPaymentMethodInformation
    ] = Field(None, description="支付方式信息")
    goods_tags: Optional[list[str]] = Field(None, description="订单优惠标记")


class GetActivitiesData(BaseResponse):
    activity_id: Optional[str] = Field(None, max_length=20, description="活动Id")
    activity_type: Optional[str] = Field(None, description="活动类型")
    activity_base_info: Optional[GetActivitiesDataActivityBaseInfo] = Field(
        None, description="活动基本信息"
    )
    award_send_rule: Optional[GetActivitiesDataAwardSendRule] = Field(
        None, description="活动奖品发放规则"
    )
    advanced_setting: Optional[GetActivitiesDataAdvancedSetting] = Field(
        None, description="活动高级设置"
    )
    activity_status: Optional[str] = Field(None, description="活动状态")
    creator_merchant_id: Optional[str] = Field(
        None, max_length=15, description="创建商户号"
    )
    belong_merchant_id: Optional[str] = Field(
        None, max_length=15, description="所属商户号"
    )
    create_time: Optional[str] = Field(None, description="活动创建时间")
    update_time: Optional[str] = Field(None, description="活动更新时间")


class GetActivitiesResponse(BaseResponse):
    data: Optional[list[GetActivitiesData]] = Field(None, description="结果集")
    total_count: Optional[int] = Field(None, description="总数")
    offset: Optional[int] = Field(None, description="分页页码")
    limit: Optional[int] = Field(None, description="分页大小")


class GetActivityResponse(BaseResponse):
    activity_id: str = Field(max_length=20, description="活动Id")
    activity_type: Optional[str] = Field(None, description="活动类型")
    activity_base_info: GetActivitiesDataActivityBaseInfo = Field(
        description="活动基本信息"
    )
    award_send_rule: GetActivitiesDataAwardSendRule = Field(
        description="活动奖品发放规则"
    )
    advanced_setting: Optional[GetActivitiesDataAdvancedSetting] = Field(
        None, description="活动高级设置"
    )
    activity_status: str = Field(description="活动状态")
    creator_merchant_id: str = Field(max_length=15, description="创建商户号")
    belong_merchant_id: str = Field(max_length=15, description="所属商户号")
    pause_time: Optional[str] = Field(None, description="活动暂停时间")
    recovery_time: Optional[str] = Field(None, description="活动恢复时间")
    create_time: Optional[str] = Field(None, description="活动创建时间")
    update_time: Optional[str] = Field(None, description="活动更新时间")


class GetMerchantsData(BaseResponse):
    mch_id: str = Field(alias="mchid", max_length=15, description="商户Id")
    merchant_name: Optional[str] = Field(None, description="商户名称")
    create_time: Optional[str] = Field(None, max_length=32, description="创建时间")
    update_time: Optional[str] = Field(None, max_length=32, description="更新时间")


class GetMerchantsResponse(BaseResponse):
    data: Optional[list[GetMerchantsData]] = Field(None, description="结果集")
    total_count: int = Field(description="总数")
    offset: int = Field(description="分页页码")
    limit: int = Field(description="分页大小")
    activity_id: str = Field(description="活动Id")


class GetGoodsData(BaseResponse):
    goods_id: str = Field(description="指定商品")
    create_time: str = Field(description="创建时间")
    update_time: str = Field(description="更新时间")


class GetGoodsResponse(BaseResponse):
    data: Optional[list[GetGoodsData]] = Field(None, description="结果集")
    total_count: int = Field(ge=0, description="总数量")
    offset: int = Field(description="分页页码")
    limit: int = Field(description="分页大小")
    activity_id: str = Field(description="活动ID")


class TerminateResponse(BaseResponse):
    terminate_time: str = Field(description="生效时间")
    activity_id: str = Field(description="活动Id")


class AddMerchantsInValidMerchantIdList(BaseResponse):
    mch_id: Optional[str] = Field(
        None, alias="mchid", max_length=15, description="商户Id"
    )
    invalid_reason: Optional[str] = Field(None, description="无效原因")


class AddMerchantsResponse(BaseResponse):
    activity_id: Optional[str] = Field(None, description="活动Id")
    invalid_merchant_id_list: Optional[list[AddMerchantsInValidMerchantIdList]] = Field(
        None, description="校验失败的发券商户号"
    )
    add_time: Optional[str] = Field(None, description="添加时间")


class DeleteMerchantsResponse(BaseResponse):
    activity_id: str = Field(description="活动Id")
    delete_time: Optional[str] = Field(None, description="删除时间")


class AddMerchantsRequest(BaseRequest):
    merchant_id_list: List[JSONValue] = Field(description="添加的发券商户号。")
    add_request_no: str = Field(description="请求业务单据号。")


class DeleteMerchantsRequest(BaseRequest):
    merchant_id_list: List[JSONValue] = Field(description="删除的发券商户号。")
    delete_request_no: str = Field(description="请求业务单据号。")
