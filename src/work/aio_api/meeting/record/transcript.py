# Generated from src/work/api/meeting/record/transcript.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.record.transcript import (
    GetDetailBody,
    GetDetailResponse,
    GetParagraphListBody,
    GetParagraphListResponse,
    SearchBody,
    SearchResponse,
)


class TranscriptAPI(WorkAPI):
    async def get_detail(self, **fields: Unpack[GetDetailBody]) -> GetDetailResponse:
        """接口英文名：get_detail

        该接口用于获取录制转写详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetDetailBody]
        :returns: GetDetailResponse 对象，保留微信返回的业务字段。
        :rtype: GetDetailResponse

        https://developer.work.weixin.qq.com/document/path/98211
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/transcript/get_detail",
            json=self._checked_body(GetDetailBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetDetailResponse),
        )

    async def get_paragraph_list(
        self, **fields: Unpack[GetParagraphListBody]
    ) -> GetParagraphListResponse:
        """接口英文名：get_paragraph_list

        该接口用于获取录制转写段落信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetParagraphListBody]
        :returns: GetParagraphListResponse 对象，保留微信返回的业务字段。
        :rtype: GetParagraphListResponse

        https://developer.work.weixin.qq.com/document/path/98212
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/transcript/get_paragraph_list",
            json=self._checked_body(GetParagraphListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetParagraphListResponse),
        )

    async def search(self, **fields: Unpack[SearchBody]) -> SearchResponse:
        """接口英文名：search

        该接口用于获取录制转写搜索结果。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SearchBody]
        :returns: SearchResponse 对象，保留微信返回的业务字段。
        :rtype: SearchResponse

        https://developer.work.weixin.qq.com/document/path/98213
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/transcript/search",
            json=self._checked_body(SearchBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(SearchResponse),
        )
