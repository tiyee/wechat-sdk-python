"""微信小店优选联盟推广员的数据模型."""

from typing import List, Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse, JSONNumber
from .....core.models import StatusResponse as StatusResponse
from ._shared import (
    ListSpuPromotionTalentsListBaseTalentInfo,
)


class GetPromoterTalentData(BaseResponse):
    """带货者数据信息.

    Attributes:
        total_sale_gmv: 累计销售额。
        sale_gmv_30d: 近30日销售额。
        total_order_num: 累计订单数。
        order_num_30d: 近30日成交订单数。
        sale_product_num_30d: 近30日成交商品数。
        window_product_num: 橱窗商品数。
    """

    total_sale_gmv: Optional[int] = Field(None, description="累计销售额")
    sale_gmv_30d: Optional[JSONNumber] = Field(None, description="近30日销售额")
    total_order_num: Optional[int] = Field(None, description="累计订单数")
    order_num_30d: Optional[int] = Field(None, description="近30日成交订单数")
    sale_product_num_30d: Optional[int] = Field(None, description="近30日成交商品数")
    window_product_num: Optional[int] = Field(None, description="橱窗商品数")


class GetPromoterTalentFeatureInfo(BaseResponse):
    """带货者特征信息.

    Attributes:
        level: 带货者等级。
        is_blacklisted: 是否被拉黑。
    """

    level: Optional[JSONNumber] = Field(None, description="带货者等级")
    is_blacklisted: Optional[bool] = Field(None, description="是否被拉黑")


class GetPromoterTalent(BaseResponse):
    """带货者信息.

    Attributes:
        base_talent_info: 带货者基础信息。
        data: 带货者数据信息。
        feature_info: 带货者特征信息。
    """

    base_talent_info: Optional[ListSpuPromotionTalentsListBaseTalentInfo] = Field(
        None, description="带货者基础信息"
    )
    data: Optional[GetPromoterTalentData] = Field(None, description="带货者数据信息")
    feature_info: Optional[GetPromoterTalentFeatureInfo] = Field(
        None, description="带货者特征信息"
    )


class GetPromoterResponse(BaseResponse):
    """获取带货者详情信息的响应数据.

    Attributes:
        talent: 带货者信息。
    """

    talent: Optional[GetPromoterTalent] = Field(None, description="带货者信息")


class GetPromoterListList(BaseResponse):
    """带货者列表信息条目.

    Attributes:
        talent_app_id: 带货者appid。协议字段为 talent_appid。
        nickname: 带货者昵称。
    """

    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货者appid"
    )
    nickname: Optional[str] = Field(None, description="带货者昵称")


class GetPromoterListResponse(BaseResponse):
    """获取带货者列表的响应数据.

    Attributes:
        total_num: 带货者总数。
        continue_flag: 后面是否还有（true: 还有内容; false: 已结束）。
        list: 带货者列表信息。
    """

    total_num: Optional[int] = Field(None, description="带货者总数")
    continue_flag: Optional[bool] = Field(
        None, description="后面是否还有（true: 还有内容; false: 已结束）"
    )
    list: Optional[List[GetPromoterListList]] = Field(
        None, description="带货者列表信息"
    )


class GetTalentProductDataListProductData(BaseResponse):
    """商品数据.

    Attributes:
        total_sale_gmv: 销售额。
        sale_gmv_30d: 30天销售额。
        total_order_num: 成交订单数。
        order_num_30d: 30天成交订单数。
    """

    total_sale_gmv: Optional[int] = Field(None, description="销售额")
    sale_gmv_30d: Optional[JSONNumber] = Field(None, description="30天销售额")
    total_order_num: Optional[int] = Field(None, description="成交订单数")
    order_num_30d: Optional[int] = Field(None, description="30天成交订单数")


class GetTalentProductDataListTalentCommissionInfo(BaseResponse):
    """带货者佣金信息.

    Attributes:
        commission_type: 佣金类型。
        ratio: 佣金率[0, 1000000]，1000000 = 100%。
    """

    commission_type: Optional[int] = Field(None, description="佣金类型")
    ratio: Optional[JSONNumber] = Field(
        None, description="佣金率[0, 1000000]，1000000 = 100%"
    )


class GetTalentProductDataList(BaseResponse):
    """商品信息条目.

    Attributes:
        spu_id: 商品id。
        product_data: 商品数据。
        talent_commission_info: 带货者佣金信息。
    """

    spu_id: Optional[int] = Field(None, description="商品id")
    product_data: Optional[GetTalentProductDataListProductData] = Field(
        None, description="商品数据"
    )
    talent_commission_info: Optional[GetTalentProductDataListTalentCommissionInfo] = (
        Field(None, description="带货者佣金信息")
    )


class GetTalentProductDataResponse(BaseResponse):
    """获取带货者商品数据列表的响应数据.

    Attributes:
        total_num: 商品总数。
        continue_flag: 后面是否还有（true: 还有内容; false: 已结束）。
        list: 商品信息列表。
    """

    total_num: Optional[int] = Field(None, description="商品总数")
    continue_flag: Optional[bool] = Field(
        None, description="后面是否还有（true: 还有内容; false: 已结束）"
    )
    list: Optional[List[GetTalentProductDataList]] = Field(
        None, description="商品信息列表"
    )


class GetPromoterRequest(BaseRequest):
    """获取带货者详情信息的请求参数.

    Attributes:
        talent_app_id: 带货者appid。协议字段为 talent_appid。
        talent_search_key: 带货者搜索参数，支持带货者appid和 视频号finder_id。
    """

    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货者appid。"
    )
    talent_search_key: Optional[str] = Field(
        None, description="带货者搜索参数，支持带货者appid和 视频号finder_id。"
    )


class GetPromoterListRequest(BaseRequest):
    """获取带货者列表的请求参数.

    Attributes:
        page_index: 页面下标，下标从1开始，默认为1。
        page_size: 单页带货者数（不超过20）。
    """

    page_index: Optional[int] = Field(
        1, ge=1, description="页面下标，下标从1开始，默认为1。"
    )
    page_size: int = Field(le=20, description="单页带货者数（不超过20）。")


class GetTalentProductDataRequest(BaseRequest):
    """获取带货者商品数据列表的请求参数.

    Attributes:
        get_data_type: 获取的商品数据类型。
        page_index: 页面下标，下标从1开始，默认为1。
        page_size: 单页带货者数（不超过20）。
        talent_app_id: 带货者appid。协议字段为 talent_appid。
    """

    get_data_type: int = Field(description="获取的商品数据类型。")
    page_index: int = Field(1, ge=1, description="页面下标，下标从1开始，默认为1。")
    page_size: int = Field(le=20, description="单页带货者数（不超过20）。")
    talent_app_id: str = Field(alias="talent_appid", description="带货者appid。")


class UpdateTalentRequest(BaseRequest):
    """编辑带货者的请求参数.

    Attributes:
        talent_app_id: 带货者appid。协议字段为 talent_appid。
        upd_talent_type: 编辑操作类型。
    """

    talent_app_id: str = Field(alias="talent_appid", description="带货者appid。")
    upd_talent_type: int = Field(description="编辑操作类型。")
