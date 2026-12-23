# Generated from src/pay/aipay/x402.py by tools/generate_aio_api.py.
"""SkillHub x402 preorder resource."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ..client import X402API, X402Client
from ..client import X402Credential as X402Credential
from ..models.x402 import (
    X402PrepayRequest,
    X402PrepayResponse,
)


class PreorderAPI(X402API):
    """微信支付智能体支付 x402 支付接口."""

    def __init__(self, client: "X402Client") -> None:
        """将当前接口资源绑定到客户端.

        Args:
            client ('X402Client'): 绑定的客户端实例。
        """
        if not isinstance(client, X402Client):
            raise TypeError(
                f"PreorderAPI requires X402Client, got {type(client).__name__}"
            )
        super().__init__(client)

    @validate_request
    async def prepay(self, *, payment_required: dict) -> X402PrepayResponse:
        """接口英文名：POST /aipay/preorder.

        该接口用于将已有支付信息换取 x402 一次性支付凭证。

        Args:
            payment_required (dict): 预下单信息。

                - skill_info（对象，Skill 信息）
                - pay_type（str，支付类型）
                - pay_mode（str，付费方式）
                - expires_at（str，授权超时时间）
                - pay_items（对象列表，支付信息列表）

        Returns:
            X402PrepayResponse: payment_code 表示一次性支付凭证。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4035576740.md
        """
        return await self._arequest(
            "POST",
            "/aipay/preorder",
            json=X402PrepayRequest(payment_required=payment_required).to_payload(),
            result_processor=response_parser(X402PrepayResponse),
        )
