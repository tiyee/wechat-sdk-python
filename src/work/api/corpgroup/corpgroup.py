from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.api.corpgroup.batch import BatchAPI
from wechat_sdk.work.api.corpgroup.corp import CorpAPI
from wechat_sdk.work.api.corpgroup.rule import RuleAPI
from wechat_sdk.work.models.corpgroup.corpgroup import (
    GetCorpSharedChainListBody,
    GetCorpSharedChainListResponse,
    GetresultResponse,
    ImportChainContactBody,
    ImportChainContactResponse,
    UnionidToExternalUseridBody,
    UnionidToExternalUseridResponse,
    UnionidToPendingIdBody,
    UnionidToPendingIdResponse,
)


class CorpgroupAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.batch = BatchAPI(client)
        self.corp = CorpAPI(client)
        self.rule = RuleAPI(client)

    def get_corp_shared_chain_list(
        self, **fields: Unpack[GetCorpSharedChainListBody]
    ) -> GetCorpSharedChainListResponse:
        """接口英文名：get_corp_shared_chain_list

        该接口用于获取下级企业加入的上下游。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetCorpSharedChainListBody]
        :returns: GetCorpSharedChainListResponse 对象，保留微信返回的业务字段。
        :rtype: GetCorpSharedChainListResponse

        https://developer.work.weixin.qq.com/document/path/97442
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/get_corp_shared_chain_list",
            json=fields,
            result_processor=response_parser(GetCorpSharedChainListResponse),
        )

    def getresult(self, *, jobid: str) -> GetresultResponse:
        """接口英文名：getresult

        该接口用于获取异步任务结果。

        :type jobid: str
        :returns: GetresultResponse 对象，保留微信返回的业务字段。
        :rtype: GetresultResponse

        https://developer.work.weixin.qq.com/document/path/95823
        """
        return self._request(
            "GET",
            "/cgi-bin/corpgroup/getresult",
            params={"jobid": jobid},
            result_processor=response_parser(GetresultResponse),
        )

    def import_chain_contact(
        self, **fields: Unpack[ImportChainContactBody]
    ) -> ImportChainContactResponse:
        """接口英文名：import_chain_contact

        该接口用于批量导入上下游联系人。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[ImportChainContactBody]
        :returns: ImportChainContactResponse 对象，保留微信返回的业务字段。
        :rtype: ImportChainContactResponse

        https://developer.work.weixin.qq.com/document/path/95821
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/import_chain_contact",
            json=self._checked_body(ImportChainContactBody, fields),
            result_processor=response_parser(ImportChainContactResponse),
        )

    def unionid_to_external_userid(
        self, **fields: Unpack[UnionidToExternalUseridBody]
    ) -> UnionidToExternalUseridResponse:
        """接口英文名：unionid_to_external_userid

        该接口用于将 unionid 转换为上下游已添加客户的 external_userid。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[UnionidToExternalUseridBody]
        :returns: UnionidToExternalUseridResponse 对象，保留微信返回的业务字段。
        :rtype: UnionidToExternalUseridResponse

        https://developer.work.weixin.qq.com/document/path/95818
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/unionid_to_external_userid",
            json=self._checked_body(UnionidToExternalUseridBody, fields),
            result_processor=response_parser(UnionidToExternalUseridResponse),
        )

    def unionid_to_pending_id(
        self, **fields: Unpack[UnionidToPendingIdBody]
    ) -> UnionidToPendingIdResponse:
        """接口英文名：unionid_to_pending_id

        该接口用于unionid查询pending_id。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[UnionidToPendingIdBody]
        :returns: UnionidToPendingIdResponse 对象，保留微信返回的业务字段。
        :rtype: UnionidToPendingIdResponse

        https://developer.work.weixin.qq.com/document/path/97357
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/unionid_to_pending_id",
            json=self._checked_body(UnionidToPendingIdBody, fields),
            result_processor=response_parser(UnionidToPendingIdResponse),
        )
