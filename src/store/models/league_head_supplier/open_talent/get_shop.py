from typing import List, Optional, Union

from pydantic import Field, model_validator

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class ListingTimeRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class SellingPriceRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class MonthlySalesRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class ServiceFeeRateRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class CommissionRateRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class PromoteTimeRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class CreateTimeRangeFields(RequestFields, total=False):
    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class SpuItemConditionFields(RequestFields, total=False):
    selling_price_range: Optional[SellingPriceRangeFields]
    monthly_sales_range: Optional[MonthlySalesRangeFields]
    flags: Optional[list[JSONValue]]
    service_fee_rate_range: Optional[ServiceFeeRateRangeFields]
    commission_rate_range: Optional[CommissionRateRangeFields]
    promote_time_range: Optional[PromoteTimeRangeFields]
    create_time_range: Optional[CreateTimeRangeFields]


class CategoryFields(RequestFields, total=False):
    category_id: Optional[JSONNumber]
    category_name: Optional[str]
    category_ids_1: Optional[list[JSONNumber]]
    category_ids_2: Optional[list[JSONNumber]]
    category_ids_3: Optional[list[JSONNumber]]


class GetCooperativeItemListList(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品id")
    cooperative_item_id: Optional[int] = Field(None, description="机构合作计划id")
    head_supplier_item_link: Optional[str] = Field(
        None, description="机构推广商品链接，用于获取商品推广参数详情"
    )
    id: Optional[int] = Field(None, description="记录标识")


class GetCooperativeItemListResponse(BaseResponse):
    list: Optional[List[GetCooperativeItemListList]] = Field(
        None, description="商品详情"
    )
    next_key: Optional[str] = Field(None, description="分页参数")


class ListSelectionProductsProductList(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品 id")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商品所属店铺 appid"
    )
    head_supplier_item_link: Optional[str] = Field(None, description="机构商品链接")


class ListSelectionProductsResponse(BaseResponse):
    product_list: Optional[
        Union[list[ListSelectionProductsProductList], ListSelectionProductsProductList]
    ] = Field(None, description="商品列表")
    next_key: Optional[str] = Field(None, description="分页参数")


class GetItemPromotionDetailItemCommissionInfoNormalCommissionInfo(BaseResponse):
    ratio: Optional[JSONNumber] = Field(None, description="佣金费率[0, 1000000]")


class GetItemPromotionDetailItemCommissionInfo(BaseResponse):
    plan_type: Optional[int] = Field(
        None, description="商品的计划类型 1：定向计划 2：公开计划"
    )
    commission_type: Optional[int] = Field(
        None,
        description="佣金分配类型 0：商家指定达人佣金 1：机构指定达人佣金【如果为1",
    )
    ratio: Optional[JSONNumber] = Field(None, description="佣金费率[0, 1000000]")
    service_ratio: Optional[JSONNumber] = Field(
        None, description="服务费率[0, 1000000]"
    )
    start_time: Optional[int] = Field(None, description="计划开始时间")
    end_time: Optional[int] = Field(None, description="计划结束时间")
    normal_commission_info: Optional[
        GetItemPromotionDetailItemCommissionInfoNormalCommissionInfo
    ] = Field(
        None,
        description="该商品普通推广下的佣金信息，机构商品上架中且普通推广上架中有效",
    )


class GetItemPromotionDetailItemHeadSupplierInfo(BaseResponse):
    name: Optional[str] = Field(None, description="供货机构昵称")
    head_img: Optional[str] = Field(None, description="机构头像")
    app_id: Optional[str] = Field(None, alias="appid", description="机构appid")


class GetItemPromotionDetailItemCooperativeInfo(BaseResponse):
    cooperative_status: Optional[int] = Field(
        None, description="商品合作状态 1：合作中"
    )
    is_hidden: Optional[bool] = Field(None, description="商品是否在商品列表页对外隐藏")
    link: Optional[str] = Field(
        None,
        description="带货链接，是商家指定达人佣金的类型（见commission_type）并且机构商品状态上架中才返回",
    )


class GetItemPromotionDetailItem(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品id")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商品所属店铺 appid"
    )
    spu_source: Optional[JSONNumber] = Field(None, description="1-商家供货；2-机构供货")
    commission_info: Optional[GetItemPromotionDetailItemCommissionInfo] = Field(
        None, description="商品佣金信息"
    )
    head_supplier_info: Optional[GetItemPromotionDetailItemHeadSupplierInfo] = Field(
        None, description="供货机构信息"
    )
    cooperative_info: Optional[GetItemPromotionDetailItemCooperativeInfo] = Field(
        None, description="商品合作信息"
    )


class GetItemPromotionDetailResponse(BaseResponse):
    item: Optional[GetItemPromotionDetailItem] = Field(None, description="商品推广详情")


class AddSubItemResponse(BaseResponse):
    sub_item_id: Optional[int] = Field(None, description="机构配置达人佣金计划id")


class GetSubItemListList(BaseResponse):
    sub_item_id: Optional[int] = Field(None, description="机构配置达人佣金计划id")
    head_supplier_item_link: Optional[str] = Field(
        None, description="机构配置达人佣金计划链接"
    )
    status: Optional[int] = Field(
        None, description="机构配置达人佣金计划状态，1：上架中，2：已下架"
    )
    ratio_to_service_rate: Optional[JSONNumber] = Field(
        None, description="相对于服务费的达人佣金率[0, 90]%"
    )
    ratio: Optional[JSONNumber] = Field(None, description="达人佣金率[0, 90]%")
    ratio_ext: Optional[JSONNumber] = Field(
        None,
        description="达人精确佣金率[0, 900000]，配置含小数点佣金率时使用，10000 = 1%",
    )
    qr_code_url: Optional[str] = Field(
        None, description="推广二维码对应短链，你应该将其转成二维码之后，方可用微信扫码"
    )


class GetSubItemListResponse(BaseResponse):
    list: Optional[List[GetSubItemListList]] = Field(None, description="结果列表")
    next_key: Optional[str] = Field(None, description="下一页查询游标")


class AddCooperativeItemResponse(BaseResponse):
    cooperative_item_id: Optional[int] = Field(None, description="机构合作计划id")


class GetSecondHeadSupplierItemListItemList(BaseResponse):
    spu_id: Optional[int] = Field(None, description="商品id")
    item_id: Optional[int] = Field(None, description="计划id")
    item_link: Optional[JSONValue] = Field(None, description="计划链接")
    item_status: Optional[JSONValue] = Field(
        None, description="计划状态，1: 推广中 2：已结束 3： 暂停推广"
    )


class GetSecondHeadSupplierItemListResponse(BaseResponse):
    item_list: Optional[list[GetSecondHeadSupplierItemListItemList]] = Field(
        None, description="计划简要信息的列表"
    )
    total_num: Optional[int] = Field(None, description="总数")


class GetCooperativeItemListRequest(BaseRequest):
    commission_type: int = Field(
        description="佣金分配类型 0：商家指定达人佣金, 1：机构指定达人佣金。"
    )
    listing_time_range: Optional[RequestObject[ListingTimeRangeFields]] = Field(
        None, description="合作商品上架时间范围。"
    )
    page_size: int = Field(le=20, description="一页获取多少个商品，最大 20。")
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )


