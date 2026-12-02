# Generated from src/work/api/exmail/mail.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.exmail.mail import GetNewCountBody, GetNewCountResponse


class MailAPI(WorkAPI):
    async def get_new_count(
        self, **fields: Unpack[GetNewCountBody]
    ) -> GetNewCountResponse:
        """接口英文名：get_newcount

        该接口用于获取邮件未读数。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetNewCountBody]
        :returns: GetNewCountResponse 对象，保留微信返回的业务字段。
        :rtype: GetNewCountResponse

        https://developer.work.weixin.qq.com/document/path/95514
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/mail/get_newcount",
            json=self._checked_body(GetNewCountBody, fields),
            result_processor=response_parser(GetNewCountResponse),
        )

    get_newcount = get_new_count
