# Generated from src/work/api/exmail/app.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.exmail.app import (
    ComposeSendBody,
    GetEmailAliasResponse,
    GetMailListBody,
    GetMailListResponse,
    ReadMailBody,
    ReadMailResponse,
    UpdateEmailAliasBody,
)


class AppAPI(WorkAPI):
    async def compose_send(self, **fields: Unpack[ComposeSendBody]) -> StatusResponse:
        """接口英文名：compose_send

        该接口用于发送普通邮件。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ComposeSendBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97445
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/app/compose_send",
            json=self._checked_body(ComposeSendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_email_alias(self, **fields: JSONValue) -> GetEmailAliasResponse:
        """接口英文名：get_email_alias

        该接口用于查询应用邮箱账号。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: GetEmailAliasResponse 对象，保留微信返回的业务字段。
        :rtype: GetEmailAliasResponse

        https://developer.work.weixin.qq.com/document/path/97991
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/app/get_email_alias",
            json=fields,
            result_processor=response_parser(GetEmailAliasResponse),
        )

    async def get_mail_list(
        self, **fields: Unpack[GetMailListBody]
    ) -> GetMailListResponse:
        """接口英文名：get_mail_list

        该接口用于获取收件箱邮件列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetMailListBody]
        :returns: GetMailListResponse 对象，保留微信返回的业务字段。
        :rtype: GetMailListResponse

        https://developer.work.weixin.qq.com/document/path/97369
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/app/get_mail_list",
            json=self._checked_body(GetMailListBody, fields),
            result_processor=response_parser(GetMailListResponse),
        )

    async def read_mail(self, **fields: Unpack[ReadMailBody]) -> ReadMailResponse:
        """接口英文名：read_mail

        该接口用于获取邮件内容。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ReadMailBody]
        :returns: ReadMailResponse 对象，保留微信返回的业务字段。
        :rtype: ReadMailResponse

        https://developer.work.weixin.qq.com/document/path/97979
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/app/read_mail",
            json=self._checked_body(ReadMailBody, fields),
            result_processor=response_parser(ReadMailResponse),
        )

    async def update_email_alias(
        self, **fields: Unpack[UpdateEmailAliasBody]
    ) -> StatusResponse:
        """接口英文名：update_email_alias

        该接口用于更新应用邮箱账号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateEmailAliasBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97373
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/app/update_email_alias",
            json=self._checked_body(UpdateEmailAliasBody, fields),
            result_processor=response_parser(StatusResponse),
        )
