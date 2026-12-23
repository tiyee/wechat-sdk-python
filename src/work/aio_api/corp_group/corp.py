# Generated from src/work/api/corp_group/corp.py by tools/generate_aio_api.py.
"""企业微信上下游接口."""

from typing_extensions import Unpack

from ....core.models import AccessTokenResponse, JSONValue, StatusResponse
from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.corp_group.corp import (
    GetChainCorpInfoBody,
    GetChainCorpInfoListBody,
    GetChainCorpInfoListResponse,
    GetChainCorpInfoResponse,
    GetChainGroupBody,
    GetChainGroupResponse,
    GetChainListResponse,
    GetChainUserCustomIdBody,
    GetChainUserCustomIdResponse,
    GetTokenRequestBody,
    ListAppShareInfoBody,
    ListAppShareInfoResponse,
    RemoveCorpBody,
)
from .. import WorkAPI


class CorpAPI(WorkAPI):
    """企业微信上下游接口."""

    async def get_chain_corp_info(
        self, **fields: Unpack[GetChainCorpInfoBody]
    ) -> GetChainCorpInfoResponse:
        """接口英文名：get_chain_corpinfo.

        该接口用于获取企业上下游通讯录下的企业信息。

        Args:
            **fields (Unpack[GetChainCorpInfoBody]): 必填参数为 chain_id。按 GetChainCorpInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetChainCorpInfoResponse: 包含 corp_name、qualification_status、custom_id、group_id 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95820
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/corp/get_chain_corpinfo",
            json=self._checked_body(GetChainCorpInfoBody, fields),
            result_processor=response_parser(GetChainCorpInfoResponse),
        )

    async def get_chain_corp_info_list(
        self, **fields: Unpack[GetChainCorpInfoListBody]
    ) -> GetChainCorpInfoListResponse:
        """接口英文名：get_chain_corpinfo_list.

        该接口用于获取企业上下游通讯录分组下的企业详情列表。

        Args:
            **fields (Unpack[GetChainCorpInfoListBody]): 必填参数为 chain_id。按 GetChainCorpInfoListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetChainCorpInfoListResponse: 包含 has_more、next_cursor、group_corps。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95820
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/corp/get_chain_corpinfo_list",
            json=self._checked_body(GetChainCorpInfoListBody, fields),
            result_processor=response_parser(GetChainCorpInfoListResponse),
        )

    async def get_chain_group(
        self, **fields: Unpack[GetChainGroupBody]
    ) -> GetChainGroupResponse:
        """接口英文名：get_chain_group.

        该接口用于获取上下游通讯录分组。

        Args:
            **fields (Unpack[GetChainGroupBody]): 必填参数为 chain_id。按 GetChainGroupBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetChainGroupResponse: 包含 groups。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95820
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/corp/get_chain_group",
            json=self._checked_body(GetChainGroupBody, fields),
            result_processor=response_parser(GetChainGroupResponse),
        )

    async def get_chain_list(self) -> GetChainListResponse:
        """接口英文名：get_chain_list.

        该接口用于获取上下游列表。

        Returns:
            GetChainListResponse: 包含 chains。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95820
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/corpgroup/corp/get_chain_list",
            result_processor=response_parser(GetChainListResponse),
        )

    async def get_chain_user_custom_id(
        self, **fields: Unpack[GetChainUserCustomIdBody]
    ) -> GetChainUserCustomIdResponse:
        """接口英文名：get_chain_user_custom_id.

        该接口用于查询成员自定义id。

        Args:
            **fields (Unpack[GetChainUserCustomIdBody]): 必填参数为 chain_id、corp_id、user_id。按 GetChainUserCustomIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetChainUserCustomIdResponse: 包含 user_custom_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97441
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/corp/get_chain_user_custom_id",
            json=self._checked_body(GetChainUserCustomIdBody, fields),
            result_processor=response_parser(GetChainUserCustomIdResponse),
        )

    @renamed_keywords(corpid="corp_id", agentid="agent_id")
    @validate_request
    async def get_token(
        self,
        *,
        corp_id: str,
        agent_id: int,
        business_type: int = 0,
        **fields: JSONValue,
    ) -> AccessTokenResponse:
        """接口英文名：gettoken.

        该接口用于获取下级或下游企业中已授权应用的调用凭据。

        Args:
            corp_id (str): 已授权的下级或下游企业 ID。
            agent_id (int): 目标企业应用 ID。
            business_type (int): 0 表示企业互联或局校互联，1 表示上下游企业。
            **fields (JSONValue): 传给微信的额外请求体字段，键使用协议字段名。

        Returns:
            AccessTokenResponse: 包含 access_token 和有效秒数。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93359
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/corp/gettoken",
            json=self._checked_body(
                GetTokenRequestBody,
                {
                    "corp_id": corp_id,
                    "agent_id": agent_id,
                    "business_type": business_type,
                    **fields,
                },
            ),
            unsupported=("third-party",),
            result_processor=response_parser(AccessTokenResponse),
        )

    async def list_app_share_info(
        self, **fields: Unpack[ListAppShareInfoBody]
    ) -> ListAppShareInfoResponse:
        """接口英文名：list_app_share_info.

        该接口用于获取应用共享信息。

        Args:
            **fields (Unpack[ListAppShareInfoBody]): 必填参数为 agent_id。按 ListAppShareInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListAppShareInfoResponse: 包含 ending、corp_list、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93403
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/corp/list_app_share_info",
            json=self._checked_body(ListAppShareInfoBody, fields),
            result_processor=response_parser(ListAppShareInfoResponse),
        )

    async def remove_corp(self, **fields: Unpack[RemoveCorpBody]) -> StatusResponse:
        """接口英文名：remove_corp.

        该接口用于移除企业。

        Args:
            **fields (Unpack[RemoveCorpBody]): 必填参数为 chain_id。按 RemoveCorpBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95822
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/corp/remove_corp",
            json=self._checked_body(RemoveCorpBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    get_chain_corpinfo = get_chain_corp_info
    get_chain_corpinfo_list = get_chain_corp_info_list
    gettoken = get_token
