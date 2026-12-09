"""支付调起参数保留各端 SDK 约定的字段名和大小写。"""

from typing import Literal, Union

from pydantic import ConfigDict, with_config
from typing_extensions import NotRequired, TypedDict


class WebPayment(TypedDict):
    timeStamp: str
    nonceStr: str
    package: str
    signType: Literal["RSA"]
    paySign: str
    appId: NotRequired[str]


class AppPaymentBase(TypedDict):
    timeStamp: str
    nonceStr: str
    appId: str
    partnerId: str
    prepayId: str
    sign: str


class AppPayment(AppPaymentBase):
    packageValue: Literal["Sign=WXPay"]


class IOSPayment(AppPaymentBase):
    package: Literal["Sign=WXPay"]


PaymentParams = Union[WebPayment, AppPayment, IOSPayment]


class MedicalPayment(TypedDict):
    mixTradeNo: str
    appid: NotRequired[str]
    timeStamp: NotRequired[str]
    nonceStr: NotRequired[str]
    package: NotRequired[str]
    signType: NotRequired[Literal["RSA"]]
    paySign: NotRequired[str]


class TransferConfirmation(TypedDict):
    mchId: str
    appId: str
    package: str


class AppBusinessView(TypedDict):
    businessType: str
    query: str


TransferParams = Union[TransferConfirmation, AppBusinessView]


class WebBusinessView(TypedDict):
    businessType: str
    queryString: str


class MiniBusinessView(TypedDict):
    businessType: str
    extraData: dict[str, str]


class MiniProgramLaunch(TypedDict):
    appId: str
    path: str
    extraData: dict[str, str]


class ExternalLaunch(TypedDict):
    userName: str
    path: str


MiniProgramParams = Union[MiniProgramLaunch, ExternalLaunch]
ScoreParams = Union[
    AppBusinessView, WebBusinessView, MiniBusinessView, MiniProgramLaunch
]


@with_config(ConfigDict(extra="allow"))
class Coupon(TypedDict):
    stock_id: str
    out_request_no: str
    coupon_code: NotRequired[str]
    customize_send_time: NotRequired[str]
    create_coupon_merchant: NotRequired[str]


class CouponLaunch(TypedDict):
    send_coupon_merchant: str
    send_coupon_params: list[Coupon]
    sign: str
