"""视频号本地生活撤销核销的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse
from ._shared import (
    WithdrawConsumeFailVoucherList,
    WithdrawConsumeVoucherList,
)


class ReovkeVouchersFields(RequestFields, total=False):
    """待撤回核销的券条目.

    Attributes:
        encrypted_code: 加密券码，与 code 二选一。
        code: 明文券码，与 encrypted_code 二选一。
        sku_id: 商品所在的 SKU 标识，使用 code 时必填。
        cancel_count: 取消数量。
    """

    encrypted_code: Optional[str]
    code: Optional[str]
    sku_id: Optional[str]
    cancel_count: Optional[JSONNumber]


class WithdrawConsumeResponse(BaseResponse):
    """撤销用户团购券的核销记录的响应数据.

    Attributes:
        voucher_list: 用户券详情。
        fail_voucher_list: 无法操作的券，在明确有券无法核销时返回，含无法核销原因。
    """

    voucher_list: Optional[list[WithdrawConsumeVoucherList]] = Field(
        None, description="用户券详情"
    )
    fail_voucher_list: Optional[list[WithdrawConsumeFailVoucherList]] = Field(
        None, description="无法操作的券，在明确有券无法核销时返回，含无法核销原因"
    )


class WithdrawConsumeRequest(BaseRequest):
    """撤销用户团购券的核销记录的请求参数.

    Attributes:
        revoke_request_no: 撤销操作幂等串，商户自定义，请保证在小店下唯一。
        reovke_vouchers: 待撤回核销的券列表，最多10张，需要属于同一个订单，不能为空。
        consume_request_no: 撤销核销次卡时必须要传此字段，说明撤销的核销单号。
    """

    revoke_request_no: str = Field(
        description="撤销操作幂等串，商户自定义，请保证在小店下唯一。"
    )
    reovke_vouchers: List[RequestObject[ReovkeVouchersFields]] = Field(
        min_length=1,
        max_length=10,
        description="待撤回核销的券列表，最多10张，需要属于同一个订单，不能为空。",
    )
    consume_request_no: Optional[str] = Field(
        None, description="撤销核销次卡时必须要传此字段，说明撤销的核销单号。"
    )
