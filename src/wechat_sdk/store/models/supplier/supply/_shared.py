from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetCategoryDetailAttrProductRequirement(BaseResponse):
    product_title_requirement: Optional[str] = Field(
        None, description="商品标题的编辑要求"
    )
    product_img_requirement: Optional[str] = Field(
        None, description="商品主图的编辑要求"
    )
    product_desc_requirement: Optional[str] = Field(
        None, description="商品描述的编辑要求"
    )


class GetCategoryDetailAttrSizeChartItemList(BaseResponse):
    name: Optional[str] = Field(None, description="尺码属性名称")
    unit: Optional[str] = Field(None, description="尺码属性值的单位")
    type: Optional[str] = Field(
        None, description="尺码属性值的类型，1：字符型，2：整数型，3：小数型"
    )
    format: Optional[str] = Field(
        None,
        description="尺码属性值的填写格式，1：单值填写，2：区间值填写，3：支持单值或区间值",
    )
    limit: Optional[str] = Field(None, description="尺码属性值的限制")
    is_required: Optional[bool] = Field(None, description="是否必填")


class GetCategoryDetailAttrSizeChart(BaseResponse):
    is_support: Optional[bool] = Field(None, description="是否支持尺码表")
    item_list: Optional[list[GetCategoryDetailAttrSizeChartItemList]] = Field(
        None, description="尺码配置要求列表"
    )


class SupplyOrderGetSupplyOrderSupplyOrderDetailProductInfosSkuAttrs(BaseResponse):
    attr_key: Optional[str] = Field(None, description="sku属性/款式类型")
    attr_value: Optional[str] = Field(None, description="属性/款式值")
