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
            **fields (Unpack[GetBody]): GetBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。
                type: 必填。功能设置属性类型 1: 强制启用安全登录 2: IMAP/SMTP服务 3: POP/SMTP服务 4: 是否启用安全登录。

        Returns:
            GetResponse: 包含 option。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[UpdateBody]): UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                option: 用户的邮箱设置。可传 list。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
