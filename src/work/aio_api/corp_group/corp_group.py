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
            **fields (Unpack[GetCorpSharedChainListBody]): GetCorpSharedChainListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                corp_id: 已加入企业id，协议字段 corpid。

        Returns:
            GetCorpSharedChainListResponse: 包含 chains。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[ImportChainContactBody]): ImportChainContactBody 定义的关键字参数。
                chain_id: 必填。上下游id。文件中的联系人将会被导入此上下游中。
                contact_list: 必填。上下游联系人列表。这些联系人将会被导入此上下游中。
                    每项可传 corp_name、group_path、custom_id 等。

        Returns:
            ImportChainContactResponse: 包含 job_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[UnionIdToExternalUserIdBody]): UnionIdToExternalUserIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                union_id: 必填。微信客户的unionid，协议字段 unionid。
                open_id: 必填。微信客户的openid，协议字段 openid。
                corp_id: 需要换取的企业corpid，不填则拉取所有企业，协议字段 corpid。
                mass_call_ticket: 数据初始化时使用的大批量调用票据，受获取和使用次数限制。

        Returns:
            UnionIdToExternalUserIdResponse: 包含 corp_id、external_user_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[UnionIdToPendingIdBody]): UnionIdToPendingIdBody 定义的关键字参数。
                union_id: 必填。微信客户的unionid，协议字段 unionid。
                open_id: 必填。微信客户的openid，协议字段 openid。

        Returns:
            UnionIdToPendingIdResponse: 包含 pending_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
