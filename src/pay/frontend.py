"""Server-generated parameters consumed by WeChat payment clients."""

import secrets
import time
from typing import Literal, Optional, overload

from ..core.request import renamed_keywords, validate_request
from ._frontend import _query, _score_view
from ._resource import PayResource
from .launch_types import (
    AppPayment,
    AppPaymentBase,
    IOSPayment,
    MedicalPayment,
    MiniProgramParams,
    PaymentParams,
    ScoreParams,
    TransferConfirmation,
    TransferParams,
    WebPayment,
)


class PayFrontend(PayResource):
    @overload
    def payment(
        self,
        *,
        channel: Literal["miniapp", "jsapi"],
        prepay_id: str,
        sub_app_id: Optional[str] = None,
    ) -> WebPayment: ...
    @overload
    def payment(
        self,
        *,
        channel: Literal["app"],
        prepay_id: str,
        sub_app_id: Optional[str] = None,
        sub_mch_id: Optional[str] = None,
    ) -> AppPayment: ...
    @overload
    def payment(
        self,
        *,
        channel: Literal["ios"],
        prepay_id: str,
        sub_app_id: Optional[str] = None,
        sub_mch_id: Optional[str] = None,
    ) -> IOSPayment: ...
    @overload
    def payment(
        self,
        *,
        channel: str,
        prepay_id: str,
        sub_app_id: Optional[str] = None,
        sub_mch_id: Optional[str] = None,
    ) -> PaymentParams: ...

    @renamed_keywords(sub_appid="sub_app_id", sub_mchid="sub_mch_id")
    @validate_request
    def payment(
        self,
        *,
        channel: str,
        prepay_id: str,
        sub_app_id: Optional[str] = None,
        sub_mch_id: Optional[str] = None,
    ) -> PaymentParams:
        """接口英文名：wx.requestPayment

        该接口用于为普通、服务商或合单订单生成 JSAPI、小程序或 APP 调起支付的参数与签名。

        :param channel: 调起支付页面的客户端渠道。
        :type channel: str
        :param prepay_id: 下单接口返回的预支付交易会话标识。
        :type prepay_id: str
        :param sub_app_id: 由子商户应用调起支付时，传入原订单的 sub_appid。
        :type sub_app_id: Optional[str]
        :param sub_mch_id: 由子商户 App 调起时，传入与 sub_appid 绑定的子商户号。
        :type sub_mch_id: Optional[str]
        :returns: PaymentParams 字典。按 channel 返回签名参数。小程序和 JSAPI 使用 paySign，App 使用 sign。
        :rtype: PaymentParams

        https://pay.weixin.qq.com/doc/v3/merchant/4012791898.md
        https://pay.weixin.qq.com/doc/v3/merchant/4012791857.md
        https://pay.wechatpay.cn/doc/v3/partner/4013080233
        https://pay.weixin.qq.com/doc/v3/merchant/4013070351.md
        """
        app = channel in {"app", "ios"}
        if not app and channel not in {"miniapp", "jsapi"}:
            raise ValueError("Unknown signed payment channel")
        if app and (sub_app_id is None) != (sub_mch_id is None):
            raise ValueError("App payment requires both sub_app_id and sub_mch_id")
        if sub_mch_id is not None and (not app or not sub_mch_id.strip()):
            raise ValueError("sub_mch_id is only used for a sub-merchant App payment")
        app_id = (
            self.client._require_credential("app_id")
            if sub_app_id is None
            else sub_app_id
        )
        if not all(value and "\n" not in value for value in (app_id, prepay_id)):
            raise ValueError("Invalid app_id or prepay_id")
        timestamp, nonce = str(int(time.time())), secrets.token_hex(16)
        package = prepay_id if app else "prepay_id=" + prepay_id
        signature = self.client.sign(
            f"{app_id}\n{timestamp}\n{nonce}\n{package}\n".encode()
        )
        if app:
            app_params: AppPaymentBase = {
                "timeStamp": timestamp,
                "nonceStr": nonce,
                "appId": app_id,
                "partnerId": sub_mch_id
                if sub_mch_id is not None
                else self.client.mch_id,
                "prepayId": prepay_id,
                "sign": signature,
            }
            if channel == "ios":
                return {**app_params, "package": "Sign=WXPay"}
            return {**app_params, "packageValue": "Sign=WXPay"}
        result: WebPayment = {
            "timeStamp": timestamp,
            "nonceStr": nonce,
            "package": package,
            "signType": "RSA",
            "paySign": signature,
        }
        if channel == "jsapi":
            result["appId"] = app_id
        return result

    @validate_request
    def medical(
        self, *, channel: str, mix_trade_no: str, prepay_id: Optional[str] = None
    ) -> MedicalPayment:
        """接口英文名：wx.requestMedicalInsurancePay

        该接口用于生成纯医保或含自费部分的医保混合支付调起参数。

        :param channel: 调起支付页面的客户端渠道。
        :type channel: str
        :param mix_trade_no: 医保混合交易单号。
        :type mix_trade_no: str
        :param prepay_id: 下单接口返回的预支付交易会话标识。
        :type prepay_id: Optional[str]
        :returns: MedicalPayment 字典。医保混合交易单号 mixTradeNo。传入 prepay_id 时还包含自费部分的签名参数。
        :rtype: MedicalPayment

        https://pay.weixin.qq.com/doc/v3/merchant/4016781545.md
        https://pay.weixin.qq.com/doc/v3/merchant/4016781549.md
        """
        if channel not in {"jsapi", "miniapp"}:
            raise ValueError("Expected jsapi or miniapp")
        result: MedicalPayment = {"mixTradeNo": mix_trade_no}
        if prepay_id is not None:
            result.update(self.payment(channel="miniapp", prepay_id=prepay_id))
        if channel == "jsapi":
            result["appid"] = self.client._require_credential("app_id")
        return result

    @validate_request
    def transfer(self, *, channel: str, package_info: str) -> TransferParams:
        """接口英文名：requestMerchantTransfer

        该接口用于生成用户确认转账收款或免确认收款授权的调起参数。

        :param channel: 调起支付页面的客户端渠道。
        :type channel: str
        :param package_info: 微信转账接口返回的收款确认凭据。
        :type package_info: str
        :returns: TransferParams 字典。JSAPI 返回 mchId、appId 和 package。App 返回 businessType 和编码后的 query。
        :rtype: TransferParams

        https://pay.weixin.qq.com/doc/v3/merchant/4012716430.md
        https://pay.weixin.qq.com/doc/v3/merchant/4015930512.md
        """
        values: TransferConfirmation = {
            "mchId": self.client.mch_id,
            "appId": self.client._require_credential("app_id"),
            "package": package_info,
        }
        if channel == "jsapi":
            return values
        if channel != "app":
            raise ValueError("Expected jsapi or app")
        return {"businessType": "requestMerchantTransfer", "query": _query(values)}

    @validate_request
    def score_confirm(self, *, channel: str, package: str) -> ScoreParams:
        """接口英文名：wx.openBusinessView

        该接口用于生成支付分服务订单确认页的调起参数。

        :param channel: 调起支付页面的客户端渠道。
        :type channel: str
        :param package: 支付分服务订单返回的调起凭据。
        :type package: str
        :returns: ScoreParams 字典。当前渠道打开支付分确认页所需的业务类型、查询串或小程序跳转参数。
        :rtype: ScoreParams

        https://pay.weixin.qq.com/doc/v3/merchant/4012587945.md
        """
        return _score_view(
            channel, "wxpayScoreUse", "pages/use/use", {"package": package}
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    def parking(
        self, *, channel: str, open_id: str, plate_number: str, plate_color: str
    ) -> MiniProgramParams:
        """接口英文名：wx.navigateToMiniProgram

        该接口用于生成支付分停车服务开通页的跳转参数。

        :param channel: 调起支付页面的客户端渠道。
        :type channel: str
        :param open_id: 当前用户的 OpenID。
        :type open_id: str
        :param plate_number: 车牌号。
        :type plate_number: str
        :param plate_color: 车牌颜色。
        :type plate_color: str
        :returns: MiniProgramParams 字典。小程序渠道返回 appId、path 和 extraData。App 和 H5 返回 userName 和带查询串的 path。
        :rtype: MiniProgramParams

        https://pay.weixin.qq.com/doc/v3/merchant/4012284186.md
        """
        values = {
            "mchid": self.client.mch_id,
            "openid": open_id,
            "plate_number": plate_number,
            "plate_color": plate_color,
            "trade_scene": "PARKING",
        }
        return _mini_program(
            channel,
            "wxbcad394b3d99dac9",
            "gh_518c42c65952",
            "pages/auth-creditpay/auth-creditpay",
            values,
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    def parking_repayment(self, *, channel: str, open_id: str) -> MiniProgramParams:
        """接口英文名：wx.navigateToMiniProgram

        该接口用于生成停车垫资还款小程序的跳转参数。

        :param channel: 调起支付页面的客户端渠道。
        :type channel: str
        :param open_id: 此参数必传，用户在商户AppID下的唯一标识。
        :type open_id: str
        :returns: MiniProgramParams 字典。停车还款页的跳转路径，以及当前渠道所需的小程序标识和业务参数。
        :rtype: MiniProgramParams

        https://pay.weixin.qq.com/doc/v3/merchant/4012284369.md
        """
        values = {
            "mchid": self.client.mch_id,
            "appid": self.client._require_credential("app_id"),
            "openid": open_id,
            "nonce_str": secrets.token_hex(16),
        }
        return _mini_program(
            channel,
            "wx5e73c65404eee268",
            "gh_5e259b7a73b1",
            "pages/invest_list/invest_list",
            values,
        )


def _mini_program(
    channel: str, app_id: str, username: str, path: str, values: dict[str, str]
) -> MiniProgramParams:
    if channel == "miniapp":
        return {"appId": app_id, "path": path, "extraData": values}
    if channel not in {"app", "h5"}:
        raise ValueError("Unknown mini program launch channel")
    return {"userName": username, "path": path + "?" + _query(values)}
