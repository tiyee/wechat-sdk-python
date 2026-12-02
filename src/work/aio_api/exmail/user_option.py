# Generated from src/work/api/exmail/user_option.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.exmail.user_option import GetBody, GetResponse, UpdateBody


class UserOptionAPI(WorkAPI):
    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取用户功能属性。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/95513
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/useroption/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于更改用户功能属性。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98008
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/useroption/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )


UseroptionAPI = UserOptionAPI
