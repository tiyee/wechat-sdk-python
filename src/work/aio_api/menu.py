# Generated from src/work/api/menu.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ..models.menu import CreateBody
from ..models.query import AgentIdParams
from . import WorkAPI


class MenuAPI(WorkAPI):
    @renamed_keywords(agentid="agent_id")
    async def create(
        self, *, agent_id: int, **fields: Unpack[CreateBody]
    ) -> StatusResponse:
        """接口英文名：create

        该接口用于创建菜单。

        :param agent_id: 目标企业应用的 AgentID。
        :type agent_id: int
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：delete

        该接口用于删除菜单。

        :param agent_id: 目标企业应用的 AgentID。
        :type agent_id: int
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：get

        该接口用于获取菜单。

        :param agent_id: 目标企业应用的 AgentID。
        :type agent_id: int
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90232
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/menu/get",
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
