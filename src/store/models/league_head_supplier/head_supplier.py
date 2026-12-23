"""微信小店团长与供货商的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetShopShopDetailBaseInfo(BaseResponse):
    """小店基础信息.

    Attributes:
        app_id: 小店appid。
        head_img_url: 小店头像。协议字段为 headimg_url。
        nickname: 小店昵称。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="小店appid")
    head_img_url: Optional[str] = Field(
        None, alias="headimg_url", description="小店头像"
    )
    nickname: Optional[str] = Field(None, description="小店昵称")


class GetShopShopDetailDataInfo(BaseResponse):
    """小店数据信息.

    Attributes:
        gmv: 合作动销GMV，单位:分。
        product_number: 历史合作商品数。
        settle_amount: 历史合作商品数。
        unsettle_amount: 预计待结算服务费，单位:分。
        product_number_today: 今日新增合作商品数。
        product_number_sold_today: 今日动销商品数。
    """

    gmv: Optional[int] = Field(None, description="合作动销GMV，单位:分")
    product_number: Optional[JSONNumber] = Field(None, description="历史合作商品数")
    settle_amount: Optional[JSONNumber] = Field(None, description="历史合作商品数")
    unsettle_amount: Optional[int] = Field(
        None, description="预计待结算服务费，单位:分"
    )
    product_number_today: Optional[JSONNumber] = Field(
        None, description="今日新增合作商品数"
    )
    product_number_sold_today: Optional[JSONNumber] = Field(
        None, description="今日动销商品数"
    )


class GetShopShopDetail(BaseResponse):
    """小店详情.

    Attributes:
        base_info: 小店基础信息。
        data_info: 小店数据信息。
        status: 合作状态Status，枚举值详情请参考下文。
        approved_time: 开始合作时间戳。
    """

    base_info: Optional[GetShopShopDetailBaseInfo] = Field(
        None, description="小店基础信息"
    )
    data_info: Optional[GetShopShopDetailDataInfo] = Field(
        None, description="小店数据信息"
    )
    status: Optional[int] = Field(
        None, description="合作状态Status，枚举值详情请参考下文"
    )
    approved_time: Optional[int] = Field(None, description="开始合作时间戳")


class GetShopResponse(BaseResponse):
    """获取合作小店详情的响应数据.

    Attributes:
        shop_detail: 小店详情。
    """

    shop_detail: Optional[GetShopShopDetail] = Field(None, description="小店详情")


class GetShopListShopList(BaseResponse):
    """小店详情条目.

    Attributes:
        base_info: 小店基础信息。
        status: 合作状态Status，枚举值详情请参考。
    """

    base_info: Optional[GetShopShopDetailBaseInfo] = Field(
        None, description="小店基础信息"
    )
    status: Optional[int] = Field(None, description="合作状态Status，枚举值详情请参考")


class GetShopListResponse(BaseResponse):
    """获取合作小店列表的响应数据.

    Attributes:
        shop_list: 小店详情。
        next_key: 本次翻页的上下文，用于顺序翻页请求。
        has_more: 是否还有下一页。
    """

    shop_list: Optional[list[GetShopListShopList]] = Field(None, description="小店详情")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    has_more: Optional[bool] = Field(None, description="是否还有剩余小店")


