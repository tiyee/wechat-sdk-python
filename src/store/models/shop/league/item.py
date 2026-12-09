from typing import Annotated, List, Optional, Union

from pydantic import AliasChoices, Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse
from ._shared import (
    ListSpuPromotionTalentsListBaseTalentInfo,
)


class ListFields(RequestFields, total=False):
    product_id: Optional[JSONNumber]
    ratio: Optional[JSONNumber]


class BatchAddHeadSupplierItemListFields(RequestFields, total=False):
    product_id: Optional[JSONNumber]
    ratio: Optional[JSONNumber]
    service_ratio: Optional[JSONNumber]
    commission_type: Optional[JSONNumber]


class PromotionTalents(RequestFields, total=False):
    add_talent_appids: Optional[Annotated[list[JSONValue], Field(max_length=20)]]
    del_talent_appids: Optional[Annotated[list[JSONValue], Field(max_length=20)]]


class BatchAddItemResultInfoList(BaseResponse):
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="单个商品添加错误码"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="单个商品错误信息")
    promotion_plan_id: Optional[int] = Field(None, description="推广计划id")
    product_id: Optional[int] = Field(None, description="商品id")
    fail_talent_app_ids: Optional[list[str]] = Field(
        None, alias="fail_talent_appids", description="推广失败带货者列表"
    )
    info_id: Optional[int] = Field(None, description="信息记录标识")
    ratio: Optional[int] = Field(None, description="商品佣金比例")


class BatchAddItemResponse(BaseResponse):
    result_info_list: Optional[list[BatchAddItemResultInfoList]] = Field(
        None, description="逐个商品的添加结果，包含商品 ID 与处理状态"
    )


class GetItemItemExclusiveInfoFinderInfoList(BaseResponse):
    finder_id: Optional[str] = Field(None, description="视频号标识")
    begin_time: Optional[int] = Field(None, description="开始时间")
    end_time: Optional[int] = Field(None, description="结束时间")


class GetItemItemExclusiveInfo(BaseResponse):
    promotion_plan_id: Optional[int] = Field(None, description="推广计划id")
    begin_time: Optional[int] = Field(None, description="开始时间")
    end_time: Optional[int] = Field(None, description="结束时间")
    is_forerver: Optional[bool] = Field(None, description="是否长期有效")
    talent_num: Optional[int] = Field(None, description="推广带货者数量")
    info_id: Optional[str] = Field(None, description="信息记录标识")
    finder_ids: Optional[list[str]] = Field(None, description="视频号标识列表")
    finder_num: Optional[int] = Field(None, description="视频号数量")
    finder_info_list: Optional[list[GetItemItemExclusiveInfoFinderInfoList]] = Field(
        None, description="视频号信息列表"
    )


class GetItemItemExtInfo(BaseResponse):
    is_banned: Optional[bool] = Field(None, description="是否被官方封禁")
    is_sale_forbidden: Optional[bool] = Field(None, description="是否禁售")


class GetItemItem(BaseResponse):
    product_id: Optional[Union[int, str]] = Field(None, description="商品id")
    type: Optional[int] = Field(None, description="商品推广类别")
    status: Optional[int] = Field(None, description="商品推广状态")
    ratio: Optional[JSONNumber] = Field(None, description="推广佣金[0, 90]%")
    exclusive_info: Optional[GetItemItemExclusiveInfo] = Field(
        None, description="推广信息"
    )
    ext_info: Optional[GetItemItemExtInfo] = Field(None, description="扩展信息")


class GetItemResponse(BaseResponse):
    item: Optional[GetItemItem] = Field(None, description="推广计划信息")


class BatchAddHeadSupplierItemResultInfoList(BaseResponse):
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="单个商品添加错误码"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="单个商品错误信息")
    product_id: Optional[int] = Field(None, description="商品id")


class BatchAddHeadSupplierItemResponse(BaseResponse):
    result_info_list: Optional[list[BatchAddHeadSupplierItemResultInfoList]] = Field(
        None, description="逐个商品的添加结果，包含商品 ID 与处理状态"
    )


