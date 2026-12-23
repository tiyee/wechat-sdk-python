# Generated from src/channels/api/local_life/cancel.py by tools/generate_aio_api.py.
"""视频号本地生活撤销核销接口."""

from typing import List, Optional

from ....core.request import JSON, validate_request
from ....core.responses import response_parser
from ...models.local_life.cancel import (
    WithdrawConsumeRequest,
    WithdrawConsumeResponse,
)
from .._api import ChannelsAPI


class CancelAPI(ChannelsAPI):
    """视频号本地生活撤销核销接口."""

    @validate_request
    async def withdraw_consume(
        self,
        *,
        revoke_request_no: str,
        reovke_vouchers: List[JSON],
        consume_request_no: Optional[str] = None,
    ) -> WithdrawConsumeResponse:
        """接口英文名：withdrawconsume.

        该接口用于撤销用户团购券的核销记录。

        Args:
            revoke_request_no (str): 撤销操作幂等串，商户自定义，请保证在小店下唯一。
            reovke_vouchers (List[JSON]): 待撤回核销的券列表，最多10张，需要属于同一个订单，不能为空。
                每个元素使用以下字段。

                - encrypted_code（str，券加密code，和券code二选一）
                - code（str，券code，和券加密code二选一）
                - sku_id（str，商品下的skuid,填写code时必填）
                - cancel_count（数值，已废弃）
            consume_request_no (Optional[str]): 撤销核销次卡时必须要传此字段，说明撤销的核销单号。

        Returns:
            WithdrawConsumeResponse: 包含 voucher_list、fail_voucher_list。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/cancel/api_withdrawconsume.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/voucher/revoke",
            json=WithdrawConsumeRequest(
                revoke_request_no=revoke_request_no,
                reovke_vouchers=reovke_vouchers,
                consume_request_no=consume_request_no,
            ).to_payload(),
            result_processor=response_parser(WithdrawConsumeResponse),
        )
