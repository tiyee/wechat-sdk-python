"""微信小店优选联盟商品的数据模型."""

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
    """商品条目.

    Attributes:
        product_id: 商品 ID。
        ratio: 比例。
    """

    product_id: Optional[JSONNumber]
    ratio: Optional[JSONNumber]


class BatchAddHeadSupplierItemListFields(RequestFields, total=False):
    """商品条目.

    Attributes:
        product_id: 商品 ID。
        ratio: 比例。
        service_ratio: 服务费比例。
        commission_type: 佣金类型。
    """

    product_id: Optional[JSONNumber]
    ratio: Optional[JSONNumber]
    service_ratio: Optional[JSONNumber]
    commission_type: Optional[JSONNumber]


class PromotionTalents(RequestFields, total=False):
    """特殊推广信息.

    Attributes:
        add_talent_appids: 新增达人账号的 AppID，最大长度为 20。
        del_talent_appids: 要移除的达人 AppID，最大长度为 20。
    """

    add_talent_appids: Optional[Annotated[list[JSONValue], Field(max_length=20)]]
    del_talent_appids: Optional[Annotated[list[JSONValue], Field(max_length=20)]]


class BatchAddItemResultInfoList(BaseResponse):
    """逐个商品的添加结果条目.

    Attributes:
        err_code: 单个商品添加错误码。协议字段为 errcode。
        err_msg: 单个商品错误信息。协议字段为 errmsg。
        promotion_plan_id: 推广计划id。
        product_id: 商品id。
        fail_talent_app_ids: 推广失败带货者列表。协议字段为 fail_talent_appids。
        info_id: 信息记录标识。
        ratio: 商品佣金比例。
    """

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
    """批量新增联盟商品的响应数据.

    Attributes:
        result_info_list: 逐个商品的添加结果，包含商品 ID 与处理状态。
    """

    result_info_list: Optional[list[BatchAddItemResultInfoList]] = Field(
        None, description="逐个商品的添加结果，包含商品 ID 与处理状态"
    )


class GetItemItemExclusiveInfoFinderInfoList(BaseResponse):
    """视频号信息条目.

    Attributes:
        finder_id: 视频号标识。
        begin_time: 开始时间。
        end_time: 结束时间。
    """

    finder_id: Optional[str] = Field(None, description="视频号标识")
    begin_time: Optional[int] = Field(None, description="开始时间")
    end_time: Optional[int] = Field(None, description="结束时间")


class GetItemItemExclusiveInfo(BaseResponse):
    """推广信息.

    Attributes:
        promotion_plan_id: 推广计划id。
        begin_time: 开始时间。
        end_time: 结束时间。
        is_forerver: 是否长期有效。
        talent_num: 推广带货者数量。
        info_id: 信息记录标识。
        finder_ids: 视频号标识列表。
        finder_num: 视频号数量。
        finder_info_list: 视频号信息列表。
    """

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
    """扩展信息.

    Attributes:
        is_banned: 是否被官方封禁。
        is_sale_forbidden: 是否禁售。
    """

    is_banned: Optional[bool] = Field(None, description="是否被官方封禁")
    is_sale_forbidden: Optional[bool] = Field(None, description="是否禁售")


class GetItemItem(BaseResponse):
    """推广计划信息.

    Attributes:
        product_id: 商品id。
        type: 商品推广类别。
        status: 商品推广状态。
        ratio: 推广佣金[0, 90]%。
        exclusive_info: 推广信息。
        ext_info: 扩展信息。
    """

    product_id: Optional[Union[int, str]] = Field(None, description="商品id")
    type: Optional[int] = Field(None, description="商品推广类别")
    status: Optional[int] = Field(None, description="商品推广状态")
    ratio: Optional[JSONNumber] = Field(None, description="推广佣金[0, 90]%")
    exclusive_info: Optional[GetItemItemExclusiveInfo] = Field(
        None, description="推广信息"
    )
    ext_info: Optional[GetItemItemExtInfo] = Field(None, description="扩展信息")


class GetItemResponse(BaseResponse):
    """获取联盟推广计划详情的响应数据.

    Attributes:
        item: 推广计划信息。
    """

    item: Optional[GetItemItem] = Field(None, description="推广计划信息")


