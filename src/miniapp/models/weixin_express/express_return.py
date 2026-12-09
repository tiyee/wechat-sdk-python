from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse
from ..express.express_by_business import WaybillAddress


class GoodsListFields(RequestFields, total=False):
    name: Optional[str]
    url: Optional[str]


class AddReturnIdResponse(BaseResponse):
    return_id: Optional[str] = Field(None, description="退货ID")


class GetReturnIdResponse(BaseResponse):
    status: Optional[int] = Field(
        None,
        description="退货方式，0.用户未填写退货信息 1.预约上门取件 2.填写自行寄回运单号",
    )
    waybill_id: Optional[str] = Field(None, description="运单号")
    order_status: Optional[int] = Field(None, description="物流信息")
    delivery_id: Optional[str] = Field(None, description="运力公司编码")
    delivery_name: Optional[str] = Field(None, description="运力公司名称")


class AddReturnIdRequest(BaseRequest):
    shop_order_id: str = Field(description="商家内部系统使用的退货编号。")
    biz_addr: RequestObject[WaybillAddress] = Field(description="商家退货地址。")
    user_addr: Optional[RequestObject[WaybillAddress]] = Field(
        None, description="用户购物时的收货地址。"
    )
    open_id: str = Field(alias="openid", description="退货用户的openid。")
    order_path: str = Field(description="退货订单在商家小程序的path。")
    goods_list: List[RequestObject[GoodsListFields]] = Field(
        description="退货商品list，一个元素为对象的数组,结构如下↓ 如投保时已传入订单商品信息，则以投保时传入的为准。"
    )
    order_price: int = Field(description="退货订单的价格。")
    wx_pay_id: str = Field(description="填写已投保的微信支付单号。")


class GetReturnIdRequest(BaseRequest):
    return_id: str = Field(description="退货ID。")


class UnbindReturnIdRequest(BaseRequest):
    return_id: str = Field(description="退货ID。")
