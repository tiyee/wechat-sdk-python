# Generated from src/work/api/exmail/user_option.py by tools/generate_aio_api.py.
"""企业微信邮箱用户选项接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.exmail.user_option import (
    GetBody,
    GetResponse,
    UpdateBody,
)
from .. import WorkAPI


class UserOptionAPI(WorkAPI):
    """企业微信邮箱用户选项接口."""

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取用户功能属性。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 user_id、type。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 option。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95513
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/useroption/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更改用户功能属性。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 user_id。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98008
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/useroption/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )


UseroptionAPI = UserOptionAPI
