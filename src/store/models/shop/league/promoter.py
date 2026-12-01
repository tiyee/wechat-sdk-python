from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.store.models.shop.league._shared import (
    ListSpuPromotionTalentsListBaseTalentInfo,
)


class GetPromoterTalentData(BaseResponse):
    total_sale_gmv: Optional[int] = Field(None, description="累计销售额")
    sale_gmv_30d: Optional[JSONNumber] = Field(None, description="近30日销售额")
    total_order_num: Optional[int] = Field(None, description="累计订单数")
    order_num_30d: Optional[int] = Field(None, description="近30日成交订单数")
    sale_product_num_30d: Optional[int] = Field(None, description="近30日成交商品数")
    window_product_num: Optional[int] = Field(None, description="橱窗商品数")


class GetPromoterTalentFeatureInfo(BaseResponse):
    level: Optional[JSONNumber] = Field(None, description="带货者等级")
    is_blacklisted: Optional[bool] = Field(None, description="是否被拉黑")


class GetPromoterTalent(BaseResponse):
    base_talent_info: Optional[ListSpuPromotionTalentsListBaseTalentInfo] = Field(
        None, description="带货者基础信息"
    )
    data: Optional[GetPromoterTalentData] = Field(None, description="带货者数据信息")
    feature_info: Optional[GetPromoterTalentFeatureInfo] = Field(
        None, description="带货者特征信息"
    )


class GetPromoterResponse(BaseResponse):
    talent: Optional[GetPromoterTalent] = Field(None, description="带货者信息")


class GetPromoterListList(BaseResponse):
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货者appid"
    )
    nickname: Optional[str] = Field(None, description="带货者昵称")


class GetPromoterListResponse(BaseResponse):
    total_num: Optional[int] = Field(None, description="带货者总数")
    continue_flag: Optional[bool] = Field(
        None, description="后面是否还有（true: 还有内容; false: 已结束）"
    )
    list: Optional[List[GetPromoterListList]] = Field(
        None, description="带货者列表信息"
    )


class GetTalentProductDataListProductData(BaseResponse):
    total_sale_gmv: Optional[int] = Field(None, description="销售额")
    sale_gmv_30d: Optional[JSONNumber] = Field(None, description="30天销售额")
    total_order_num: Optional[int] = Field(None, description="成交订单数")
    order_num_30d: Optional[int] = Field(None, description="30天成交订单数")


class GetTalentProductDataListTalentCommissionInfo(BaseResponse):
    commission_type: Optional[int] = Field(None, description="佣金类型")
    ratio: Optional[JSONNumber] = Field(
        None, description="佣金率[0, 1000000]，1000000 = 100%"
    )


class GetTalentProductDataList(BaseResponse):
    spu_id: Optional[int] = Field(None, description="商品id")
    product_data: Optional[GetTalentProductDataListProductData] = Field(
        None, description="商品数据"
    )
    talent_commission_info: Optional[GetTalentProductDataListTalentCommissionInfo] = (
        Field(None, description="带货者佣金信息")
    )


class GetTalentProductDataResponse(BaseResponse):
    total_num: Optional[int] = Field(None, description="商品总数")
    continue_flag: Optional[bool] = Field(
        None, description="后面是否还有（true: 还有内容; false: 已结束）"
    )
    list: Optional[List[GetTalentProductDataList]] = Field(
        None, description="商品信息列表"
    )


class GetPromoterRequest(BaseRequest):
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货者appid。"
    )
    talent_search_key: Optional[str] = Field(
        None, description="带货者搜索参数，支持带货者appid和 视频号finder_id。"
    )


class GetPromoterListRequest(BaseRequest):
    page_index: Optional[int] = Field(
        1, ge=1, description="页面下标，下标从1开始，默认为1。"
    )
    page_size: int = Field(le=20, description="单页带货者数（不超过20）。")


class GetTalentProductDataRequest(BaseRequest):
    get_data_type: int = Field(description="获取的商品数据类型。")
    page_index: int = Field(1, ge=1, description="页面下标，下标从1开始，默认为1。")
    page_size: int = Field(le=20, description="单页带货者数（不超过20）。")
    talent_app_id: str = Field(alias="talent_appid", description="带货者appid。")


class UpdateTalentRequest(BaseRequest):
    talent_app_id: str = Field(alias="talent_appid", description="带货者appid。")
    upd_talent_type: int = Field(description="编辑操作类型。")
