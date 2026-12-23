# Generated from src/work/api/school/agent.py by tools/generate_aio_api.py.
"""企业微信学校应用管理接口."""

from ....core.request import renamed_keywords
from ....core.responses import response_parser
from ...models.query import AgentIdParams
from ...models.school.agent import GetAllowScopeResponse
from .. import WorkAPI


class AgentAPI(WorkAPI):
    """企业微信学校应用管理接口."""

    @renamed_keywords(agentid="agent_id")
    async def get_allow_scope(self, *, agent_id: int) -> GetAllowScopeResponse:
        """接口英文名：get_allow_scope.

        该接口用于获取可使用的家长范围。

        Args:
            agent_id (int): 目标企业应用的 AgentID。

        Returns:
            GetAllowScopeResponse: 包含 allow_scope。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94895
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/agent/get_allow_scope",
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            result_processor=response_parser(GetAllowScopeResponse),
        )
