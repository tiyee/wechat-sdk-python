# Generated from src/work/api/kf/service_state.py by tools/generate_aio_api.py.
"""企业微信客服服务状态接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.kf.service_state import (
    GetBody,
    GetResponse,
    TransBody,
    TransResponse,
)
from .. import WorkAPI


class ServiceStateAPI(WorkAPI):
    """企业微信客服服务状态接口."""

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取会话状态。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 open_kf_id、external_user_id。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 service_state、servicer_user_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94669
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/service_state/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    async def trans(self, **fields: Unpack[TransBody]) -> TransResponse:
        """接口英文名：trans.

        该接口用于变更会话状态。

        Args:
            **fields (Unpack[TransBody]): 必填参数为 open_kf_id、external_user_id、service_state。按 TransBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            TransResponse: 包含 msg_code。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94669
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/service_state/trans",
            json=self._checked_body(TransBody, fields),
            result_processor=response_parser(TransResponse),
        )
