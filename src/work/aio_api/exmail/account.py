# Generated from src/work/api/exmail/account.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.exmail.account import ActEmailBody


class AccountAPI(WorkAPI):
    async def act_email(self, **fields: Unpack[ActEmailBody]) -> StatusResponse:
        """接口英文名：act_email

        该接口用于禁用/启用邮箱账号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ActEmailBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95512
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/account/act_email",
            json=self._checked_body(
                ActEmailBody, fields, any_of=("user_id", "public_email_id")
            ),
            result_processor=response_parser(StatusResponse),
        )
