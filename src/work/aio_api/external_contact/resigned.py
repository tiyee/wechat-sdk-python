# Generated from src/work/api/external_contact/resigned.py by tools/generate_aio_api.py.
"""企业微信客户联系离职继承接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.external_contact.resigned import (
    TransferCustomerBody,
    TransferCustomerResponse,
    TransferResultBody,
    TransferResultResponse,
)
from .. import WorkAPI


class ResignedAPI(WorkAPI):
    """企业微信客户联系离职继承接口."""

    async def transfer_customer(
        self, **fields: Unpack[TransferCustomerBody]
    ) -> TransferCustomerResponse:
        """接口英文名：transfer_customer.

        该接口用于分配离职成员的客户。

        Args:
            **fields (Unpack[TransferCustomerBody]): 必填参数为 handover_user_id、takeover_user_id、external_user_id。按 TransferCustomerBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            TransferCustomerResponse: 包含 customer。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94081
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/resigned/transfer_customer",
            json=self._checked_body(TransferCustomerBody, fields),
            result_processor=response_parser(TransferCustomerResponse),
        )

    async def transfer_result(
        self, **fields: Unpack[TransferResultBody]
    ) -> TransferResultResponse:
        """接口英文名：transfer_result.

        该接口用于查询客户接替状态。

        Args:
            **fields (Unpack[TransferResultBody]): 必填参数为 handover_user_id、takeover_user_id。按 TransferResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            TransferResultResponse: 包含 customer、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94082
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/resigned/transfer_result",
            json=self._checked_body(TransferResultBody, fields),
            result_processor=response_parser(TransferResultResponse),
        )
