from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.school.agent import GetAllowScopeResponse


class AgentAPI(WorkAPI):
    def get_allow_scope(self, *, agentid: int) -> GetAllowScopeResponse:
        """接口英文名：get_allow_scope

        该接口用于获取可使用的家长范围。

        :type agentid: int
        :returns: GetAllowScopeResponse 对象，保留微信返回的业务字段。
        :rtype: GetAllowScopeResponse

        https://developer.work.weixin.qq.com/document/path/94895
        """
        return self._request(
            "GET",
            "/cgi-bin/school/agent/get_allow_scope",
            params={"agentid": agentid},
            result_processor=response_parser(GetAllowScopeResponse),
        )
