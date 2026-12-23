"""微信支付服务商交易的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, model_validator, with_config
from typing_extensions import TypedDict

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONObject,
)
from ...core.models import (
    EmptyResponse as EmptyResponse,
)
from .transactions import (
    GetOrderAmount,
    GetOrderPromotionDetail,
    GetOrderSceneInfo,
)
from .transactions.app import (
    AppPrepayResponse as AppPrepayResponse,
)
from .transactions.h5 import (
    H5PrepayResponse as H5PrepayResponse,
)
from .transactions.jsapi import (
    JSAPIPrepayResponse as JSAPIPrepayResponse,
)
from .transactions.native import (
    NativePrepayResponse as NativePrepayResponse,
)
from .transactions.requests import (
    ORDER_CONFIG,
    OrderAmount,
    OrderDetail,
)


class PartnerMerchants(BaseRequest):
    """服务商与子商户标识.

    Attributes:
        sp_mch_id: 服务商商户号。协议字段为 sp_mchid。
        sub_mch_id: 子商户号。协议字段为 sub_mchid。
    """

    sp_mch_id: str = Field(
        alias="sp_mchid", min_length=1, max_length=32, description="服务商商户号"
    )
    sub_mch_id: str = Field(
        alias="sub_mchid", min_length=1, max_length=32, description="子商户号"
    )


class PartnerPrepayRequest(PartnerMerchants):
    """服务商预下单请求参数.

    Attributes:
        sp_app_id: 服务商应用 ID。协议字段为 sp_appid。
        sub_app_id: 子商户应用 ID。协议字段为 sub_appid。
        description: 商品描述。
        out_trade_no: 商户订单号。
        time_expire: 支付结束时间。
        attach: 商户数据包。
        notify_url: 商户回调地址。
        goods_tag: 订单优惠标记。
        support_fapiao: 电子发票入口开放标识。
        amount: 订单金额。
        detail: 商品详情。
        scene_info: 场景信息。
        settle_info: 结算信息。
    """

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
    """服务商 H5 预下单请求参数.

    Attributes:
        scene_info: 用户终端和 H5 支付场景。
    """

    scene_info: JSONObject = Field(description="用户终端和 H5 支付场景")


@with_config(ORDER_CONFIG)
class PartnerPayer(TypedDict, total=False):
    """支付用户在本次调起应用中的身份的字段.

    Attributes:
        sp_openid: 用户在服务商应用中的 OpenID。
        sub_openid: 用户在子商户应用中的 OpenID。
    """

    sp_openid: Annotated[
        str,
        Field(min_length=1, max_length=128, description="用户在服务商应用中的 OpenID"),
    ]
    sub_openid: Annotated[
        str,
        Field(min_length=1, max_length=128, description="用户在子商户应用中的 OpenID"),
    ]


class PartnerJSAPIPrepayRequest(PartnerPrepayRequest):
    """服务商 JSAPI 预下单请求参数.

    Attributes:
        payer: 支付用户在本次调起应用中的身份。
    """

    payer: PartnerPayer = Field(description="支付用户在本次调起应用中的身份")

    @model_validator(mode="after")
    def _check_payer(self):
        """核对服务商下单时的付款人标识.

        Returns:
            通过校验的 PartnerJSAPIPrepayRequest 实例。
        """
        if len(self.payer) != 1:
            raise ValueError("Supply exactly one of sp_openid and sub_openid")
        if "sub_openid" in self.payer and self.sub_appid is None:
            raise ValueError("sub_openid requires sub_appid")
        return self


class PartnerOrderPayer(BaseResponse):
    """支付者信息.

    Attributes:
        sp_open_id: 用户在服务商应用中的 OpenID。协议字段为 sp_openid。
        sub_open_id: 用户在子商户应用中的 OpenID。协议字段为 sub_openid。
    """

    sp_open_id: Optional[str] = Field(
        None, alias="sp_openid", description="用户在服务商应用中的 OpenID"
    )
    sub_open_id: Optional[str] = Field(
        None, alias="sub_openid", description="用户在子商户应用中的 OpenID"
    )


class PartnerOrderResponse(BaseResponse):
    """服务商订单查询结果.

    Attributes:
        sp_mch_id: 服务商商户号。协议字段为 sp_mchid。
        sp_app_id: 服务商应用 ID。协议字段为 sp_appid。
        sub_mch_id: 子商户号。协议字段为 sub_mchid。
        sub_app_id: 子商户应用 ID。协议字段为 sub_appid。
        out_trade_no: 商户订单号。
        transaction_id: 微信支付订单号。
        trade_type: 交易类型。
        trade_state: 交易状态。
        trade_state_desc: 交易状态描述。
        bank_type: 银行类型。
        attach: 商户数据包。
        success_time: 支付完成时间。
        payer: 支付者信息。
        amount: 订单金额。
        scene_info: 场景信息。
        promotion_detail: 优惠功能。
    """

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
