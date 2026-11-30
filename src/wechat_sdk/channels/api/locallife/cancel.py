from typing import List, Optional

from wechat_sdk.channels.api._api import ChannelsAPI
from wechat_sdk.channels.models.locallife.cancel import (
    WithdrawConsumeRequest,
    WithdrawConsumeResponse,
)
from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)


class CancelAPI(ChannelsAPI):
    @validate_request
    def withdrawconsume(
        self,
        *,
        revoke_request_no: str,
        reovke_vouchers: List[JSON],
        consume_request_no: Optional[str] = None,
    ) -> AccountResponse[WithdrawConsumeResponse]:
        """接口英文名：withdrawconsume

        该接口用于撤销用户团购券的核销记录。

        :param revoke_request_no: 撤销操作幂等串，商户自定义，请保证在小店下唯一。
        :type revoke_request_no: str
        :param reovke_vouchers: 待撤回核销的券列表，最多10张，需要属于同一个订单，不能为空。
            每个元素使用以下字段。

            - encrypted_code（str，券加密code，和券code二选一）
            - code（str，券code，和券加密code二选一）
            - sku_id（str，商品下的skuid,填写code时必填）
            - cancel_count（数值，已废弃）

        :type reovke_vouchers: List[JSON]
        :param consume_request_no: 撤销核销次卡时必须要传此字段，说明撤销的核销单号。
        :type consume_request_no: Optional[str]
        :returns: WithdrawConsumeResponse 对象，包含 voucher_list、fail_voucher_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[WithdrawConsumeResponse]

        https://developers.weixin.qq.com/doc/channels/api/locallife/cancel/api_withdrawconsume.md
        """
        return self._request(
            "POST",
            "/channels/ec/voucher/revoke",
            json=WithdrawConsumeRequest(
                revoke_request_no=revoke_request_no,
                reovke_vouchers=reovke_vouchers,
                consume_request_no=consume_request_no,
            ).to_payload(),
            result_processor=account_response_parser(WithdrawConsumeResponse),
        )
