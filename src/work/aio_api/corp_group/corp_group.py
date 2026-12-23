# Generated from src/work/api/corp_group/corp_group.py by tools/generate_aio_api.py.
"""企业微信上下游接口."""

from typing_extensions import Unpack

from ....core.request import renamed_keywords
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.corp_group.corp_group import (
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
from ...models.query import JobIdParams
from .. import WorkAPI


class CorpGroupAPI(WorkAPI):
    """企业微信上下游接口."""

    async def get_corp_shared_chain_list(
        self, **fields: Unpack[GetCorpSharedChainListBody]
    ) -> GetCorpSharedChainListResponse:
        """接口英文名：get_corp_shared_chain_list.

        该接口用于获取下级企业加入的上下游。

        Args:
            **fields (Unpack[GetCorpSharedChainListBody]): 按 GetCorpSharedChainListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetCorpSharedChainListResponse: 包含 chains。

        Notes:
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
        """接口英文名：getresult.

        该接口用于获取异步任务结果。

        Args:
            job_id (str): 提交任务时接口返回的任务 ID。

        Returns:
            GetResultResponse: 包含 status、result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95823
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/corpgroup/getresult",
            params=JobIdParams(job_id=job_id).to_payload(),
            result_processor=response_parser(GetResultResponse),
        )

    async def import_chain_contact(
        self, **fields: Unpack[ImportChainContactBody]
    ) -> ImportChainContactResponse:
        """接口英文名：import_chain_contact.

        该接口用于批量导入上下游联系人。

        Args:
            **fields (Unpack[ImportChainContactBody]): 必填参数为 chain_id、contact_list。按 ImportChainContactBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ImportChainContactResponse: 包含 job_id。

        Notes:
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
        """接口英文名：unionid_to_external_userid.

        该接口用于将 unionid 转换为上下游已添加客户的 external_userid。

        Args:
            **fields (Unpack[UnionIdToExternalUserIdBody]): 必填参数为 union_id、open_id。按 UnionIdToExternalUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UnionIdToExternalUserIdResponse: 包含 corp_id、external_user_id。

        Notes:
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
        """接口英文名：unionid_to_pending_id.

        该接口用于unionid查询pending_id。

        Args:
            **fields (Unpack[UnionIdToPendingIdBody]): 必填参数为 union_id、open_id。按 UnionIdToPendingIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UnionIdToPendingIdResponse: 包含 pending_id。

        Notes:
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
