# Generated from src/miniapp/api/transaction_guarantee/comment.py by tools/generate_aio_api.py.
from typing import Any, List, Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.transaction_guarantee.comment import (
    AddCommentReplyRequest,
    AddCommentReplyResponse,
    AddReplyRequest,
    AddReplyResponse,
    CommentIdParams,
    ConfirmCompromiseRequest,
    ConfirmCompromiseResponse,
    DeleteCommentReplyRequest,
    DeleteCommentReplyResponse,
    DeleteReplyRequest,
    DeleteReplyResponse,
    GetCCommentListParams,
    GetCCommentListResponse,
    GetCommentInfoResponse,
    GetCommentReplyListResponse,
    ResetApiKfQuotaRequest,
    ResetApiKfQuotaResponse,
)


class CommentAPI(MiniAppAPI):
    @renamed_keywords(commentId="comment_id", replyId="reply_id")
    @validate_request
    async def add_comment_reply(
        self, comment_id: str, reply_id: str, content: str
    ) -> AddCommentReplyResponse:
        """接口英文名：addCommenTreply

        该接口用于创建回复。

        :param comment_id: 评价的 id。
        :type comment_id: str
        :param reply_id: 评论的 id。
        :type reply_id: str
        :param content: 回复评论的内容。
        :type content: str
        :returns: AddCommentReplyResponse 对象中的 success 表示请求是否成功状态。
        :rtype: AddCommentReplyResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addcommentreply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addcommentreply.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/comment/commentreply/add",
            json=AddCommentReplyRequest(
                commentId=comment_id, replyId=reply_id, content=content
            ).to_payload(),
            result_processor=response_parser(AddCommentReplyResponse),
        )

    @renamed_keywords(commentId="comment_id")
    @validate_request
    async def add_reply(self, comment_id: str, content: str) -> AddReplyResponse:
        """接口英文名：addReply

        该接口用于创建评论。

        :param comment_id: 评价的 id。
        :type comment_id: str
        :param content: 评论的内容。
        :type content: str
        :returns: AddReplyResponse 对象中的 success 表示请求是否成功状态。
        :rtype: AddReplyResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addreply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addreply.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/comment/reply/add",
            json=AddReplyRequest(commentId=comment_id, content=content).to_payload(),
            result_processor=response_parser(AddReplyResponse),
        )

    @renamed_keywords(commentId="comment_id", picList="pic_list")
    @validate_request
    async def confirm_compromise(
        self, comment_id: str, pic_list: List[Any], content: str
    ) -> ConfirmCompromiseResponse:
        """接口英文名：confirmCompromise

        该接口用于确认和解。

        :param comment_id: 评价的 id。
        :type comment_id: str
        :param pic_list: 和解的图片mediaId集合,可参考素材管理。
        :type pic_list: List[Any]
        :param content: 和解的文本内容。
        :type content: str
        :returns: ConfirmCompromiseResponse 对象中的 success 表示请求是否成功状态。
        :rtype: ConfirmCompromiseResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_confirmcompromise.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_confirmcompromise.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/comment/confirmcompromise",
            json=ConfirmCompromiseRequest(
                commentId=comment_id, picList=pic_list, content=content
            ).to_payload(),
            result_processor=response_parser(ConfirmCompromiseResponse),
        )

    @renamed_keywords(
        commentId="comment_id", replyId="reply_id", commentReplyId="comment_reply_id"
    )
    @validate_request
    async def delete_comment_reply(
        self, comment_id: str, reply_id: str, comment_reply_id: str
    ) -> DeleteCommentReplyResponse:
        """接口英文名：deleteCommenTreply

        该接口用于删除回复。

        :param comment_id: 评价的 id。
        :type comment_id: str
        :param reply_id: 评论的 id。
        :type reply_id: str
        :param comment_reply_id: 回复评论的 id。
        :type comment_reply_id: str
        :returns: DeleteCommentReplyResponse 对象中的 success 表示请求是否成功状态。
        :rtype: DeleteCommentReplyResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletecommentreply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletecommentreply.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/comment/commentreply/delete",
            json=DeleteCommentReplyRequest(
                commentId=comment_id, replyId=reply_id, commentReplyId=comment_reply_id
            ).to_payload(),
            result_processor=response_parser(DeleteCommentReplyResponse),
        )

    @renamed_keywords(commentId="comment_id", replyId="reply_id")
    @validate_request
    async def delete_reply(self, comment_id: str, reply_id: str) -> DeleteReplyResponse:
        """接口英文名：deleteReply

        该接口用于删除评论。

        :param comment_id: 评价的 id。
        :type comment_id: str
        :param reply_id: 评论的 id。
        :type reply_id: str
        :returns: DeleteReplyResponse 对象中的 success 表示请求是否成功状态。
        :rtype: DeleteReplyResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletereply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletereply.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/comment/reply/delete",
            json=DeleteReplyRequest(
                commentId=comment_id, replyId=reply_id
            ).to_payload(),
            result_processor=response_parser(DeleteReplyResponse),
        )

    @renamed_keywords(
        startTime="start_time", endTime="end_time", filterType="filter_type"
    )
    @validate_request
    async def get_c_comment_list(
        self,
        start_time: str,
        end_time: str,
        *,
        filter_type: Optional[int] = None,
        offset: Optional[int] = 0,
        limit: Optional[int] = 8,
    ) -> GetCCommentListResponse:
        """接口英文名：getCcommentList

        该接口用于查询评价列表。

        :param start_time: 查询时间段的开始时间。
        :type start_time: str
        :param end_time: 查询时间段的结束时间。
        :type end_time: str
        :param filter_type: 过滤的数据类型。
        :type filter_type: Optional[int]
        :param offset: 开始读取评论的位置，首页从 0 开始。
        :type offset: Optional[int]
        :param limit: 查询每页中的数量，默认值为 8。
        :type limit: Optional[int]
        :returns: GetCCommentListResponse 对象，包含 offset、total、comment_list。
        :rtype: GetCCommentListResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getccommentlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getccommentlist.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/comment/mpcommentlist/get",
            params=parse_query(
                GetCCommentListParams,
                {
                    "startTime": start_time,
                    "endTime": end_time,
                    "filterType": filter_type,
                    "offset": offset,
                    "limit": limit,
                },
            ),
            result_processor=response_parser(GetCCommentListResponse),
        )

    @renamed_keywords(commentId="comment_id")
    @validate_request
    async def get_comment_info(self, comment_id: str) -> GetCommentInfoResponse:
        """接口英文名：getCommentInfo

        该接口用于查询评价详情。

        :param comment_id: 评价的 id。
        :type comment_id: str
        :returns: GetCommentInfoResponse 对象，包含 info、process_info、old_comment。
        :rtype: GetCommentInfoResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentinfo.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/comment/commentinfo/get",
            params=parse_query(CommentIdParams, {"commentId": comment_id}),
            result_processor=response_parser(GetCommentInfoResponse),
        )

    @renamed_keywords(commentId="comment_id")
    @validate_request
    async def get_comment_reply_list(
        self, comment_id: str
    ) -> GetCommentReplyListResponse:
        """接口英文名：getCommenTreplyList

        该接口用于查询评论列表。

        :param comment_id: 评价的 id。
        :type comment_id: str
        :returns: GetCommentReplyListResponse 对象中的 list 表示评论（评论回复第一条内容）。
        :rtype: GetCommentReplyListResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentreplylist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentreplylist.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/comment/replyandcommentreplylist/get",
            params=parse_query(CommentIdParams, {"commentId": comment_id}),
            result_processor=response_parser(GetCommentReplyListResponse),
        )

    @renamed_keywords(commentId="comment_id")
    @validate_request
    async def reset_api_kf_quota(self, comment_id: str) -> ResetApiKfQuotaResponse:
        """接口英文名：resetApiKfQuota

        该接口用于重置Api客服quota。

        :param comment_id: 评价的 id。
        :type comment_id: str
        :returns: ResetApiKfQuotaResponse 对象中的 success 表示请求是否成功状态。
        :rtype: ResetApiKfQuotaResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_resetapikfquota.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_resetapikfquota.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/comment/apikfquota/reset",
            json=ResetApiKfQuotaRequest(commentId=comment_id).to_payload(),
            result_processor=response_parser(ResetApiKfQuotaResponse),
        )
