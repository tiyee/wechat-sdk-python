"""微信小店达人合作商家查询的数据模型."""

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
    """合作商品上架时间范围的字段.

    Attributes:
        min: 区间最小值。
        max: 区间最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class SellingPriceRangeFields(RequestFields, total=False):
    """商品售价筛选范围.

    Attributes:
        min: 区间最小值。
        max: 区间最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class MonthlySalesRangeFields(RequestFields, total=False):
    """月销量筛选范围.

    Attributes:
        min: 区间最小值。
        max: 区间最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class ServiceFeeRateRangeFields(RequestFields, total=False):
    """服务费率筛选范围.

    Attributes:
        min: 区间最小值。
        max: 区间最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class CommissionRateRangeFields(RequestFields, total=False):
    """佣金比例筛选范围.

    Attributes:
        min: 区间最小值。
        max: 区间最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class PromoteTimeRangeFields(RequestFields, total=False):
    """推广时间范围.

    Attributes:
        min: 区间最小值。
        max: 区间最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class CreateTimeRangeFields(RequestFields, total=False):
    """创建时间范围.

    Attributes:
        min: 区间最小值。
        max: 区间最大值。
    """

    min: Optional[JSONNumber]
    max: Optional[JSONNumber]


class SpuItemConditionFields(RequestFields, total=False):
    """商品查询条件的字段.

    Attributes:
        selling_price_range: 售卖价区间，单位是分。
        monthly_sales_range: 月销量区间。
        flags: 标志位。
        service_fee_rate_range: 服务费率区间，以十万分之一为单位。
        commission_rate_range: 佣金比例区间，以十万分之一为单位。
        promote_time_range: 推广时间范围。
        create_time_range: 创建时间范围。
    """

    selling_price_range: Optional[SellingPriceRangeFields]
    monthly_sales_range: Optional[MonthlySalesRangeFields]
    flags: Optional[list[JSONValue]]
    service_fee_rate_range: Optional[ServiceFeeRateRangeFields]
    commission_rate_range: Optional[CommissionRateRangeFields]
    promote_time_range: Optional[PromoteTimeRangeFields]
    create_time_range: Optional[CreateTimeRangeFields]


class CategoryFields(RequestFields, total=False):
    """商品类目查询条件的字段.

    Attributes:
        category_id: 类目 ID。
        category_name: 商品类目名称，可填空。
        category_ids_1: 一级类目 ID 列表。
        category_ids_2: 二级类目 ID 列表。
        category_ids_3: 三级类目 ID 列表。
    """

    category_id: Optional[JSONNumber]
    category_name: Optional[str]
    category_ids_1: Optional[list[JSONNumber]]
    category_ids_2: Optional[list[JSONNumber]]
    category_ids_3: Optional[list[JSONNumber]]


class GetCooperativeItemListList(BaseResponse):
    """商品详情条目.

    Attributes:
        product_id: 商品id。
        cooperative_item_id: 机构合作计划id。
        head_supplier_item_link: 机构推广商品链接，用于获取商品推广参数详情。
        id: 记录标识。
    """

    product_id: Optional[int] = Field(None, description="商品id")
    cooperative_item_id: Optional[int] = Field(None, description="机构合作计划id")
    head_supplier_item_link: Optional[str] = Field(
        None, description="机构推广商品链接，用于获取商品推广参数详情"
    )
    id: Optional[int] = Field(None, description="记录标识")


class GetCooperativeItemListResponse(BaseResponse):
    """获取合作商品列表的响应数据.

    Attributes:
        list: 商品详情。
        next_key: 分页参数。
    """

    list: Optional[List[GetCooperativeItemListList]] = Field(
        None, description="商品详情"
    )
    next_key: Optional[str] = Field(None, description="分页参数")


class ListSelectionProductsProductList(BaseResponse):
    """商品条目.

    Attributes:
        product_id: 商品 id。
        shop_app_id: 商品所属店铺 appid。协议字段为 shop_appid。
        head_supplier_item_link: 机构商品链接。
    """

    product_id: Optional[int] = Field(None, description="商品 id")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="商品所属店铺 appid"
    )
    head_supplier_item_link: Optional[str] = Field(None, description="机构商品链接")


class ListSelectionProductsResponse(BaseResponse):
    """获取机构选品广场商品列表的响应数据.

    Attributes:
        product_list: 商品列表。
        next_key: 分页参数。
    """

    product_list: Optional[
        Union[list[ListSelectionProductsProductList], ListSelectionProductsProductList]
    ] = Field(None, description="商品列表")
    next_key: Optional[str] = Field(None, description="分页参数")


class GetItemPromotionDetailItemCommissionInfoNormalCommissionInfo(BaseResponse):
    """商品推广的常规佣金信息.

    Attributes:
        ratio: 佣金费率[0, 1000000]。
    """

    ratio: Optional[JSONNumber] = Field(None, description="佣金费率[0, 1000000]")


