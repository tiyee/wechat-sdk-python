# Generated from src/work/api/ai_bot/topic.py by tools/generate_aio_api.py.
"""企业微信智能机器人话题接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.ai_bot.topic import (
    EditBody,
    GetChatRecordBody,
    GetChatRecordResponse,
    GetPostListBody,
    GetPostListResponse,
    GetReplyListBody,
    GetReplyListResponse,
    GetSearchResultBody,
    GetSearchResultResponse,
    GetTopicListBody,
    GetTopicListResponse,
    GetTopicMemberListBody,
    GetTopicMemberListResponse,
    PostEmojiBody,
    RecallBody,
    SearchBody,
    SearchResponse,
    SendPostBody,
    SendPostResponse,
    SendReplyBody,
    SendReplyResponse,
)
from .. import WorkAPI


class TopicAPI(WorkAPI):
    """企业微信智能机器人话题接口.

    Attributes:
        DOWNLOAD_HOSTS: 允许下载的主机名。
    """

    DOWNLOAD_HOSTS = (
        *WorkAPI.DOWNLOAD_HOSTS,
        "ww-aibot-img-1258476243.cos.ap-guangzhou.myqcloud.com",
    )

    def _parse_chat_record(self, data: object) -> GetChatRecordResponse:
        """解析企业微信聊天记录.

        Args:
            data (object): 待处理的数据。

        Returns:
            GetChatRecordResponse: 解析后的聊天记录。
        """
        record = response_parser(GetChatRecordResponse)(data)

        def check_messages(container):
            """检查消息列表中的元素.

            Args:
                container: 包含消息列表的业务对象。
            """
            messages = container.get("msg_item")
            if not isinstance(messages, list):
                return
            for message in messages:
                if not isinstance(message, dict):
                    continue
                kind = message.get("msgtype")
                if not isinstance(kind, str):
                    continue
                content = message.get(kind)
                if isinstance(content, dict):
                    if kind in ("image", "file", "video"):
                        self._validate_download_url(content.get("url"))
                    elif kind in ("mixed", "merged_msg"):
                        check_messages(content)

        if record.merged_msg:
            check_messages(record.merged_msg)
        return record

    async def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit.

        该接口用于编辑帖子/评论。

        Args:
            **fields (Unpack[EditBody]): 必填参数为 topic_id、post_id、content。按 EditBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101924
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/edit",
            json=self._checked_body(EditBody, fields),
            credential="bot",
            result_processor=response_parser(StatusResponse),
        )

    async def get_chat_record(
        self, **fields: Unpack[GetChatRecordBody]
    ) -> GetChatRecordResponse:
        """接口英文名：get_chat_record.

        该接口用于获取聊天记录内容。

        Args:
            **fields (Unpack[GetChatRecordBody]): 必填参数为 chat_record_id、topic_id、post_id。按 GetChatRecordBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetChatRecordResponse: 包含 status、msg_type、merged_msg。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101959
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/get_chat_record",
            json=self._checked_body(GetChatRecordBody, fields),
            credential="bot",
            result_processor=self._parse_chat_record,
        )

    async def get_post_list(
        self, **fields: Unpack[GetPostListBody]
    ) -> GetPostListResponse:
        """接口英文名：get_post_list.

        该接口用于获取指定的帖子列表和内容。

        Args:
            **fields (Unpack[GetPostListBody]): 必填参数为 topic_id。按 GetPostListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetPostListResponse: 包含 post_list、has_more、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101913
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/get_post_list",
            json=self._checked_body(GetPostListBody, fields),
            credential="bot",
            result_processor=self._downloads(
                response_parser(GetPostListResponse), "download_url"
            ),
        )

    async def get_reply_list(
        self, **fields: Unpack[GetReplyListBody]
    ) -> GetReplyListResponse:
        """接口英文名：get_reply_list.

        该接口用于获取指定的评论列表和内容。

        Args:
            **fields (Unpack[GetReplyListBody]): 必填参数为 topic_id、post_id。按 GetReplyListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetReplyListResponse: 包含 reply_list、has_more、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101913
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/get_reply_list",
            json=self._checked_body(GetReplyListBody, fields),
            credential="bot",
            result_processor=self._downloads(
                response_parser(GetReplyListResponse), "download_url"
            ),
        )

    async def get_search_result(
        self, **fields: Unpack[GetSearchResultBody]
    ) -> GetSearchResultResponse:
        """接口英文名：get_search_result.

        该接口用于获取搜索结果详情。

        Args:
            **fields (Unpack[GetSearchResultBody]): 必填参数为 job_id、topic_id。按 GetSearchResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetSearchResultResponse: 包含 result_list、has_more、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101923
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/get_search_result",
            json=self._checked_body(GetSearchResultBody, fields),
            credential="bot",
            result_processor=response_parser(GetSearchResultResponse),
        )

    async def get_topic_list(
        self, **fields: Unpack[GetTopicListBody]
    ) -> GetTopicListResponse:
        """接口英文名：get_topic_list.

        该接口用于获取频道列表。

        Args:
            **fields (Unpack[GetTopicListBody]): 按 GetTopicListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetTopicListResponse: 包含 topic_list、has_more、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101925
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/get_topic_list",
            json=wire_body(GetTopicListBody, fields),
            credential="bot",
            result_processor=response_parser(GetTopicListResponse),
        )

    async def get_topic_member_list(
        self, **fields: Unpack[GetTopicMemberListBody]
    ) -> GetTopicMemberListResponse:
        """接口英文名：get_topic_member_list.

        该接口用于获取频道成员列表。

        Args:
            **fields (Unpack[GetTopicMemberListBody]): 必填参数为 topic_id。按 GetTopicMemberListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetTopicMemberListResponse: 包含 member_list、has_more、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101925
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/get_topic_member_list",
            json=self._checked_body(GetTopicMemberListBody, fields),
            credential="bot",
            result_processor=response_parser(GetTopicMemberListResponse),
        )

    async def post_emoji(self, **fields: Unpack[PostEmojiBody]) -> StatusResponse:
        """接口英文名：post_emoji.

        该接口用于贴表情/取消贴表情。

        Args:
            **fields (Unpack[PostEmojiBody]): 必填参数为 topic_id、post_id、emoji_type、action。按 PostEmojiBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101915
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/post_emoji",
            json=self._checked_body(PostEmojiBody, fields),
            credential="bot",
            result_processor=response_parser(StatusResponse),
        )

    async def recall(self, **fields: Unpack[RecallBody]) -> StatusResponse:
        """接口英文名：recall.

        该接口用于撤回帖子/评论。

        Args:
            **fields (Unpack[RecallBody]): 必填参数为 topic_id、post_id。按 RecallBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101924
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/recall",
            json=self._checked_body(RecallBody, fields),
            credential="bot",
            result_processor=response_parser(StatusResponse),
        )

    async def search(self, **fields: Unpack[SearchBody]) -> SearchResponse:
        """接口英文名：search.

        该接口用于搜索频道列表。

        Args:
            **fields (Unpack[SearchBody]): 必填参数为 keyword_list。按 SearchBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SearchResponse: 包含 job_id、topic_list、has_more、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101923
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/search",
            json=self._checked_body(SearchBody, fields),
            credential="bot",
            result_processor=response_parser(SearchResponse),
        )

    async def send_post(self, **fields: Unpack[SendPostBody]) -> SendPostResponse:
        """接口英文名：send_post.

        该接口用于发送帖子。

        Args:
            **fields (Unpack[SendPostBody]): 必填参数为 topic_id、content。按 SendPostBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SendPostResponse: 包含 post_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101924
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/send_post",
            json=self._checked_body(SendPostBody, fields),
            credential="bot",
            result_processor=response_parser(SendPostResponse),
        )

    async def send_reply(self, **fields: Unpack[SendReplyBody]) -> SendReplyResponse:
        """接口英文名：send_reply.

        该接口用于发送评论。

        Args:
            **fields (Unpack[SendReplyBody]): 必填参数为 topic_id、post_id、content。按 SendReplyBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SendReplyResponse: 包含 reply_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101915
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/send_reply",
            json=self._checked_body(SendReplyBody, fields),
            credential="bot",
            result_processor=response_parser(SendReplyResponse),
        )
