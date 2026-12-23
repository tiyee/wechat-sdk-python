# Generated from src/work/api/menu.py by tools/generate_aio_api.py.
"""企业微信菜单接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ..models.menu import CreateBody
from ..models.query import AgentIdParams
from . import WorkAPI


class MenuAPI(WorkAPI):
    """企业微信菜单接口."""

    @renamed_keywords(agentid="agent_id")
    async def create(
        self, *, agent_id: int, **fields: Unpack[CreateBody]
    ) -> StatusResponse:
        """接口英文名：create.

        该接口用于创建菜单。

        Args:
            agent_id (int): 目标企业应用的 AgentID。
            **fields (Unpack[CreateBody]): CreateBody 定义的关键字参数。
                button: 必填。一级菜单数组，个数应为1~3个。每项须含 name。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90231
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/menu/create",
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(agentid="agent_id")
    async def delete(self, *, agent_id: int) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除菜单。

        Args:
            agent_id (int): 目标企业应用的 AgentID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90233
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/menu/delete",
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(agentid="agent_id")
    async def get(self, *, agent_id: int) -> StatusResponse:
        """接口英文名：get.

        该接口用于获取菜单。

        Args:
            agent_id (int): 目标企业应用的 AgentID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90232
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/menu/get",
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
