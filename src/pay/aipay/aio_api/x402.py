# Generated from src/pay/aipay/x402.py by tools/generate_aio_api.py.
"""SkillHub x402 preorder resource."""

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay.aipay.models.x402 import X402PrepayRequest, X402PrepayResponse

from ..client import X402API, X402Client
from ..client import X402Credential as X402Credential


class PreorderAPI(X402API):
    def __init__(self, client: "X402Client") -> None:
        if not isinstance(client, X402Client):
            raise TypeError(
                f"PreorderAPI requires X402Client, got {type(client).__name__}"
            )
        super().__init__(client)

    @validate_request
    async def prepay(self, *, payment_required: dict) -> X402PrepayResponse:
        """接口英文名：POST /aipay/preorder

        该接口用于将已有支付信息换取 x402 一次性支付凭证。

        :param payment_required: 预下单信息。

            - skill_info（对象，Skill 信息）
            - pay_type（str，支付类型）
            - pay_mode（str，付费方式）
            - expires_at（str，授权超时时间）
            - pay_items（对象列表，支付信息列表）

        :type payment_required: dict
        :returns: X402PrepayResponse 对象中的 payment_code 表示一次性支付凭证。
        :rtype: X402PrepayResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4035576740.md
        """
        return await self._arequest(
            "POST",
            "/aipay/preorder",
            json=X402PrepayRequest(payment_required=payment_required).to_payload(),
            result_processor=response_parser(X402PrepayResponse),
        )