class BatchAddHeadSupplierItemResultInfoList(BaseResponse):
    """逐个商品的添加结果条目.

    Attributes:
        err_code: 单个商品添加错误码。协议字段为 errcode。
        err_msg: 单个商品错误信息。协议字段为 errmsg。
        product_id: 商品id。
    """

    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="单个商品添加错误码"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="单个商品错误信息")
    product_id: Optional[int] = Field(None, description="商品id")


class BatchAddHeadSupplierItemResponse(BaseResponse):
    """批量新增联盟机构推广的响应数据.

    Attributes:
        result_info_list: 逐个商品的添加结果，包含商品 ID 与处理状态。
    """

    result_info_list: Optional[list[BatchAddHeadSupplierItemResultInfoList]] = Field(
        None, description="逐个商品的添加结果，包含商品 ID 与处理状态"
    )


class GetItemListItems(BaseResponse):
    """商品信息条目.

    Attributes:
        product_id: 商品id。
        status: 商品状态。
    """

    product_id: Optional[int] = Field(None, description="商品id")
    status: Optional[int] = Field(None, description="商品状态")


class GetItemListResponse(BaseResponse):
    """获取联盟商品列表的响应数据.

    Attributes:
        items: 商品信息。
        has_more: 是否还有下一页。
        total_num: 商品总数。
    """

    items: Optional[list[GetItemListItems]] = Field(None, description="商品信息")
    has_more: Optional[bool] = Field(None, description="是否还有剩余商品")
    total_num: Optional[int] = Field(None, description="商品总数")


class UpdItemResponse(BaseResponse):
    """更新联盟推广计划信息的响应数据.

    Attributes:
        promotion_plan_id: 推广计划id。
        fail_talent_app_ids: 更新失败的达人appid列表。协议字段为 fail_talent_appids。
    """

    promotion_plan_id: Optional[int] = Field(None, description="推广计划id")
    fail_talent_app_ids: Optional[list[JSONValue]] = Field(
        None, alias="fail_talent_appids", description="更新失败的达人appid列表"
    )


class ListSpuPromotionPlansList(BaseResponse):
    """商品信息条目.

    Attributes:
        promotion_plan_id: 推广计划id。
        promotion_plan_type: 推广计划类型。
    """

    promotion_plan_id: Optional[Union[int, None]] = Field(
        None, description="推广计划id"
    )
    promotion_plan_type: Optional[Union[int, None]] = Field(
        None, description="推广计划类型"
    )


class ListSpuPromotionPlansResponse(BaseResponse):
    """获取商品推广计划列表的响应数据.

    Attributes:
        total_num: 商品总数。
        continue_flag: 后面是否还有（true: 还有内容; false: 已结束）。
        list: 商品信息列表。
    """

    total_num: Optional[int] = Field(None, description="商品总数")
    continue_flag: Optional[bool] = Field(
        None, description="后面是否还有（true: 还有内容; false: 已结束）"
    )
    list: Optional[List[ListSpuPromotionPlansList]] = Field(
        None, description="商品信息列表"
    )


class ListSpuPromotionTalentsListCommissionInfo(BaseResponse):
    """带货者佣金信息.

    Attributes:
        promotion_plan_id: 推广计划id。
        promotion_plan_type: 推广计划类型。
        ratio: 推广佣金率[0, 1000000]%，1000000 = 100%。
    """

    promotion_plan_id: Optional[int] = Field(None, description="推广计划id")
    promotion_plan_type: Optional[int] = Field(None, description="推广计划类型")
    ratio: Optional[JSONNumber] = Field(
        None, description="推广佣金率[0, 1000000]%，1000000 = 100%"
    )


class ListSpuPromotionTalentsList(BaseResponse):
    """商品信息条目.

    Attributes:
        base_talent_info: 带货者基础信息。
        commission_info: 带货者佣金信息。
        talent_relation_status: 带货者推广状态。
    """

    base_talent_info: Optional[ListSpuPromotionTalentsListBaseTalentInfo] = Field(
        None, description="带货者基础信息"
    )
    commission_info: Optional[ListSpuPromotionTalentsListCommissionInfo] = Field(
        None, description="带货者佣金信息"
    )
    talent_relation_status: Optional[int] = Field(None, description="带货者推广状态")


