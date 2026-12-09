import re
from typing import Literal, Optional, Union

from pydantic import Field, model_validator

from .....core.models import BaseResponse
from .._request import V2Request, XMLPositiveInteger


class PayWwSpTransToPocketRequest(V2Request):
    partner_trade_no: str = Field(
        min_length=1, description="商户生成的员工付款订单号。"
    )
    open_id: str = Field(
        alias="openid", min_length=1, description="收款员工在应用下的 OpenID。"
    )
    amount: XMLPositiveInteger = Field(description="向员工支付的金额，单位为分。")
    desc: str = Field(min_length=1, description="本次付款的说明。")
    check_name: Literal["FORCE_CHECK", "NO_CHECK"] = Field(
        description="收款人姓名校验方式，FORCE_CHECK 要求校验，NO_CHECK 跳过校验。",
    )
    sp_bill_create_ip: str = Field(
        alias="spbill_create_ip",
        min_length=1,
        description="发起付款请求的机器 IP 地址。",
    )
    ww_msg_type: Literal["NORMAL_MSG", "APPROVAL_MSG"] = Field(
        description="员工收到的付款消息类型，NORMAL_MSG 为普通付款，APPROVAL_MSG 为审批付款。",
    )
    act_name: str = Field(min_length=1, description="此次发放款项的项目名称。")
    re_user_name: Optional[str] = Field(
        None, description="收款人真实姓名，FORCE_CHECK 时必填。"
    )
    approval_number: Optional[str] = Field(
        None, description="审批单号，审批付款时必填。"
    )
    approval_type: Optional[Union[int, str]] = Field(
        None, description="审批付款时填 1。"
    )

    @model_validator(mode="after")
    def check_employee_payment(self):
        if self.check_name == "FORCE_CHECK" and not (self.re_user_name or "").strip():
            raise ValueError("re_user_name is required for FORCE_CHECK")
        if self.ww_msg_type == "APPROVAL_MSG":
            if not (self.approval_number or "").strip():
                raise ValueError("approval_number is required for APPROVAL_MSG")
            if not re.fullmatch("0*1", str(self.approval_type)):
                raise ValueError("approval_type must be 1 for APPROVAL_MSG")
        return self


class QueryWwSpTransToPocketRequest(V2Request):
    partner_trade_no: str = Field(
        min_length=1, description="商户生成的员工付款订单号。"
    )


class EmployeePaymentResponse(BaseResponse):
    partner_trade_no: str = Field(description="商户订单号")
    payment_no: str = Field(description="微信付款单号")
    payment_time: str = Field(description="付款成功时间")


class EmployeePaymentQueryResponse(BaseResponse):
    partner_trade_no: str = Field(description="商户订单号")
    detail_id: str = Field(description="微信付款单号")
    status: str = Field(description="员工付款状态")
