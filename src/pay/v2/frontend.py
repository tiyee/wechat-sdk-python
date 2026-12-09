"""Frontend parameters signed with the merchant's V2 API key."""

import secrets
import time
from typing import Literal, Optional

from ...core.request import validate_request
from .._frontend import _query, _score_view
from ..launch_types import Coupon, CouponLaunch, ScoreParams
from ._resource import V2Resource


class PayV2Frontend(V2Resource):
    BASE_URL = "https://action.weixin.qq.com/"

    @validate_request
    def score_detail(
        self, *, channel: str, service_id: str, out_order_no: str
    ) -> ScoreParams:
        """接口英文名：wx.openBusinessView

        该接口用于使用 V2 商户密钥签署支付分服务订单详情页参数。

        :param channel: 调起支付页面的客户端渠道。
        :type channel: str
        :param service_id: 支付分服务 ID。
        :type service_id: str
        :param out_order_no: 商户服务订单号。
        :type out_order_no: str
        :returns: ScoreParams 字典。支付分订单详情页的跳转参数，包含按当前渠道编码的签名业务字段。
        :rtype: ScoreParams

        https://pay.weixin.qq.com/doc/v3/merchant/4012587983.md
        """
        values = {
            "mch_id": self.client.mch_id,
            "service_id": service_id,
            "out_order_no": out_order_no,
            "timestamp": str(int(time.time())),
            "nonce_str": secrets.token_hex(16),
            "sign_type": "HMAC-SHA256",
        }
        values["sign"] = self.client.sign(values)
        return _score_view(channel, "wxpayScoreDetail", "pages/record/detail", values)

    @validate_request
    def coupon_plugin(self, *, coupons: list[Coupon]) -> CouponLaunch:
        """接口英文名：send-coupon

        该接口用于生成小程序发券插件所需的券列表和签名。

        :param coupons: 参与本次发券的券批次和发券请求号。
        :type coupons: list[Coupon]
        :returns: CouponLaunch 字典。发券商户号、原始券列表 send_coupon_params 和商户签名 sign。
        :rtype: CouponLaunch

        https://pay.weixin.qq.com/doc/v3/merchant/4012285674.md
        """
        signing = {"send_coupon_merchant": self.client.mch_id}
        if not coupons:
            raise ValueError("Provide at least one coupon")
        for i, coupon in enumerate(coupons):
            name: Literal[
                "stock_id",
                "out_request_no",
                "coupon_code",
                "customize_send_time",
                "create_coupon_merchant",
            ]
            for name in ("stock_id", "out_request_no"):
                signing[f"{name}{i}"] = coupon[name]
            for name in (
                "coupon_code",
                "customize_send_time",
                "create_coupon_merchant",
            ):
                if name in coupon:
                    signing[f"{name}{i}"] = coupon[name]
        return {
            "send_coupon_merchant": self.client.mch_id,
            "send_coupon_params": coupons,
            "sign": self.client.sign(signing),
        }

    @validate_request
    def coupon_url(
        self,
        *,
        stock_id: str,
        out_request_no: str,
        open_id: str,
        coupon_code: Optional[str] = None,
        customize_send_time: Optional[str] = None,
    ) -> str:
        """接口英文名：GET /busifavor/getcouponinfo

        该接口用于生成 H5 领券链接和发券签名。

        :param stock_id: 微信支付券批次ID。
        :type stock_id: str
        :param out_request_no: 发券凭证， 可包含英文字母、数字、竖线、下划线、星号和连字符，不允许出现其他不合法符号，需在单个批次单个用户下确保唯一性。
        :type out_request_no: str
        :param open_id: 目标发券的用户OpenID。
        :type open_id: str
        :param coupon_code: 如果批次配置了 code 模式为“商户发放时接口指定券 code”，则必填，其他模式无需填写。
        :type coupon_code: Optional[str]
        :param customize_send_time: 自定义发券时间。
        :type customize_send_time: Optional[str]
        :returns: 含签名和发券参数的 H5 领券链接。
        :rtype: str

        https://pay.weixin.qq.com/doc/v3/merchant/4012285783.md
        """
        values = {
            "stock_id": stock_id,
            "out_request_no": out_request_no,
            "send_coupon_merchant": self.client.mch_id,
            "open_id": open_id,
        }
        if coupon_code is not None:
            values["coupon_code"] = coupon_code
        values["sign"] = self.client.sign(values)
        if customize_send_time is not None:
            values["customize_send_time0"] = customize_send_time
        return (
            str(self._url("/busifavor/getcouponinfo"))
            + "?"
            + _query(values)
            + "#wechat_pay&wechat_redirect"
        )
