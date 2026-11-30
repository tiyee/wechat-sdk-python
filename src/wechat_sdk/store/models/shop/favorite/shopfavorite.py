from pydantic import Field

from wechat_sdk.core.models import BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetFavoritesCountResponse(BaseResponse):
    favor_uv_acc_shop_homepage: JSONNumber = Field(description="店铺首页收藏用户数")
    favor_uv_acc_order_detail: JSONNumber = Field(description="订单详情页收藏用户数")
    favor_uv_acc_product_detail: JSONNumber = Field(description="商品详情页收藏用户数")
    favor_uv_acc_other_scene: JSONNumber = Field(description="其他场景收藏用户数")
    favor_uv_acc_all: JSONNumber = Field(description="所有收藏用户数")