class GetShopLockTimeResponse(BaseResponse):
    """获取店铺自定义的推广锁客时效的响应数据.

    Attributes:
        shop_setting_product_click_lock_day: 店铺设置的商品点击后锁客天数。协议字段为 shopsetting_product_click_lock_day。
        shop_setting_product_order_lock_day: 店铺设置的商品下单后延长锁客天数。协议字段为 shopsetting_product_order_lock_day。
        shop_setting_content_click_lock_day: 店铺设置的内容点击后锁客天数。协议字段为 shopsetting_content_click_lock_day。
        shop_setting_content_order_lock_day: 店铺设置的内容推广下单后延长锁客天数。协议字段为 shopsetting_content_order_lock_day。
        default_product_click_lock_day: 默认的商品点击后锁客天数。
        default_product_order_lock_day: 默认的商品下单后延长锁客天数。
        default_content_click_lock_day: 默认的内容点击后锁客天数。
        default_content_order_lock_day: 默认的内容推广下单后延长锁客天数。
    """

    shop_setting_product_click_lock_day: Optional[JSONNumber] = Field(
        None,
        alias="shopsetting_product_click_lock_day",
        description="店铺设置的商品点击后锁客天数",
    )
    shop_setting_product_order_lock_day: Optional[JSONNumber] = Field(
        None,
        alias="shopsetting_product_order_lock_day",
        description="店铺设置的商品下单后延长锁客天数",
    )
    shop_setting_content_click_lock_day: Optional[JSONNumber] = Field(
        None,
        alias="shopsetting_content_click_lock_day",
        description="店铺设置的内容点击后锁客天数",
    )
    shop_setting_content_order_lock_day: Optional[JSONNumber] = Field(
        None,
        alias="shopsetting_content_order_lock_day",
        description="店铺设置的内容推广下单后延长锁客天数",
    )
    default_product_click_lock_day: Optional[JSONNumber] = Field(
        None, description="默认的商品点击后锁客天数"
    )
    default_product_order_lock_day: Optional[JSONNumber] = Field(
        None, description="默认的商品下单后延长锁客天数"
    )
    default_content_click_lock_day: Optional[JSONNumber] = Field(
        None, description="默认的内容点击后锁客天数"
    )
    default_content_order_lock_day: Optional[JSONNumber] = Field(
        None, description="默认的内容推广下单后延长锁客天数"
    )


class GetShopRequest(BaseRequest):
    """获取合作小店详情的请求参数.

    Attributes:
        app_id: 小店的appid。
    """

    app_id: str = Field(alias="appid", description="小店的appid。")


class GetShopListRequest(BaseRequest):
    """获取合作小店列表的请求参数.

    Attributes:
        page_size: 获取小店数量（不超过30）。
        next_key: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。
    """

    page_size: int = Field(le=30, description="获取小店数量（不超过30）。")
    next_key: Optional[str] = Field(
        None,
        description="由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。",
    )


class GetShopLockTimeRequest(BaseRequest):
    """获取店铺自定义的推广锁客时效的请求参数.

    Attributes:
        shop_app_id: 指定查询的店铺。协议字段为 shop_appid。
    """

    shop_app_id: str = Field(alias="shop_appid", description="指定查询的店铺。")


class UpdateHsRelationRequest(BaseRequest):
    """更新机构合作关系的请求参数.

    Attributes:
        object_type: 对象类型 1: 机构 2: 店铺。
        to_shop_app_id: 对象类型为店铺时，必填。协议字段为 to_shop_appid。
        to_head_supplier_app_id: 对象类型为机构时，必填。协议字段为 to_head_supplier_appid。
        hs_update_type: 对象类型为机构时，必填 1: 邀请 2: 通过 3: 不通过 4: 取消邀请 5: 取消合作。
        shop_update_type: 对象类型为店铺时，必填 1: 结束合作 2: 拒绝 3: 通过。
    """

    object_type: int = Field(description="对象类型 1: 机构 2: 店铺。")
    to_shop_app_id: Optional[str] = Field(
        None, alias="to_shop_appid", description="对象类型为店铺时，必填。"
    )
    to_head_supplier_app_id: Optional[str] = Field(
        None, alias="to_head_supplier_appid", description="对象类型为机构时，必填。"
    )
    hs_update_type: Optional[int] = Field(
        None,
        description="对象类型为机构时，必填 1: 邀请 2: 通过 3: 不通过 4: 取消邀请 5: 取消合作。",
    )
    shop_update_type: Optional[int] = Field(
        None, description="对象类型为店铺时，必填 1: 结束合作 2: 拒绝 3: 通过。"
    )