class ListSelectionProductsRequest(BaseRequest):
    plan_type: Optional[int] = Field(
        None, description="商品的计划类型 1：定向计划 2：公开计划。"
    )
    spu_item_condition: Optional[RequestObject[SpuItemConditionFields]] = Field(
        None, description="商品查询条件。"
    )
    category: Optional[RequestObject[CategoryFields]] = Field(
        None, description="商品类目查询条件，定向计划不支持。"
    )
    keyword: Optional[str] = Field(None, description="搜索关键词。")
    spu_source: Optional[int] = Field(
        1, description="1-商家供货；2-机构供货，默认值1。"
    )
    commission_type: Optional[int] = Field(
        None, description="佣金类型查询条件 1-商家指定达人佣金；2-机构指定达人佣金。"
    )
    page_size: Optional[int] = Field(
        None, le=20, description="一页获取多少个商品，最大 20。"
    )
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    from_head_supplier_app_id: Optional[str] = Field(
        None, alias="from_head_supplier_appid", description="来源带货机构的 AppID。"
    )


class GetItemPromotionDetailRequest(BaseRequest):
    head_supplier_item_link: str = Field(description="机构推广商品链接。")


class AddSubItemRequest(BaseRequest):
    cooperative_item_id: int = Field(description="机构合作计划id。")
    ratio_ext: Optional[int] = Field(
        None,
        description="达人精确佣金率[0, 900000]，配置含小数点佣金率时使用，10000 = 1%，【二选一】。",
    )
    ratio: Optional[int] = Field(
        None, description="达人佣金率[0, 90]%，配置整数佣金率时使用，【二选一】。"
    )


