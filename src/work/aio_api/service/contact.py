# Generated from src/work/api/service/contact.py by tools/generate_aio_api.py.
"""企业微信服务商通讯录接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.service.contact import (
    BatchSearchBody,
    BatchSearchResponse,
    IdTranslateBody,
    IdTranslateResponse,
    SearchBody,
    SearchResponse,
    SortBody,
    SortResponse,
)
from .. import WorkAPI


class ContactAPI(WorkAPI):
    """企业微信服务商通讯录接口."""

    async def batch_search(
        self, **fields: Unpack[BatchSearchBody]
    ) -> BatchSearchResponse:
        """接口英文名：batchsearch.

        该接口用于通讯录批量搜索。

        Args:
            **fields (Unpack[BatchSearchBody]): 必填参数为 auth_corp_id、query_request_list。按 BatchSearchBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchSearchResponse: 包含 query_result_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91844
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/contact/batchsearch",
            json=self._checked_body(BatchSearchBody, fields),
            credential="provider",
            result_processor=response_parser(BatchSearchResponse),
        )

    async def id_translate(
        self, **fields: Unpack[IdTranslateBody]
    ) -> IdTranslateResponse:
        """接口英文名：id_translate.

        该接口用于异步通讯录id转译。

        Args:
            **fields (Unpack[IdTranslateBody]): 必填参数为 auth_corp_id、media_id_list。按 IdTranslateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            IdTranslateResponse: 包含 job_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91846
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/contact/id_translate",
            json=self._checked_body(IdTranslateBody, fields),
            credential="provider",
            result_processor=response_parser(IdTranslateResponse),
        )

    async def search(self, **fields: Unpack[SearchBody]) -> SearchResponse:
        """接口英文名：search.

        该接口用于通讯录单个搜索。

        Args:
            **fields (Unpack[SearchBody]): 必填参数为 auth_corp_id、query_word。按 SearchBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SearchResponse: 包含 query_result、is_last、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91844
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/contact/search",
            json=self._checked_body(SearchBody, fields),
            credential="provider",
            result_processor=response_parser(SearchResponse),
        )

    async def sort(self, **fields: Unpack[SortBody]) -> SortResponse:
        """接口英文名：sort.

        该接口用于通讯录userid排序。

        Args:
            **fields (Unpack[SortBody]): 必填参数为 auth_corp_id、user_id_list。按 SortBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SortResponse: 包含 user_id_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92093
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/contact/sort",
            json=self._checked_body(SortBody, fields),
            credential="provider",
            result_processor=response_parser(SortResponse),
        )

    batchsearch = batch_search