class GetItemPromotionDetailItemCommissionInfo(BaseResponse):
    """商品佣金信息.

    Attributes:
        plan_type: 商品的计划类型 1：定向计划 2：公开计划。
        commission_type: 佣金分配类型 0：商家指定达人佣金 1：机构指定达人佣金【如果为1。
        ratio: 佣金费率[0, 1000000]。
        service_ratio: 服务费率[0, 1000000]。
        start_time: 计划开始时间。
        end_time: 计划结束时间。
        normal_commission_info: 该商品普通推广下的佣金信息，机构商品上架中且普通推广上架中有效。
    """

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
    """供货机构信息.

    Attributes:
        name: 供货机构昵称。
        head_img: 机构头像。
        app_id: 机构appid。
    """

    name: Optional[str] = Field(None, description="供货机构昵称")
    head_img: Optional[str] = Field(None, description="机构头像")
    app_id: Optional[str] = Field(None, alias="appid", description="机构appid")


class GetItemPromotionDetailItemCooperativeInfo(BaseResponse):
    """商品合作信息.

    Attributes:
        cooperative_status: 商品合作状态 1：合作中。
        is_hidden: 商品是否在商品列表页对外隐藏。
        link: 带货链接，是商家指定达人佣金的类型（见commission_type）并且机构商品状态上架中才返回。
    """

    cooperative_status: Optional[int] = Field(
        None, description="商品合作状态 1：合作中"
    )
    is_hidden: Optional[bool] = Field(None, description="商品是否在商品列表页对外隐藏")
    link: Optional[str] = Field(
        None,
        description="带货链接，是商家指定达人佣金的类型（见commission_type）并且机构商品状态上架中才返回",
    )


class GetItemPromotionDetailItem(BaseResponse):
    """商品推广详情.

    Attributes:
        product_id: 商品id。
        shop_app_id: 商品所属店铺 appid。协议字段为 shop_appid。
        spu_source: 1-商家供货；2-机构供货。
        commission_info: 商品佣金信息。
        head_supplier_info: 供货机构信息。
        cooperative_info: 商品合作信息。
    """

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
    """获取商品推广参数详情的响应数据.

    Attributes:
        item: 商品推广详情。
    """

    item: Optional[GetItemPromotionDetailItem] = Field(None, description="商品推广详情")


class AddSubItemResponse(BaseResponse):
    """配置达人佣金率的响应数据.

    Attributes:
        sub_item_id: 机构配置达人佣金计划id。
    """

    sub_item_id: Optional[int] = Field(None, description="机构配置达人佣金计划id")


class GetSubItemListList(BaseResponse):
    """结果条目.

    Attributes:
        sub_item_id: 机构配置达人佣金计划id。
        head_supplier_item_link: 机构配置达人佣金计划链接。
        status: 机构配置达人佣金计划状态，1：上架中，2：已下架。
        ratio_to_service_rate: 相对于服务费的达人佣金率[0, 90]%。
        ratio: 达人佣金率[0, 90]%。
        ratio_ext: 达人精确佣金率[0, 900000]，配置含小数点佣金率时使用，10000 = 1%。
        qr_code_url: 推广二维码对应短链，你应该将其转成二维码之后，方可用微信扫码。
    """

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
    """获取机构配置达人佣金计划列表的响应数据.

    Attributes:
        list: 结果列表。
        next_key: 下一页查询游标。
    """

    list: Optional[List[GetSubItemListList]] = Field(None, description="结果列表")
    next_key: Optional[str] = Field(None, description="下一页查询游标")


class AddCooperativeItemResponse(BaseResponse):
    """机构添加合作商品的响应数据.

    Attributes:
        cooperative_item_id: 机构合作计划id。
    """

    cooperative_item_id: Optional[int] = Field(None, description="机构合作计划id")


class GetSecondHeadSupplierItemListItemList(BaseResponse):
    """计划简要信息的条目.

    Attributes:
        spu_id: 商品id。
        item_id: 计划id。
        item_link: 计划链接。
        item_status: 计划状态，1: 推广中 2：已结束 3： 暂停推广。
    """

    spu_id: Optional[int] = Field(None, description="商品id")
    item_id: Optional[int] = Field(None, description="计划id")
    item_link: Optional[JSONValue] = Field(None, description="计划链接")
    item_status: Optional[JSONValue] = Field(
        None, description="计划状态，1: 推广中 2：已结束 3： 暂停推广"
    )


class GetSecondHeadSupplierItemListResponse(BaseResponse):
    """机构获取已添加的推广计划的响应数据.

    Attributes:
        item_list: 计划简要信息的列表。
        total_num: 总数。
    """

    item_list: Optional[list[GetSecondHeadSupplierItemListItemList]] = Field(
        None, description="计划简要信息的列表"
    )
    total_num: Optional[int] = Field(None, description="总数")


