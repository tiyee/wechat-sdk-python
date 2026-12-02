# Generated from src/work/api/school/agent.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import renamed_keywords
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.school.agent import GetAllowScopeResponse


class AgentAPI(WorkAPI):
    @renamed_keywords(agentid="agent_id")
    async def get_allow_scope(self, *, agent_id: int) -> GetAllowScopeResponse:
        """接口英文名：get_allow_scope

        该接口用于获取可使用的家长范围。

        :type agent_id: int
        :returns: GetAllowScopeResponse 对象，保留微信返回的业务字段。
        :rtype: GetAllowScopeResponse

        https://developer.work.weixin.qq.com/document/path/94895
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/agent/get_allow_scope",
            params={"agentid": agent_id},
            result_processor=response_parser(GetAllowScopeResponse),
        )
