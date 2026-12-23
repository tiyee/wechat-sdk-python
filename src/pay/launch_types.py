"""支付调起参数保留各端 SDK 约定的字段名和大小写."""

from typing import Literal, Union

from pydantic import ConfigDict, with_config
from typing_extensions import NotRequired, TypedDict


class WebPayment(TypedDict):
    """网页调起支付的参数.

    Attributes:
        timeStamp: 时间戳。
        nonceStr: 随机串。
        package: 以 prepay_id= 开头的预支付会话信息。
        signType: 签名类型。
        paySign: 支付签名。
        appId: 应用 AppID。
    """

    timeStamp: str
    nonceStr: str
    package: str
    signType: Literal["RSA"]
    paySign: str
    appId: NotRequired[str]


class AppPaymentBase(TypedDict):
    """应用调起支付的公共参数.

    Attributes:
        timeStamp: 时间戳。
        nonceStr: 随机串。
        appId: 应用 AppID。
        partnerId: 合作商户号。
        prepayId: 预支付会话标识。
        sign: 签名。
    """

    timeStamp: str
    nonceStr: str
    appId: str
    partnerId: str
    prepayId: str
    sign: str


class AppPayment(AppPaymentBase):
    """应用调起支付的签名参数.

    Attributes:
        packageValue: 固定为 Sign=WXPay。
    """

    packageValue: Literal["Sign=WXPay"]


class IOSPayment(AppPaymentBase):
    """iOS 调起支付的参数.

    Attributes:
        package: 固定为 Sign=WXPay。
    """

    package: Literal["Sign=WXPay"]


PaymentParams = Union[WebPayment, AppPayment, IOSPayment]


class MedicalPayment(TypedDict):
    """医保支付调起参数.

    Attributes:
        mixTradeNo: 混合支付交易号。
        appid: 应用 AppID。
        timeStamp: 时间戳。
        nonceStr: 随机串。
        package: 业务数据包。
        signType: 签名类型。
        paySign: 支付签名。
    """

    mixTradeNo: str
    appid: NotRequired[str]
    timeStamp: NotRequired[str]
    nonceStr: NotRequired[str]
    package: NotRequired[str]
    signType: NotRequired[Literal["RSA"]]
    paySign: NotRequired[str]


class TransferConfirmation(TypedDict):
    """用户确认收款的参数.

    Attributes:
        mchId: 商户号。
        appId: 应用 AppID。
        package: 业务数据包。
    """

    mchId: str
    appId: str
    package: str


class AppBusinessView(TypedDict):
    """应用调起微信业务页面的参数.

    Attributes:
        businessType: 业务类型。
        query: 查询参数。
    """

    businessType: str
    query: str


TransferParams = Union[TransferConfirmation, AppBusinessView]


class WebBusinessView(TypedDict):
    """网页调起微信业务页面的参数.

    Attributes:
        businessType: 业务类型。
        queryString: 查询字符串。
    """

    businessType: str
    queryString: str


class MiniBusinessView(TypedDict):
    """小程序调起微信业务页面的参数.

    Attributes:
        businessType: 业务类型。
        extraData: 跳转附加数据。
    """

    businessType: str
    extraData: dict[str, str]


class MiniProgramLaunch(TypedDict):
    """调起小程序的路径和附加数据.

    Attributes:
        appId: 应用 AppID。
        path: 页面路径。
        extraData: 跳转附加数据。
    """

    appId: str
    path: str
    extraData: dict[str, str]


class ExternalLaunch(TypedDict):
    """外部应用调起微信的参数.

    Attributes:
        userName: 用户名。
        path: 页面路径。
    """

    userName: str
    path: str


MiniProgramParams = Union[MiniProgramLaunch, ExternalLaunch]
ScoreParams = Union[
    AppBusinessView, WebBusinessView, MiniBusinessView, MiniProgramLaunch
]


@with_config(ConfigDict(extra="allow"))
class Coupon(TypedDict):
    """优惠券标识及扩展信息.

    Attributes:
        stock_id: 库存 ID。
        out_request_no: 商户请求单号。
        coupon_code: 优惠券码。
        customize_send_time: 自定义发送时间。
        create_coupon_merchant: 制券商户。
    """

    stock_id: str
    out_request_no: str
    coupon_code: NotRequired[str]
    customize_send_time: NotRequired[str]
    create_coupon_merchant: NotRequired[str]


class CouponLaunch(TypedDict):
    """客户端领券参数.

    Attributes:
        send_coupon_merchant: 发券商户。
        send_coupon_params: 发券参数。
        sign: 签名。
    """

    send_coupon_merchant: str
    send_coupon_params: list[Coupon]
    sign: str
