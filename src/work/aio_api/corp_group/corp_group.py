# Generated from src/work/api/corp_group/corp_group.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.request import renamed_keywords
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.corp_group.batch import BatchAPI
from wechat_sdk.work.aio_api.corp_group.corp import CorpAPI
from wechat_sdk.work.aio_api.corp_group.rule import RuleAPI
from wechat_sdk.work.models.corp_group.corp_group import (
    GetCorpSharedChainListBody,
    GetCorpSharedChainListResponse,
    GetResultResponse,
    ImportChainContactBody,
    ImportChainContactResponse,
    UnionIdToExternalUserIdBody,
    UnionIdToExternalUserIdResponse,
    UnionIdToPendingIdBody,
    UnionIdToPendingIdResponse,
)


class CorpGroupAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.batch = BatchAPI(client)
        self.corp = CorpAPI(client)
        self.rule = RuleAPI(client)

    async def get_corp_shared_chain_list(
        self, **fields: Unpack[GetCorpSharedChainListBody]
    ) -> GetCorpSharedChainListResponse:
        """接口英文名：get_corp_shared_chain_list

        该接口用于获取下级企业加入的上下游。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCorpSharedChainListBody]
        :returns: GetCorpSharedChainListResponse 对象，保留微信返回的业务字段。
        :rtype: GetCorpSharedChainListResponse

        https://developer.work.weixin.qq.com/document/path/97442
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/get_corp_shared_chain_list",
            json=wire_body(GetCorpSharedChainListBody, fields),
            result_processor=response_parser(GetCorpSharedChainListResponse),
        )

    @renamed_keywords(jobid="job_id")
    async def get_result(self, *, job_id: str) -> GetResultResponse:
        """接口英文名：getresult

        该接口用于获取异步任务结果。

        :type job_id: str
        :returns: GetResultResponse 对象，保留微信返回的业务字段。
        :rtype: GetResultResponse

        https://developer.work.weixin.qq.com/document/path/95823
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/corpgroup/getresult",
            params={"jobid": job_id},
            result_processor=response_parser(GetResultResponse),
        )

    async def import_chain_contact(
        self, **fields: Unpack[ImportChainContactBody]
    ) -> ImportChainContactResponse:
        """接口英文名：import_chain_contact

        该接口用于批量导入上下游联系人。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ImportChainContactBody]
        :returns: ImportChainContactResponse 对象，保留微信返回的业务字段。
        :rtype: ImportChainContactResponse

        https://developer.work.weixin.qq.com/document/path/95821
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/import_chain_contact",
            json=self._checked_body(ImportChainContactBody, fields),
            result_processor=response_parser(ImportChainContactResponse),
        )

    async def union_id_to_external_user_id(
        self, **fields: Unpack[UnionIdToExternalUserIdBody]
    ) -> UnionIdToExternalUserIdResponse:
        """接口英文名：unionid_to_external_userid

        该接口用于将 unionid 转换为上下游已添加客户的 external_userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UnionIdToExternalUserIdBody]
        :returns: UnionIdToExternalUserIdResponse 对象，保留微信返回的业务字段。
        :rtype: UnionIdToExternalUserIdResponse

        https://developer.work.weixin.qq.com/document/path/95818
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/unionid_to_external_userid",
            json=self._checked_body(UnionIdToExternalUserIdBody, fields),
            result_processor=response_parser(UnionIdToExternalUserIdResponse),
        )

    async def union_id_to_pending_id(
        self, **fields: Unpack[UnionIdToPendingIdBody]
    ) -> UnionIdToPendingIdResponse:
        """接口英文名：unionid_to_pending_id

        该接口用于unionid查询pending_id。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UnionIdToPendingIdBody]
        :returns: UnionIdToPendingIdResponse 对象，保留微信返回的业务字段。
        :rtype: UnionIdToPendingIdResponse

        https://developer.work.weixin.qq.com/document/path/97357
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/unionid_to_pending_id",
            json=self._checked_body(UnionIdToPendingIdBody, fields),
            result_processor=response_parser(UnionIdToPendingIdResponse),
        )

    getresult = get_result
    unionid_to_external_userid = union_id_to_external_user_id
    unionid_to_pending_id = union_id_to_pending_id


CorpgroupAPI = CorpGroupAPI
