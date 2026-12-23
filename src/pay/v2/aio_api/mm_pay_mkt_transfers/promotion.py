# Generated from src/pay/v2/api/mm_pay_mkt_transfers/promotion.py by tools/generate_aio_api.py.
"""微信支付 V2 员工付款接口."""

from typing import Optional, Union

from .....core.request import renamed_keywords
from .....core.responses import response_parser
from ..._resource import V2Resource
from ...models.mm_pay_mkt_transfers.promotion import (
    EmployeePaymentQueryResponse,
    EmployeePaymentResponse,
    PayWwSpTransToPocketRequest,
    QueryWwSpTransToPocketRequest,
)


class PromotionAPI(V2Resource):
    """微信支付 V2 员工付款接口."""

    @renamed_keywords(openid="open_id", spbill_create_ip="sp_bill_create_ip")
    async def pay_ww_sp_trans_to_pocket(
        self,
        *,
        partner_trade_no: str,
        open_id: str,
        amount: Union[int, str],
        desc: str,
        check_name: str,
        sp_bill_create_ip: str,
        ww_msg_type: str,
        act_name: str,
        re_user_name: Optional[str] = None,
        approval_number: Optional[str] = None,
        approval_type: Optional[Union[int, str]] = None,
        **options: Union[int, str],
    ) -> EmployeePaymentResponse:
        """接口英文名：paywwsptrans2pocket.

        该接口用于向员工微信零钱付款。

        Args:
            partner_trade_no (str): 商户生成的员工付款订单号。
            open_id (str): 收款员工在应用下的 OpenID。
            amount (Union[int, str]): 向员工支付的金额，单位为分。
            desc (str): 本次付款的说明。
            check_name (str): 收款人姓名校验方式，FORCE_CHECK 要求校验，NO_CHECK 跳过校验。
            sp_bill_create_ip (str): 发起付款请求的机器 IP 地址。
            ww_msg_type (str): 员工收到的付款消息类型，NORMAL_MSG 为普通付款，APPROVAL_MSG 为审批付款。
            act_name (str): 此次发放款项的项目名称。
            re_user_name (Optional[str]): 收款人真实姓名，FORCE_CHECK 时必填。
            approval_number (Optional[str]): 审批单号，审批付款时必填。
            approval_type (Optional[Union[int, str]]): 审批付款时填 1。
            **options (Union[int, str]): 按微信支付 V2 协议字段名传入的其他业务参数。

        Returns:
            EmployeePaymentResponse: 包含付款单号和付款时间。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90278
        """
        return await self._call(
            "/mmpaymkttransfers/promotion/paywwsptrans2pocket",
            dict(
                partner_trade_no=partner_trade_no,
                openid=open_id,
                amount=amount,
                desc=desc,
                check_name=check_name,
                spbill_create_ip=sp_bill_create_ip,
                ww_msg_type=ww_msg_type,
                act_name=act_name,
                re_user_name=re_user_name,
                approval_number=approval_number,
                approval_type=approval_type,
                **options,
            ),
            asynchronous=True,
            request_model=PayWwSpTransToPocketRequest,
            default_processor=response_parser(EmployeePaymentResponse),
        )

    async def query_ww_sp_trans_to_pocket(
        self, *, partner_trade_no: str
    ) -> EmployeePaymentQueryResponse:
        """接口英文名：querywwsptrans2pocket.

        该接口用于查询给员工付款的订单状态。

        Args:
            partner_trade_no (str): 商户生成的员工付款订单号。

        Returns:
            EmployeePaymentQueryResponse: 包含单号和付款状态。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90279
        """
        return await self._call(
            "/mmpaymkttransfers/promotion/querywwsptrans2pocket",
            {"partner_trade_no": partner_trade_no},
            asynchronous=True,
            request_model=QueryWwSpTransToPocketRequest,
            default_processor=response_parser(EmployeePaymentQueryResponse),
        )

    paywwsptrans2pocket = pay_ww_sp_trans_to_pocket
    querywwsptrans2pocket = query_ww_sp_trans_to_pocket
