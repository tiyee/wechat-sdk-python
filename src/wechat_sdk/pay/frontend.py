"""Server-generated parameters consumed by WeChat payment clients."""

import secrets
import time
from typing import Literal, Optional, overload

from wechat_sdk.pay.launch_types import (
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

from ._frontend import _query, _score_view
from ._resource import PayResource


class PayFrontend(PayResource):
    @overload
    def payment(
        self, *, channel: Literal["miniapp", "jsapi"], prepay_id: str
    ) -> WebPayment: ...
    @overload
    def payment(self, *, channel: Literal["app"], prepay_id: str) -> AppPayment: ...
    @overload
    def payment(self, *, channel: Literal["ios"], prepay_id: str) -> IOSPayment: ...
    @overload
    def payment(self, *, channel: str, prepay_id: str) -> PaymentParams: ...

    def payment(self, *, channel: str, prepay_id: str) -> PaymentParams:
        """接口英文名：wx.requestPayment

        该接口用于为普通或合单订单生成 JSAPI、小程序或 APP 调起支付的参数与签名。

        :param channel: 调起支付页面的客户端渠道。
        :type channel: str
        :param prepay_id: 下单接口返回的预支付交易会话标识。
        :type prepay_id: str
        :returns: PaymentParams 字典。按 channel 返回签名参数。小程序和 JSAPI 使用 paySign，App 使用 sign。
        :rtype: PaymentParams

        https://pay.weixin.qq.com/doc/v3/merchant/4012791898.md
        https://pay.weixin.qq.com/doc/v3/merchant/4012791857.md
        https://pay.weixin.qq.com/doc/v3/merchant/4013070351.md
        """
        appid = self.client._require_credential("app_id")
        app = channel in {"app", "ios"}
        if not app and channel not in {"miniapp", "jsapi"}:
            raise ValueError("Unknown signed payment channel")
        if not all(value and "\n" not in value for value in (appid, prepay_id)):
            raise ValueError("Invalid appid or prepay_id")
        timestamp, nonce = str(int(time.time())), secrets.token_hex(16)
        package = prepay_id if app else "prepay_id=" + prepay_id
        signature = self.client.sign(
            f"{appid}\n{timestamp}\n{nonce}\n{package}\n".encode()
        )
        if app:
            app_params: AppPaymentBase = {
                "timeStamp": timestamp,
                "nonceStr": nonce,
                "appId": appid,
                "partnerId": self.client.mch_id,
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
            result["appId"] = appid
        return result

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

    def parking(
        self, *, channel: str, openid: str, plate_number: str, plate_color: str
    ) -> MiniProgramParams:
        """接口英文名：wx.navigateToMiniProgram

        该接口用于生成支付分停车服务开通页的跳转参数。

        :param channel: 调起支付页面的客户端渠道。
        :type channel: str
        :param openid: 当前用户的 OpenID。
        :type openid: str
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
            "openid": openid,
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

    def parking_repayment(self, *, channel: str, openid: str) -> MiniProgramParams:
        """接口英文名：wx.navigateToMiniProgram

        该接口用于生成停车垫资还款小程序的跳转参数。

        :param channel: 调起支付页面的客户端渠道。
        :type channel: str
        :param openid: 此参数必传，用户在商户AppID下的唯一标识。
        :type openid: str
        :returns: MiniProgramParams 字典。停车还款页的跳转路径，以及当前渠道所需的小程序标识和业务参数。
        :rtype: MiniProgramParams

        https://pay.weixin.qq.com/doc/v3/merchant/4012284369.md
        """
        values = {
            "mchid": self.client.mch_id,
            "appid": self.client._require_credential("app_id"),
            "openid": openid,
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
    channel: str, appid: str, username: str, path: str, values: dict[str, str]
) -> MiniProgramParams:
    if channel == "miniapp":
        return {"appId": appid, "path": path, "extraData": values}
    if channel not in {"app", "h5"}:
        raise ValueError("Unknown mini program launch channel")
    return {"userName": username, "path": path + "?" + _query(values)}
