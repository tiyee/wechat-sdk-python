from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.exmail.account import ActEmailBody


class AccountAPI(WorkAPI):
    def act_email(self, **fields: Unpack[ActEmailBody]) -> StatusResponse:
        """接口英文名：act_email

        该接口用于禁用/启用邮箱账号。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[ActEmailBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95512
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/account/act_email",
            json=self._checked_body(
                ActEmailBody, fields, any_of=("userid", "publicemail_id")
            ),
            result_processor=response_parser(StatusResponse),
        )
