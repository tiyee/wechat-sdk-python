# Generated from src/work/api/corp_group/corp.py by tools/generate_aio_api.py.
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
    async def get_chain_corp_info(
        self, **fields: Unpack[GetChainCorpInfoBody]
    ) -> GetChainCorpInfoResponse:
        """接口英文名：get_chain_corpinfo

        该接口用于获取企业上下游通讯录下的企业信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetChainCorpInfoBody]
        :returns: GetChainCorpInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetChainCorpInfoResponse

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
        """接口英文名：get_chain_corpinfo_list

        该接口用于获取企业上下游通讯录分组下的企业详情列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetChainCorpInfoListBody]
        :returns: GetChainCorpInfoListResponse 对象，保留微信返回的业务字段。
        :rtype: GetChainCorpInfoListResponse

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
        """接口英文名：get_chain_group

        该接口用于获取上下游通讯录分组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetChainGroupBody]
        :returns: GetChainGroupResponse 对象，保留微信返回的业务字段。
        :rtype: GetChainGroupResponse

        https://developer.work.weixin.qq.com/document/path/95820
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/corp/get_chain_group",
            json=self._checked_body(GetChainGroupBody, fields),
            result_processor=response_parser(GetChainGroupResponse),
        )

    async def get_chain_list(self) -> GetChainListResponse:
        """接口英文名：get_chain_list

        该接口用于获取上下游列表。

        :returns: GetChainListResponse 对象，保留微信返回的业务字段。
        :rtype: GetChainListResponse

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
        """接口英文名：get_chain_user_custom_id

        该接口用于查询成员自定义id。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetChainUserCustomIdBody]
        :returns: GetChainUserCustomIdResponse 对象，保留微信返回的业务字段。
        :rtype: GetChainUserCustomIdResponse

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
        """接口英文名：gettoken

        该接口用于获取下级或下游企业中已授权应用的调用凭据。

        :param corp_id: 已授权的下级或下游企业 ID。
        :type corp_id: str
        :param agent_id: 目标企业应用 ID。
        :type agent_id: int
        :param business_type: 0 表示企业互联或局校互联，1 表示上下游企业。
        :type business_type: int
        :param fields: 传给微信的额外请求体字段，键使用协议字段名。
        :type fields: JSONValue
        :returns: AccessTokenResponse 对象，包含 access_token 和有效秒数。
        :rtype: AccessTokenResponse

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
        """接口英文名：list_app_share_info

        该接口用于获取应用共享信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListAppShareInfoBody]
        :returns: ListAppShareInfoResponse 对象，保留微信返回的业务字段。
        :rtype: ListAppShareInfoResponse

        https://developer.work.weixin.qq.com/document/path/93403
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/corp/list_app_share_info",
            json=self._checked_body(ListAppShareInfoBody, fields),
            result_processor=response_parser(ListAppShareInfoResponse),
        )

    async def remove_corp(self, **fields: Unpack[RemoveCorpBody]) -> StatusResponse:
        """接口英文名：remove_corp

        该接口用于移除企业。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RemoveCorpBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
