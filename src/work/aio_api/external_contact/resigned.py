# Generated from src/work/api/external_contact/resigned.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.external_contact.resigned import (
    TransferCustomerBody,
    TransferCustomerResponse,
    TransferResultBody,
    TransferResultResponse,
)


class ResignedAPI(WorkAPI):
    async def transfer_customer(
        self, **fields: Unpack[TransferCustomerBody]
    ) -> TransferCustomerResponse:
        """接口英文名：transfer_customer

        该接口用于分配离职成员的客户。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[TransferCustomerBody]
        :returns: TransferCustomerResponse 对象，保留微信返回的业务字段。
        :rtype: TransferCustomerResponse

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
        """接口英文名：transfer_result

        该接口用于查询客户接替状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[TransferResultBody]
        :returns: TransferResultResponse 对象，保留微信返回的业务字段。
        :rtype: TransferResultResponse

        https://developer.work.weixin.qq.com/document/path/94082
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/resigned/transfer_result",
            json=self._checked_body(TransferResultBody, fields),
            result_processor=response_parser(TransferResultResponse),
        )
