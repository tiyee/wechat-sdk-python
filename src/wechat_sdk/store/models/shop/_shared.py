from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetCategoryProductRuleSizeChartItemList(BaseResponse):
    name: Optional[str] = Field(None, description="尺码属性名称")
    unit: Optional[str] = Field(None, description="尺码属性值的单位")
    type: Optional[str] = Field(
        None, description="尺码属性值的类型，1：字符型，2：整数型，3：小数型"
    )
    is_required: Optional[bool] = Field(None, description="是否必填")
    format: Optional[str] = Field(
        None,
        description="尺码属性值的填写格式，1：单值填写，2：区间值填写，3：支持单值或区间值",
    )
    limit: Optional[str] = Field(None, description="尺码属性值的限制")


class GetCategoryProductRuleSizeChart(BaseResponse):
    is_support: Optional[bool] = Field(None, description="是否支持尺码表")
    item_list: Optional[list[GetCategoryProductRuleSizeChartItemList]] = Field(
        None, description="尺码配置要求列表"
    )


class GetCategoryProductRuleProductRequirement(BaseResponse):
    product_title_requirement: Optional[str] = Field(
        None, description="商品标题的编辑要求"
    )
    product_img_requirement: Optional[str] = Field(
        None, description="商品主图的编辑要求"
    )
    product_desc_requirement: Optional[str] = Field(
        None, description="商品描述的编辑要求"
    )


class GetOrderOrderOrderDetailProductInfosSkuAttrs(BaseResponse):
    attr_key: Optional[str] = Field(None, description="属性键（属性自定义用）")
    attr_value: Optional[str] = Field(None, description="属性值value（属性自定义用）")


class GetOrderOrderOrderDetailProductInfosSkuDeliverInfo(BaseResponse):
    stock_type: Optional[int] = Field(
        None, description="商品发货类型：0：现货，1：全款预售"
    )
    predict_delivery_time: Optional[int] = Field(
        None, description="预计发货时间(stock_type=1时返回该字段)"
    )
    full_payment_presale_delivery_type: Optional[int] = Field(
        None, description="预售类型0：付款后n天发货 , 1:预售结束后n天发货"
    )


class GetOrderOrderOrderDetailProductInfosCustomInfo(BaseResponse):
    custom_img_url: Optional[str] = Field(
        None, description="定制图片，custom_type=2时返回"
    )
    custom_word: Optional[str] = Field(
        None, description="定制文字，custom_type=1时返回"
    )
    custom_type: Optional[int] = Field(None, description="定制类型")
    custom_preview_img_url: Optional[str] = Field(
        None, description="定制预览图片，开启了定制预览时返回"
    )


class GetOrderOrderOrderDetailGreetingCardInfo(BaseResponse):
    giver_name: Optional[str] = Field(None, description="贺卡落款，用户选填")
    receiver_name: Optional[str] = Field(None, description="贺卡称谓，用户选填")
    greeting_message: Optional[str] = Field(None, description="贺卡内容，用户必填")


class PullShopUserBookingListNextPage(BaseResponse):
    offset: Optional[int] = Field(None, description="分页偏移量")
    limit: Optional[int] = Field(None, description="每页返回的记录数")
    next_key: Optional[str] = Field(None, description="下一页查询游标")