class GetItemListItems(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品id")
    status: Optional[int] = Field(None, description="商品状态")


class GetItemListResponse(BaseResponse):
    items: Optional[list[GetItemListItems]] = Field(None, description="商品信息")
    has_more: Optional[bool] = Field(None, description="是否还有剩余商品")
    total_num: Optional[int] = Field(None, description="商品总数")


class UpdItemResponse(BaseResponse):
    promotion_plan_id: Optional[int] = Field(None, description="推广计划id")
    fail_talent_app_ids: Optional[list[JSONValue]] = Field(
        None, alias="fail_talent_appids", description="更新失败的达人appid列表"
    )


class ListSpuPromotionPlansList(BaseResponse):
    promotion_plan_id: Optional[Union[int, None]] = Field(
        None, description="推广计划id"
    )
    promotion_plan_type: Optional[Union[int, None]] = Field(
        None, description="推广计划类型"
    )


class ListSpuPromotionPlansResponse(BaseResponse):
    total_num: Optional[int] = Field(None, description="商品总数")
    continue_flag: Optional[bool] = Field(
        None, description="后面是否还有（true: 还有内容; false: 已结束）"
    )
    list: Optional[List[ListSpuPromotionPlansList]] = Field(
        None, description="商品信息列表"
    )


class ListSpuPromotionTalentsListCommissionInfo(BaseResponse):
    promotion_plan_id: Optional[int] = Field(None, description="推广计划id")
    promotion_plan_type: Optional[int] = Field(None, description="推广计划类型")
    ratio: Optional[JSONNumber] = Field(
        None, description="推广佣金率[0, 1000000]%，1000000 = 100%"
    )


class ListSpuPromotionTalentsList(BaseResponse):
    base_talent_info: Optional[ListSpuPromotionTalentsListBaseTalentInfo] = Field(
        None, description="带货者基础信息"
    )
    commission_info: Optional[ListSpuPromotionTalentsListCommissionInfo] = Field(
        None, description="带货者佣金信息"
    )
    talent_relation_status: Optional[int] = Field(None, description="带货者推广状态")


class ListSpuPromotionTalentsResponse(BaseResponse):
    total_num: Optional[int] = Field(None, description="商品总数")
    continue_flag: Optional[bool] = Field(
        None, description="后面是否还有（true: 还有内容; false: 已结束）"
    )
    list: Optional[List[ListSpuPromotionTalentsList]] = Field(
        None, description="商品信息列表"
    )


class BatchAddItemRequest(BaseRequest):
    type: int = Field(description="获取商品推广类别。")
    list: List[RequestObject[ListFields]] = Field(
        max_length=20, description="商品列表。"
    )
    begin_time: Optional[int] = Field(None, description="推广开始时间戳。")
    end_time: Optional[int] = Field(None, description="推广结束时间戳。")
    is_forerver: Optional[bool] = Field(None, description="是否永久推广。")
    talent_app_ids: Optional[List[JSONValue]] = Field(
        None, alias="talent_appids", description="带货者appid列表。"
    )
    promoter_ids: Optional[List[JSONValue]] = Field(
        None, description="推广者标识列表。"
    )


class GetItemRequest(BaseRequest):
    type: int = Field(description="获取商品推广类别。")
    product_id: int = Field(description="商品id。")
    promotion_plan_id: Optional[int] = Field(None, description="推广计划id。")


class BatchAddHeadSupplierItemRequest(BaseRequest):
    head_supplier_app_id: str = Field(
        alias="headsupplier_appid",
        validation_alias=AliasChoices("headsupplier_appid", "headsupplier_app_id"),
        description="机构开放唯一凭证，即 账号ID，机构可在「微信小店·联盟带货机构管理平台 - 设置 - 开放信息」中获得。",
    )
    list: List[RequestObject[BatchAddHeadSupplierItemListFields]] = Field(
        max_length=20, description="商品列表。"
    )
    begin_time: Optional[int] = Field(None, description="推广开始时间戳。")
    end_time: Optional[int] = Field(None, description="推广结束时间戳。")
    is_forerver: Optional[bool] = Field(None, description="是否永久推广。")


class GetItemListRequest(BaseRequest):
    page_size: int = Field(le=100, description="单页商品数（不超过100）。")
    page_index: Optional[int] = Field(
        1, ge=1, description="页面下标，下标从1开始，默认为1。"
    )
    product_id: Optional[int] = Field(
        None, description="商品id，获取特殊推广商品时有效。"
    )
    need_total_num: Optional[bool] = Field(
        None,
        description="是否需要返回满足筛选条件的商品总数（填last_buffer后该值无效）。",
    )
    type: Optional[int] = Field(None, description="业务类型。")


class UpdItemRequest(BaseRequest):
    type: int = Field(description="获取商品推广类别。")
    product_id: int = Field(description="商品id，可从获取联盟商品推广列表接口中获取。")
    promotion_plan_id: int = Field(description="推广计划id。")
    operate_type: int = Field(description="更新操作类别。")
    ratio: Optional[int] = Field(
        None, description="推广佣金[0, 90]%，操作为编辑时必填。"
    )
    exclusive_info: Optional[RequestObject[PromotionTalents]] = Field(
        None, description="特殊推广信息。"
    )


class ListSpuPromotionPlansRequest(BaseRequest):
    product_id: int = Field(description="商品id。")
    page_index: int = Field(1, ge=1, description="页面下标，下标从1开始，默认为1。")
    page_size: int = Field(le=20, description="单页带货者数（不超过20）。")
    promotion_plan_type: Optional[int] = Field(None, description="推广计划类型。")


class ListSpuPromotionTalentsRequest(BaseRequest):
    product_id: int = Field(description="商品id。")
    page_index: int = Field(1, ge=1, description="页面下标，下标从1开始，默认为1。")
    page_size: int = Field(le=10, description="单页带货者数（不超过10）。")
    promotion_plan_id: int = Field(description="推广计划id。")
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货者appid。"
    )