class ListSpuPromotionTalentsResponse(BaseResponse):
    """获取商品推广带货者列表的响应数据.

    Attributes:
        total_num: 商品总数。
        continue_flag: 后面是否还有（true: 还有内容; false: 已结束）。
        list: 商品信息列表。
    """

    total_num: Optional[int] = Field(None, description="商品总数")
    continue_flag: Optional[bool] = Field(
        None, description="后面是否还有（true: 还有内容; false: 已结束）"
    )
    list: Optional[List[ListSpuPromotionTalentsList]] = Field(
        None, description="商品信息列表"
    )


class BatchAddItemRequest(BaseRequest):
    """批量新增联盟商品的请求参数.

    Attributes:
        type: 获取商品推广类别。
        list: 商品列表。
        begin_time: 推广开始时间戳。
        end_time: 推广结束时间戳。
        is_forerver: 是否永久推广。
        talent_app_ids: 带货者appid列表。协议字段为 talent_appids。
        promoter_ids: 推广者标识列表。
    """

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
    """获取联盟推广计划详情的请求参数.

    Attributes:
        type: 获取商品推广类别。
        product_id: 商品id。
        promotion_plan_id: 推广计划id。
    """

    type: int = Field(description="获取商品推广类别。")
    product_id: int = Field(description="商品id。")
    promotion_plan_id: Optional[int] = Field(None, description="推广计划id。")


class BatchAddHeadSupplierItemRequest(BaseRequest):
    """批量新增联盟机构推广的请求参数.

    Attributes:
        head_supplier_app_id: 机构开放唯一凭证，即 账号ID，机构可在「微信小店·联盟带货机构管理平台 - 设置 - 开放信息」中获得。协议字段为 headsupplier_appid。
        list: 商品列表。
        begin_time: 推广开始时间戳。
        end_time: 推广结束时间戳。
        is_forerver: 是否永久推广。
    """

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
    """获取联盟商品列表的请求参数.

    Attributes:
        page_size: 单页商品数（不超过100）。
        page_index: 页面下标，下标从1开始，默认为1。
        product_id: 商品id，获取特殊推广商品时有效。
        need_total_num: 是否需要返回满足筛选条件的商品总数（填last_buffer后该值无效）。
        type: 业务类型。
    """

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
    """更新联盟推广计划信息的请求参数.

    Attributes:
        type: 获取商品推广类别。
        product_id: 商品id，可从获取联盟商品推广列表接口中获取。
        promotion_plan_id: 推广计划id。
        operate_type: 更新操作类别。
        ratio: 推广佣金[0, 90]%，操作为编辑时必填。
        exclusive_info: 特殊推广信息。
    """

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
    """获取商品推广计划列表的请求参数.

    Attributes:
        product_id: 商品id。
        page_index: 页面下标，下标从1开始，默认为1。
        page_size: 单页带货者数（不超过20）。
        promotion_plan_type: 推广计划类型。
    """

    product_id: int = Field(description="商品id。")
    page_index: int = Field(1, ge=1, description="页面下标，下标从1开始，默认为1。")
    page_size: int = Field(le=20, description="单页带货者数（不超过20）。")
    promotion_plan_type: Optional[int] = Field(None, description="推广计划类型。")


class ListSpuPromotionTalentsRequest(BaseRequest):
    """获取商品推广带货者列表的请求参数.

    Attributes:
        product_id: 商品id。
        page_index: 页面下标，下标从1开始，默认为1。
        page_size: 单页带货者数（不超过10）。
        promotion_plan_id: 推广计划id。
        talent_app_id: 带货者appid。协议字段为 talent_appid。
    """

    product_id: int = Field(description="商品id。")
    page_index: int = Field(1, ge=1, description="页面下标，下标从1开始，默认为1。")
    page_size: int = Field(le=10, description="单页带货者数（不超过10）。")
    promotion_plan_id: int = Field(description="推广计划id。")
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货者appid。"
    )
