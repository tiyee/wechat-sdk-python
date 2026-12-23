"""小程序微信物流运单的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse
from ._shared import (
    GetDeliveryListResponse as GetDeliveryListResponse,
)
from ._shared import (
    QueryFollowTraceDeliveryInfo,
    QueryFollowTraceShopInfo,
    QueryFollowTraceWaybillInfo,
)


class DetailListFields(RequestFields, total=False):
    """明细列表中的单条记录.

    Attributes:
        goods_name: 商品名称。
        goods_img_url: 商品图片地址。
        goods_desc: 商品描述。
    """

    goods_name: Optional[str]
    goods_img_url: Optional[str]
    goods_desc: Optional[str]


class GoodsInfoFields(RequestFields, total=False):
    """商品信息.

    Attributes:
        detail_list: 商品信息。
    """

    detail_list: Optional[list[DetailListFields]]


class UpdateFollowWaybillGoodsGoodsInfoDetailListFields(RequestFields, total=False):
    """更新运单商品时提交的明细.

    Attributes:
        goods_name: 商品名称。
        goods_img_url: 商品图片地址。
    """

    goods_name: Optional[str]
    goods_img_url: Optional[str]


class UpdateFollowWaybillGoodsGoodsInfoFields(RequestFields, total=False):
    """商品信息.

    Attributes:
        detail_list: 商品信息。
    """

    detail_list: Optional[list[UpdateFollowWaybillGoodsGoodsInfoDetailListFields]]


class FollowWaybillResponse(BaseResponse):
    """向微信物流服务上传运单信息的响应数据.

    Attributes:
        waybill_token: 查询id。
    """

    waybill_token: Optional[str] = Field(None, description="查询id")


class QueryFollowTraceResponse(BaseResponse):
    """查询微信物流服务中的运单的响应数据.

    Attributes:
        waybill_info: 运单信息。
        shop_info: 商品信息。
        delivery_info: 运力信息。
    """

    waybill_info: Optional[QueryFollowTraceWaybillInfo] = Field(
        None, description="运单信息"
    )
    shop_info: Optional[QueryFollowTraceShopInfo] = Field(None, description="商品信息")
    delivery_info: Optional[QueryFollowTraceDeliveryInfo] = Field(
        None, description="运力信息"
    )


class FollowWaybillRequest(BaseRequest):
    """向微信物流服务上传运单信息的请求参数.

    Attributes:
        open_id: 用户openid。
        sender_phone: 寄件人手机号。
        receiver_phone: 收件人手机号，部分运力需要用户手机号作为查单依据。
        waybill_id: 运单号。
        goods_info: 商品信息。
        trans_id: 交易单号（微信支付生成的交易单号，一般以420开头）。
        order_detail_path: 点击落地页商品卡片跳转路径（建议为订单详情页path），不传默认跳转小程序首页。
        delivery_id: 运力id（运单号所属运力公司id），该字段从 get_delivery_list 获取。
    """

    open_id: str = Field(alias="openid", description="用户openid。")
    sender_phone: Optional[str] = Field(None, description="寄件人手机号。")
    receiver_phone: str = Field(
        description="收件人手机号，部分运力需要用户手机号作为查单依据。"
    )
    waybill_id: str = Field(description="运单号。")
    goods_info: RequestObject[GoodsInfoFields] = Field(description="商品信息。")
    trans_id: str = Field(
        description="交易单号（微信支付生成的交易单号，一般以420开头）。"
    )
    order_detail_path: Optional[str] = Field(
        None,
        description="点击落地页商品卡片跳转路径（建议为订单详情页path），不传默认跳转小程序首页。",
    )
    delivery_id: Optional[str] = Field(
        None,
        description="运力id（运单号所属运力公司id），该字段从 get_delivery_list 获取。",
    )


class QueryFollowTraceRequest(BaseRequest):
    """查询微信物流服务中的运单的请求参数.

    Attributes:
        waybill_token: 查询id。
        open_id: 用户openid。
    """

    waybill_token: str = Field(description="查询id。")
    open_id: Optional[str] = Field(None, alias="openid", description="用户openid。")


class UpdateFollowWaybillGoodsRequest(BaseRequest):
    """更新物品信息接口的请求参数.

    Attributes:
        waybill_token: 查询id。
        goods_info: 商品信息。
        open_id: 当前用户的 OpenID。协议字段为 openid。
    """

    waybill_token: str = Field(description="查询id。")
    goods_info: RequestObject[UpdateFollowWaybillGoodsGoodsInfoFields] = Field(
        description="商品信息。"
    )
    open_id: Optional[str] = Field(
        None, alias="openid", description="当前用户的 OpenID。"
    )
