from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetDeliveryListDeliveryList(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="运力公司 id")
    delivery_name: Optional[str] = Field(None, description="运力公司名称")


class GetDeliveryListResponse(BaseResponse):
    delivery_list: Optional[GetDeliveryListDeliveryList] = Field(
        None, description="物流公司列表"
    )
    count: Optional[int] = Field(None, description="运力公司个数")


class QueryFollowTraceWaybillInfo(BaseResponse):
    status: Optional[int] = Field(None, description="运单状态")
    waybill_id: Optional[str] = Field(None, description="运单号")


class QueryFollowTraceShopInfoGoodsInfoDetailList(BaseResponse):
    goods_name: Optional[str] = Field(
        None, max_length=60, description="商品名称(最大长度为utf-8编码下的60个字符）"
    )
    goods_img_url: Optional[str] = Field(None, description="商品图片url")


class QueryFollowTraceShopInfoGoodsInfo(BaseResponse):
    detail_list: Optional[
        Union[
            QueryFollowTraceShopInfoGoodsInfoDetailList,
            list[QueryFollowTraceShopInfoGoodsInfoDetailList],
        ]
    ] = Field(None, description="商品详情")


class QueryFollowTraceShopInfo(BaseResponse):
    goods_info: Optional[QueryFollowTraceShopInfoGoodsInfo] = Field(
        None, description="商品信息"
    )


class QueryFollowTraceDeliveryInfo(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="运力公司 id")
    delivery_name: Optional[str] = Field(None, description="运力公司名称")