class GetCooperativeItemListRequest(BaseRequest):
    """获取合作商品列表的请求参数.

    Attributes:
        commission_type: 佣金分配类型 0：商家指定达人佣金, 1：机构指定达人佣金。
        listing_time_range: 合作商品上架时间范围。
        page_size: 一页获取多少个商品，最大 20。
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
    """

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
    """获取机构选品广场商品列表的请求参数.

    Attributes:
        plan_type: 商品的计划类型 1：定向计划 2：公开计划。
        spu_item_condition: 商品查询条件。
        category: 商品类目查询条件，定向计划不支持。
        keyword: 搜索关键词。
        spu_source: 1-商家供货；2-机构供货，默认值1。
        commission_type: 佣金类型查询条件 1-商家指定达人佣金；2-机构指定达人佣金。
        page_size: 一页获取多少个商品，最大 20。
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        from_head_supplier_app_id: 来源带货机构的 AppID。协议字段为 from_head_supplier_appid。
    """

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
    """获取商品推广参数详情的请求参数.

    Attributes:
        head_supplier_item_link: 机构推广商品链接。
    """

    head_supplier_item_link: str = Field(description="机构推广商品链接。")


class AddSubItemRequest(BaseRequest):
    """配置达人佣金率的请求参数.

    Attributes:
        cooperative_item_id: 机构合作计划id。
        ratio_ext: 达人精确佣金率[0, 900000]，配置含小数点佣金率时使用，10000 = 1%，【二选一】。
        ratio: 达人佣金率[0, 90]%，配置整数佣金率时使用，【二选一】。
    """

    cooperative_item_id: int = Field(description="机构合作计划id。")
    ratio_ext: Optional[int] = Field(
        None,
        description="达人精确佣金率[0, 900000]，配置含小数点佣金率时使用，10000 = 1%，【二选一】。",
    )
    ratio: Optional[int] = Field(
        None, description="达人佣金率[0, 90]%，配置整数佣金率时使用，【二选一】。"
    )


class GetSubItemListRequest(BaseRequest):
    """获取机构配置达人佣金计划列表的请求参数.

    Attributes:
        cooperative_item_id: 机构合作计划id。
        page_size: 一页获取多少个计划id，最大 20。
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        need_qr_code: 是否需要推广二维码（如不确定需不需要则不填，因为会增加耗时）。
    """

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
    """机构添加合作商品的请求参数.

    Attributes:
        head_supplier_item_link: 机构推广商品链接。
        hidden_flag: 是否在机构主页隐藏。
    """

    head_supplier_item_link: str = Field(description="机构推广商品链接。")
    hidden_flag: Optional[int] = Field(None, description="是否在机构主页隐藏。")


class _SecondHeadSupplierItemRequest(BaseRequest):
    """二级团长指定商品的请求参数.

    Attributes:
        cooperative_item_id: 机构合作计划 ID，同时提供商品链接时优先使用此 ID。
        head_supplier_item_link: 机构推广商品链接，未提供合作计划 ID 时必填。
    """

    cooperative_item_id: Optional[int] = Field(
        None, description="机构合作计划 ID，同时提供商品链接时优先使用此 ID。"
    )
    head_supplier_item_link: Optional[str] = Field(
        None, description="机构推广商品链接，未提供合作计划 ID 时必填。"
    )

    @model_validator(mode="after")
    def _require_item_identifier(self):
        """校验商品标识.

        Returns:
            通过校验的_SecondHeadSupplierItemRequest 实例。
        """
        if self.cooperative_item_id is None and self.head_supplier_item_link is None:
            raise ValueError("Provide cooperative_item_id or head_supplier_item_link")
        return self


class AddSecondHeadSupplierItemRequest(_SecondHeadSupplierItemRequest):
    """机构给帮卖机构供货的请求参数.

    Attributes:
        plan_type: 给帮卖机构设置的计划类型，1：定向计划 2：公开计划 （请注意，设置定向计划之前要先设置公开计划！！）。
        service_ratio: 商品帮卖服务费率，百万分之N，例如10000表示1%，数值需要能被1000整除。
        to_head_supplier_app_id: 定向给该机构。协议字段为 to_head_supplier_appid。
        start_time: 开始时间戳（秒），如果plan_type是定向计划，则可填。
        end_time: 结束时间戳（秒），如果plan_type是定向计划，则可填。
    """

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
    """机构获取已添加的推广计划的请求参数.

    Attributes:
        plan_type: 要拉取的计划类型。1：定向计划 2：公开计划。
        to_head_supplier_app_id: 如果是定向计划，需要填定向的机构appid。协议字段为 to_head_supplier_appid。
        title: 商品标题筛选，不填则不筛选（注：定向计划还不支持标题筛选）。
        spu_id: 商品id筛选，不填则不筛选。
        status: 计划状态筛选，不填则不筛选。 1: 推广中 2：已结束 3： 暂停推广。
        limit: 翻页参数，一页数量。
        offset: 翻页参数，页起始位置。
    """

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
    """机构更新或删除已添加的推广计划的请求参数.

    Attributes:
        plan_type: 要拉取的计划类型。1：定向计划 2：公开计划。
        update_type: 1：更新佣金率 2：结束推广。
        service_ratio: 更新的情况必填，单位是百万分之N，如10000是1%。
        to_head_supplier_app_id: 定向计划的情况必填，定向到的机构appid。协议字段为 to_head_supplier_appid。
    """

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
