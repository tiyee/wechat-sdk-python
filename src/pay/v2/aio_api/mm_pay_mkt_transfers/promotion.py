# Generated from src/pay/v2/api/mm_pay_mkt_transfers/promotion.py by tools/generate_aio_api.py.
from typing import Optional, Union

from wechat_sdk.core.request import renamed_keywords
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay.v2._resource import V2Resource, xml_positive_int
from wechat_sdk.pay.v2.models.mm_pay_mkt_transfers.promotion import (
    EmployeePaymentQueryResponse,
    EmployeePaymentResponse,
)


class PromotionAPI(V2Resource):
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
        """接口英文名：paywwsptrans2pocket

        该接口用于向员工微信零钱付款。

        :type partner_trade_no: str
        :type open_id: str
        :type amount: Union[int, str]
        :type desc: str
        :type check_name: str
        :type sp_bill_create_ip: str
        :type ww_msg_type: str
        :type act_name: str
        :param re_user_name: 收款人真实姓名，FORCE_CHECK 时必填。
        :type re_user_name: Optional[str]
        :param approval_number: 审批单号，审批付款时必填。
        :type approval_number: Optional[str]
        :param approval_type: 审批付款时填 1。
        :type approval_type: Optional[Union[int, str]]
        :type options: Union[int, str]
        :returns: EmployeePaymentResponse 对象，包含付款单号和付款时间。
        :rtype: EmployeePaymentResponse

        https://developer.work.weixin.qq.com/document/path/90278
        """
        xml_positive_int(amount, "amount")
        if check_name not in ("FORCE_CHECK", "NO_CHECK"):
            raise ValueError("check_name must be FORCE_CHECK or NO_CHECK")
        if check_name == "FORCE_CHECK" and not (
            isinstance(re_user_name, str) and re_user_name.strip()
        ):
            raise ValueError("re_user_name is required for FORCE_CHECK")
        if ww_msg_type not in ("NORMAL_MSG", "APPROVAL_MSG"):
            raise ValueError("ww_msg_type must be NORMAL_MSG or APPROVAL_MSG")
        if ww_msg_type == "APPROVAL_MSG":
            if not (approval_number and str(approval_number).strip()):
                raise ValueError("approval_number is required for APPROVAL_MSG")
            if (
                approval_type is None
                or xml_positive_int(approval_type, "approval_type") != 1
            ):
                raise ValueError("approval_type must be 1 for APPROVAL_MSG")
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
            default_processor=response_parser(EmployeePaymentResponse),
        )

    async def query_ww_sp_trans_to_pocket(
        self, *, partner_trade_no: str
    ) -> EmployeePaymentQueryResponse:
        """接口英文名：querywwsptrans2pocket

        该接口用于查询给员工付款的订单状态。

        :type partner_trade_no: str
        :returns: EmployeePaymentQueryResponse 对象，包含单号和付款状态。
        :rtype: EmployeePaymentQueryResponse

        https://developer.work.weixin.qq.com/document/path/90279
        """
        return await self._call(
            "/mmpaymkttransfers/promotion/querywwsptrans2pocket",
            {"partner_trade_no": partner_trade_no},
            asynchronous=True,
            default_processor=response_parser(EmployeePaymentQueryResponse),
        )

    paywwsptrans2pocket = pay_ww_sp_trans_to_pocket
    querywwsptrans2pocket = query_ww_sp_trans_to_pocket
