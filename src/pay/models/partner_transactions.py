from typing import Annotated, Optional

from pydantic import Field, model_validator, with_config
from typing_extensions import TypedDict

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONObject,
)
from wechat_sdk.core.models import (
    EmptyResponse as EmptyResponse,
)
from wechat_sdk.pay.models.transactions import (
    GetOrderAmount,
    GetOrderPromotionDetail,
    GetOrderSceneInfo,
)
from wechat_sdk.pay.models.transactions.app import (
    AppPrepayResponse as AppPrepayResponse,
)
from wechat_sdk.pay.models.transactions.h5 import H5PrepayResponse as H5PrepayResponse
from wechat_sdk.pay.models.transactions.jsapi import (
    JSAPIPrepayResponse as JSAPIPrepayResponse,
)
from wechat_sdk.pay.models.transactions.native import (
    NativePrepayResponse as NativePrepayResponse,
)
from wechat_sdk.pay.models.transactions.requests import (
    ORDER_CONFIG,
    OrderAmount,
    OrderDetail,
)


class PartnerMerchants(BaseRequest):
    sp_mch_id: str = Field(
        alias="sp_mchid", min_length=1, max_length=32, description="服务商商户号"
    )
    sub_mch_id: str = Field(
        alias="sub_mchid", min_length=1, max_length=32, description="子商户号"
    )


class PartnerPrepayRequest(PartnerMerchants):
    sp_app_id: str = Field(
        alias="sp_appid", min_length=1, max_length=32, description="服务商应用 ID"
    )
    sub_app_id: Optional[str] = Field(
        None,
        alias="sub_appid",
        min_length=1,
        max_length=32,
        description="子商户应用 ID",
    )
    description: str = Field(description="商品描述。")
    out_trade_no: str = Field(description="商户订单号。")
    time_expire: Optional[str] = Field(None, description="支付结束时间。")
    attach: Optional[str] = Field(None, description="商户数据包。")
    notify_url: str = Field(description="商户回调地址。")
    goods_tag: Optional[str] = Field(None, description="订单优惠标记。")
    support_fapiao: Optional[bool] = Field(None, description="电子发票入口开放标识。")
    amount: OrderAmount = Field(description="订单金额。")
    detail: Optional[OrderDetail] = Field(None, description="商品详情。")
    scene_info: Optional[JSONObject] = Field(None, description="场景信息。")
    settle_info: Optional[JSONObject] = Field(None, description="结算信息。")


class PartnerH5PrepayRequest(PartnerPrepayRequest):
    scene_info: JSONObject = Field(description="用户终端和 H5 支付场景")


@with_config(ORDER_CONFIG)
class PartnerPayer(TypedDict, total=False):
    sp_openid: Annotated[
        str,
        Field(min_length=1, max_length=128, description="用户在服务商应用中的 OpenID"),
    ]
    sub_openid: Annotated[
        str,
        Field(min_length=1, max_length=128, description="用户在子商户应用中的 OpenID"),
    ]


class PartnerJSAPIPrepayRequest(PartnerPrepayRequest):
    payer: PartnerPayer = Field(description="支付用户在本次调起应用中的身份")

    @model_validator(mode="after")
    def _check_payer(self):
        if len(self.payer) != 1:
            raise ValueError("Supply exactly one of sp_openid and sub_openid")
        if "sub_openid" in self.payer and self.sub_appid is None:
            raise ValueError("sub_openid requires sub_appid")
        return self


class PartnerOrderPayer(BaseResponse):
    sp_open_id: Optional[str] = Field(
        None, alias="sp_openid", description="用户在服务商应用中的 OpenID"
    )
    sub_open_id: Optional[str] = Field(
        None, alias="sub_openid", description="用户在子商户应用中的 OpenID"
    )


class PartnerOrderResponse(BaseResponse):
    sp_mch_id: str = Field(alias="sp_mchid", description="服务商商户号")
    sp_app_id: str = Field(alias="sp_appid", description="服务商应用 ID")
    sub_mch_id: str = Field(alias="sub_mchid", description="子商户号")
    sub_app_id: Optional[str] = Field(
        None, alias="sub_appid", description="子商户应用 ID"
    )
    out_trade_no: str = Field(max_length=32, description="商户订单号")
    transaction_id: Optional[str] = Field(
        None, max_length=32, description="微信支付订单号"
    )
    trade_type: Optional[str] = Field(None, max_length=16, description="交易类型")
    trade_state: str = Field(max_length=32, description="交易状态")
    trade_state_desc: str = Field(max_length=256, description="交易状态描述")
    bank_type: Optional[str] = Field(None, max_length=32, description="银行类型")
    attach: Optional[str] = Field(None, max_length=128, description="商户数据包")
    success_time: Optional[str] = Field(None, max_length=64, description="支付完成时间")
    payer: Optional[PartnerOrderPayer] = Field(None, description="支付者信息")
    amount: Optional[GetOrderAmount] = Field(None, description="订单金额")
    scene_info: Optional[GetOrderSceneInfo] = Field(None, description="场景信息")
    promotion_detail: Optional[list[GetOrderPromotionDetail]] = Field(
        None, description="优惠功能"
    )
