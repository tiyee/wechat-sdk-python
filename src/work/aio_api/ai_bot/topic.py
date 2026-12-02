# Generated from src/work/api/ai_bot/topic.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.ai_bot.topic import (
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


class TopicAPI(WorkAPI):
    DOWNLOAD_HOSTS = (
        *WorkAPI.DOWNLOAD_HOSTS,
        "ww-aibot-img-1258476243.cos.ap-guangzhou.myqcloud.com",
    )

    def _parse_chat_record(self, data: object) -> GetChatRecordResponse:
        record = response_parser(GetChatRecordResponse)(data)

        def check_messages(container):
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
        """接口英文名：edit

        该接口用于编辑帖子/评论。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[EditBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：get_chat_record

        该接口用于获取聊天记录内容。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetChatRecordBody]
        :returns: GetChatRecordResponse 对象，保留微信返回的业务字段。
        :rtype: GetChatRecordResponse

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
        """接口英文名：get_post_list

        该接口用于获取指定的帖子列表和内容。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetPostListBody]
        :returns: GetPostListResponse 对象，保留微信返回的业务字段。
        :rtype: GetPostListResponse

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
        """接口英文名：get_reply_list

        该接口用于获取指定的评论列表和内容。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetReplyListBody]
        :returns: GetReplyListResponse 对象，保留微信返回的业务字段。
        :rtype: GetReplyListResponse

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
        """接口英文名：get_search_result

        该接口用于获取搜索结果详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetSearchResultBody]
        :returns: GetSearchResultResponse 对象，保留微信返回的业务字段。
        :rtype: GetSearchResultResponse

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
        """接口英文名：get_topic_list

        该接口用于获取频道列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetTopicListBody]
        :returns: GetTopicListResponse 对象，保留微信返回的业务字段。
        :rtype: GetTopicListResponse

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
        """接口英文名：get_topic_member_list

        该接口用于获取频道成员列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetTopicMemberListBody]
        :returns: GetTopicMemberListResponse 对象，保留微信返回的业务字段。
        :rtype: GetTopicMemberListResponse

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
        """接口英文名：post_emoji

        该接口用于贴表情/取消贴表情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[PostEmojiBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：recall

        该接口用于撤回帖子/评论。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RecallBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：search

        该接口用于搜索频道列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SearchBody]
        :returns: SearchResponse 对象，保留微信返回的业务字段。
        :rtype: SearchResponse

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
        """接口英文名：send_post

        该接口用于发送帖子。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SendPostBody]
        :returns: SendPostResponse 对象，保留微信返回的业务字段。
        :rtype: SendPostResponse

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
        """接口英文名：send_reply

        该接口用于发送评论。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SendReplyBody]
        :returns: SendReplyResponse 对象，保留微信返回的业务字段。
        :rtype: SendReplyResponse

        https://developer.work.weixin.qq.com/document/path/101915
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/topic/send_reply",
            json=self._checked_body(SendReplyBody, fields),
            credential="bot",
            result_processor=response_parser(SendReplyResponse),
        )
