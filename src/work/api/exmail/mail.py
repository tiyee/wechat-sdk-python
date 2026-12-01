from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.exmail.mail import GetNewcountBody, GetNewcountResponse


class MailAPI(WorkAPI):
    def get_new_count(self, **fields: Unpack[GetNewcountBody]) -> GetNewcountResponse:
        """接口英文名：get_newcount

        该接口用于获取邮件未读数。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetNewcountBody]
        :returns: GetNewcountResponse 对象，保留微信返回的业务字段。
        :rtype: GetNewcountResponse

        https://developer.work.weixin.qq.com/document/path/95514
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/mail/get_newcount",
            json=self._checked_body(GetNewcountBody, fields),
            result_processor=response_parser(GetNewcountResponse),
        )

    get_newcount = get_new_count
