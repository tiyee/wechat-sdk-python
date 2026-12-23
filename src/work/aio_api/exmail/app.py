# Generated from src/work/api/exmail/app.py by tools/generate_aio_api.py.
"""企业微信应用邮箱接口."""

from typing_extensions import Unpack

from ....core.models import JSONValue, StatusResponse, validate_json_object
from ....core.responses import response_parser
from ...models.exmail.app import (
    ComposeSendBody,
    GetEmailAliasResponse,
    GetMailListBody,
    GetMailListResponse,
    ReadMailBody,
    ReadMailResponse,
    UpdateEmailAliasBody,
)
from .. import WorkAPI


class AppAPI(WorkAPI):
    """企业微信应用邮箱接口."""

    async def compose_send(self, **fields: Unpack[ComposeSendBody]) -> StatusResponse:
        """接口英文名：compose_send.

        该接口用于发送普通邮件。

        Args:
            **fields (Unpack[ComposeSendBody]): 必填参数为 to、subject、content。按 ComposeSendBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97445
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/app/compose_send",
            json=self._checked_body(ComposeSendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_email_alias(self, **fields: JSONValue) -> GetEmailAliasResponse:
        """接口英文名：get_email_alias.

        该接口用于查询应用邮箱账号。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            GetEmailAliasResponse: 包含 email、alias_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97991
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/app/get_email_alias",
            json=validate_json_object(fields),
            result_processor=response_parser(GetEmailAliasResponse),
        )

    async def get_mail_list(
        self, **fields: Unpack[GetMailListBody]
    ) -> GetMailListResponse:
        """接口英文名：get_mail_list.

        该接口用于获取收件箱邮件列表。

        Args:
            **fields (Unpack[GetMailListBody]): 必填参数为 begin_time、end_time。按 GetMailListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetMailListResponse: 包含 next_cursor、has_more、mail_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97369
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/app/get_mail_list",
            json=self._checked_body(GetMailListBody, fields),
            result_processor=response_parser(GetMailListResponse),
        )

    async def read_mail(self, **fields: Unpack[ReadMailBody]) -> ReadMailResponse:
        """接口英文名：read_mail.

        该接口用于获取邮件内容。

        Args:
            **fields (Unpack[ReadMailBody]): 必填参数为 mail_id。按 ReadMailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ReadMailResponse: 包含 mail_data。

        Notes:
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
        """接口英文名：update_email_alias.

        该接口用于更新应用邮箱账号。

        Args:
            **fields (Unpack[UpdateEmailAliasBody]): 必填参数为 new_email。按 UpdateEmailAliasBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97373
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/app/update_email_alias",
            json=self._checked_body(UpdateEmailAliasBody, fields),
            result_processor=response_parser(StatusResponse),
        )
