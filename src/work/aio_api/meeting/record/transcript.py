# Generated from src/work/api/meeting/record/transcript.py by tools/generate_aio_api.py.
"""企业微信录制转写接口."""

from typing_extensions import Unpack

from .....core.responses import response_parser
from ....models.meeting.record.transcript import (
    GetDetailBody,
    GetDetailResponse,
    GetParagraphListBody,
    GetParagraphListResponse,
    SearchBody,
    SearchResponse,
)
from ... import WorkAPI


class TranscriptAPI(WorkAPI):
    """企业微信录制转写接口."""

    async def get_detail(self, **fields: Unpack[GetDetailBody]) -> GetDetailResponse:
        """接口英文名：get_detail.

        该接口用于获取录制转写详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetDetailBody]): 必填参数为 record_file_id、meeting_id。按 GetDetailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetDetailResponse: 包含 has_more、transcripts。

        Notes:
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
        """接口英文名：get_paragraph_list.

        该接口用于获取录制转写段落信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetParagraphListBody]): 必填参数为 record_file_id、meeting_id。按 GetParagraphListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetParagraphListResponse: 包含 audio_detect、paragraphs。

        Notes:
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
        """接口英文名：search.

        该接口用于获取录制转写搜索结果。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[SearchBody]): 必填参数为 record_file_id、meeting_id、text。按 SearchBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SearchResponse: 包含 hits、timelines。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98213
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/transcript/search",
            json=self._checked_body(SearchBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(SearchResponse),
        )
