# Generated from src/work/api/service/contact.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.service.contact import (
    BatchSearchBody,
    BatchSearchResponse,
    IdTranslateBody,
    IdTranslateResponse,
    SearchBody,
    SearchResponse,
    SortBody,
    SortResponse,
)


class ContactAPI(WorkAPI):
    async def batch_search(
        self, **fields: Unpack[BatchSearchBody]
    ) -> BatchSearchResponse:
        """接口英文名：batchsearch

        该接口用于通讯录批量搜索。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchSearchBody]
        :returns: BatchSearchResponse 对象，保留微信返回的业务字段。
        :rtype: BatchSearchResponse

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
        """接口英文名：id_translate

        该接口用于异步通讯录id转译。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[IdTranslateBody]
        :returns: IdTranslateResponse 对象，保留微信返回的业务字段。
        :rtype: IdTranslateResponse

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
        """接口英文名：search

        该接口用于通讯录单个搜索。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SearchBody]
        :returns: SearchResponse 对象，保留微信返回的业务字段。
        :rtype: SearchResponse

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
        """接口英文名：sort

        该接口用于通讯录userid排序。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SortBody]
        :returns: SortResponse 对象，保留微信返回的业务字段。
        :rtype: SortResponse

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
