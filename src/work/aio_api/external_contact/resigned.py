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
            **fields (Unpack[TransferCustomerBody]): TransferCustomerBody 定义的关键字参数。
                handover_user_id: 必填。原跟进成员的userid，协议字段 handover_userid。
                takeover_user_id: 必填。接替成员的userid，协议字段 takeover_userid。
                external_user_id: 必填。客户的external_userid列表，最多一次转移100个客户，
                    协议字段 external_userid。

        Returns:
            TransferCustomerResponse: 包含 customer。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[TransferResultBody]): TransferResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                handover_user_id: 必填。原添加成员的userid，协议字段 handover_userid。
                takeover_user_id: 必填。接替成员的userid，协议字段 takeover_userid。
                cursor: 分页查询的cursor，每个分页返回的数据不会超过1000条；不填或为空表示获取第一个分页。

        Returns:
            TransferResultResponse: 包含 customer、next_cursor。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94082
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/resigned/transfer_result",
            json=self._checked_body(TransferResultBody, fields),
            result_processor=response_parser(TransferResultResponse),
        )
