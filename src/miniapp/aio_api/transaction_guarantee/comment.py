# Generated from src/miniapp/api/transaction_guarantee/comment.py by tools/generate_aio_api.py.
"""小程序交易保障评价接口."""

from typing import Any, List, Optional

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.transaction_guarantee.comment import (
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
from .._base import MiniAppAPI


class CommentAPI(MiniAppAPI):
    """小程序交易保障评价接口."""

    @renamed_keywords(commentId="comment_id", replyId="reply_id")
    @validate_request
    async def add_comment_reply(
        self, comment_id: str, reply_id: str, content: str
    ) -> AddCommentReplyResponse:
        """接口英文名：addCommenTreply.

        该接口用于创建回复。

        Args:
            comment_id (str): 评价的 id。
            reply_id (str): 评论的 id。
            content (str): 回复评论的内容。

        Returns:
            AddCommentReplyResponse: success 表示请求是否成功状态。

        Notes:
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
        """接口英文名：addReply.

        该接口用于创建评论。

        Args:
            comment_id (str): 评价的 id。
            content (str): 评论的内容。

        Returns:
            AddReplyResponse: success 表示请求是否成功状态。

        Notes:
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
        """接口英文名：confirmCompromise.

        该接口用于确认和解。

        Args:
            comment_id (str): 评价的 id。
            pic_list (List[Any]): 和解的图片mediaId集合,可参考素材管理。
            content (str): 和解的文本内容。

        Returns:
            ConfirmCompromiseResponse: success 表示请求是否成功状态。

        Notes:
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
        """接口英文名：deleteCommenTreply.

        该接口用于删除回复。

        Args:
            comment_id (str): 评价的 id。
            reply_id (str): 评论的 id。
            comment_reply_id (str): 回复评论的 id。

        Returns:
            DeleteCommentReplyResponse: success 表示请求是否成功状态。

        Notes:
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
        """接口英文名：deleteReply.

        该接口用于删除评论。

        Args:
            comment_id (str): 评价的 id。
            reply_id (str): 评论的 id。

        Returns:
            DeleteReplyResponse: success 表示请求是否成功状态。

        Notes:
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
        """接口英文名：getCcommentList.

        该接口用于查询评价列表。

        Args:
            start_time (str): 查询时间段的开始时间。
            end_time (str): 查询时间段的结束时间。
            filter_type (Optional[int]): 过滤的数据类型。
            offset (Optional[int]): 开始读取评论的位置，首页从 0 开始。
            limit (Optional[int]): 查询每页中的数量，默认值为 8。

        Returns:
            GetCCommentListResponse: 包含 offset、total、comment_list。

        Notes:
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
        """接口英文名：getCommentInfo.

        该接口用于查询评价详情。

        Args:
            comment_id (str): 评价的 id。

        Returns:
            GetCommentInfoResponse: 包含 info、process_info、old_comment。

        Notes:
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
        """接口英文名：getCommenTreplyList.

        该接口用于查询评论列表。

        Args:
            comment_id (str): 评价的 id。

        Returns:
            GetCommentReplyListResponse: list 表示评论（评论回复第一条内容）。

        Notes:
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
        """接口英文名：resetApiKfQuota.

        该接口用于重置Api客服quota。

        Args:
            comment_id (str): 评价的 id。

        Returns:
            ResetApiKfQuotaResponse: success 表示请求是否成功状态。

        Notes:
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
