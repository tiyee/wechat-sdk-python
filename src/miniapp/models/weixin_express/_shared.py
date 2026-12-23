"""小程序微信物流公共字段的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ....core.models import BaseResponse


class GetDeliveryListDeliveryList(BaseResponse):
    """物流公司列表的字段.

    Attributes:
        delivery_id: 运力公司 id。
        delivery_name: 运力公司名称。
    """

    delivery_id: Optional[str] = Field(None, description="运力公司 id")
    delivery_name: Optional[str] = Field(None, description="运力公司名称")


class GetDeliveryListResponse(BaseResponse):
    """配送服务商列表.

    Attributes:
        delivery_list: 物流公司列表。
        count: 运力公司个数。
    """

    delivery_list: Optional[GetDeliveryListDeliveryList] = Field(
        None, description="物流公司列表"
    )
    count: Optional[int] = Field(None, description="运力公司个数")


class QueryFollowTraceWaybillInfo(BaseResponse):
    """运单跟踪中的运单信息.

    Attributes:
        status: 运单状态。
        waybill_id: 运单号。
    """

    status: Optional[int] = Field(None, description="运单状态")
    waybill_id: Optional[str] = Field(None, description="运单号")


class QueryFollowTraceShopInfoGoodsInfoDetailList(BaseResponse):
    """商品详情条目.

    Attributes:
        goods_name: 商品名称(最大长度为utf-8编码下的60个字符）)。
        goods_img_url: 商品图片url。
    """

    goods_name: Optional[str] = Field(
        None, max_length=60, description="商品名称(最大长度为utf-8编码下的60个字符）"
    )
    goods_img_url: Optional[str] = Field(None, description="商品图片url")


class QueryFollowTraceShopInfoGoodsInfo(BaseResponse):
    """商品信息.

    Attributes:
        detail_list: 商品详情。
    """

    detail_list: Optional[
        Union[
            QueryFollowTraceShopInfoGoodsInfoDetailList,
            list[QueryFollowTraceShopInfoGoodsInfoDetailList],
        ]
    ] = Field(None, description="商品详情")


class QueryFollowTraceShopInfo(BaseResponse):
    """运单跟踪中的商家信息.

    Attributes:
        goods_info: 商品信息。
    """

    goods_info: Optional[QueryFollowTraceShopInfoGoodsInfo] = Field(
        None, description="商品信息"
    )


class QueryFollowTraceDeliveryInfo(BaseResponse):
    """运单跟踪中的配送信息.

    Attributes:
        delivery_id: 运力公司 id。
        delivery_name: 运力公司名称。
    """

    delivery_id: Optional[str] = Field(None, description="运力公司 id")
    delivery_name: Optional[str] = Field(None, description="运力公司名称")
