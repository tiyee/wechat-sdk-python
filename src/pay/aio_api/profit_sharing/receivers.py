# Generated from src/pay/api/profit_sharing/receivers.py by tools/generate_aio_api.py.
from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ..._resource import PayResource
from ...models.profit_sharing.receivers import (
    AddRequest,
    AddResponse,
    DeleteRequest,
    DeleteResponse,
)


class ReceiversAPI(PayResource):
    @renamed_keywords(type="receiver_type")
    @validate_request
    async def add(
        self,
        *,
        receiver_type: str,
        account: str,
        name: Optional[str] = None,
        relation_type: str,
        custom_relation: Optional[str] = None,
    ) -> AddResponse:
        """接口英文名：POST /v3/profitsharing/receivers/add

        该接口用于添加分账接收方。

        :param receiver_type: 接收方类型。
        :type receiver_type: str
        :param account: 接收方账号。
        :type account: str
        :param name: 分账接收方全称。传入明文，由 Client 加密后发送。
        :type name: Optional[str]
        :param relation_type: 与分账方的关系类型。
        :type relation_type: str
        :param custom_relation: 自定义的分账关系。
        :type custom_relation: Optional[str]
        :returns: AddResponse 对象，包含 type、account、name、relation_type 等字段。
        :rtype: AddResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012528995.md
        """
        return await self.client._sensitive_request(
            "POST",
            self._url("/v3/profitsharing/receivers/add"),
            AddRequest(
                appid=self.client._require_credential("app_id"),
                type=receiver_type,
                account=account,
                name=name,
                relation_type=relation_type,
                custom_relation=custom_relation,
            ).to_payload(),
            ("name",),
            asynchronous=True,
            result_processor=response_parser(AddResponse),
        )

    @renamed_keywords(type="receiver_type")
    @validate_request
    async def delete(self, *, receiver_type: str, account: str) -> DeleteResponse:
        """接口英文名：POST /v3/profitsharing/receivers/delete

        该接口用于删除分账接收方。

        :param receiver_type: 接收方类型。
        :type receiver_type: str
        :param account: 接收方账号。
        :type account: str
        :returns: DeleteResponse 对象，包含 type、account。
        :rtype: DeleteResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012529590.md
        """
        return await self._arequest(
            "POST",
            "/v3/profitsharing/receivers/delete",
            json=DeleteRequest(
                appid=self.client._require_credential("app_id"),
                type=receiver_type,
                account=account,
            ).to_payload(),
            result_processor=response_parser(DeleteResponse),
        )