class GetSubItemListRequest(BaseRequest):
    cooperative_item_id: int = Field(description="机构合作计划id。")
    page_size: int = Field(le=20, description="一页获取多少个计划id，最大 20。")
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    need_qr_code: Optional[bool] = Field(
        None,
        description="是否需要推广二维码（如不确定需不需要则不填，因为会增加耗时）。",
    )


class AddCooperativeItemRequest(BaseRequest):
    head_supplier_item_link: str = Field(description="机构推广商品链接。")
    hidden_flag: Optional[int] = Field(None, description="是否在机构主页隐藏。")


class _SecondHeadSupplierItemRequest(BaseRequest):
    cooperative_item_id: Optional[int] = Field(
        None, description="机构合作计划 ID，同时提供商品链接时优先使用此 ID。"
    )
    head_supplier_item_link: Optional[str] = Field(
        None, description="机构推广商品链接，未提供合作计划 ID 时必填。"
    )

    @model_validator(mode="after")
    def _require_item_identifier(self):
        if self.cooperative_item_id is None and self.head_supplier_item_link is None:
            raise ValueError("Provide cooperative_item_id or head_supplier_item_link")
        return self


class AddSecondHeadSupplierItemRequest(_SecondHeadSupplierItemRequest):
    plan_type: int = Field(
        description="给帮卖机构设置的计划类型，1：定向计划 2：公开计划 （请注意，设置定向计划之前要先设置公开计划！！）。"
    )
    service_ratio: int = Field(
        description="商品帮卖服务费率，百万分之N，例如10000表示1%，数值需要能被1000整除。"
    )
    to_head_supplier_app_id: Optional[str] = Field(
        None, alias="to_head_supplier_appid", description="定向给该机构。"
    )
    start_time: Optional[int] = Field(
        None, description="开始时间戳（秒），如果plan_type是定向计划，则可填。"
    )
    end_time: Optional[int] = Field(
        None, description="结束时间戳（秒），如果plan_type是定向计划，则可填。"
    )


class GetSecondHeadSupplierItemListRequest(BaseRequest):
    plan_type: int = Field(description="要拉取的计划类型。1：定向计划 2：公开计划。")
    to_head_supplier_app_id: Optional[str] = Field(
        None,
        alias="to_head_supplier_appid",
        description="如果是定向计划，需要填定向的机构appid。",
    )
    title: Optional[str] = Field(
        None, description="商品标题筛选，不填则不筛选（注：定向计划还不支持标题筛选）。"
    )
    spu_id: Optional[int] = Field(None, description="商品id筛选，不填则不筛选。")
    status: Optional[int] = Field(
        None,
        description="计划状态筛选，不填则不筛选。 1: 推广中 2：已结束 3： 暂停推广。",
    )
    limit: int = Field(description="翻页参数，一页数量。")
    offset: int = Field(description="翻页参数，页起始位置。")


class UpdateSecondHeadSupplierItemRequest(_SecondHeadSupplierItemRequest):
    plan_type: int = Field(description="要拉取的计划类型。1：定向计划 2：公开计划。")
    update_type: int = Field(description="1：更新佣金率 2：结束推广。")
    service_ratio: Optional[int] = Field(
        None, description="更新的情况必填，单位是百万分之N，如10000是1%。"
    )
    to_head_supplier_app_id: Optional[str] = Field(
        None,
        alias="to_head_supplier_appid",
        description="定向计划的情况必填，定向到的机构appid。",
    )
