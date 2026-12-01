from typing import Any, List, Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.base_api import MiniAppAPI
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
    @validate_request
    def add_comment_reply(
        self, commentId: str, replyId: str, content: str
    ) -> AddCommentReplyResponse:
        """接口英文名：addCommenTreply

        该接口用于创建回复。

        :param commentId: 评价的 id。
        :type commentId: str
        :param replyId: 评论的 id。
        :type replyId: str
        :param content: 回复评论的内容。
        :type content: str
        :returns: AddCommentReplyResponse 对象中的 success 表示请求是否成功状态。
        :rtype: AddCommentReplyResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addcommentreply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addcommentreply.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/commentreply/add",
            json=AddCommentReplyRequest(
                commentId=commentId, replyId=replyId, content=content
            ).to_payload(),
            result_processor=response_parser(AddCommentReplyResponse),
        )

    @validate_request
    def add_reply(self, commentId: str, content: str) -> AddReplyResponse:
        """接口英文名：addReply

        该接口用于创建评论。

        :param commentId: 评价的 id。
        :type commentId: str
        :param content: 评论的内容。
        :type content: str
        :returns: AddReplyResponse 对象中的 success 表示请求是否成功状态。
        :rtype: AddReplyResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addreply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addreply.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/reply/add",
            json=AddReplyRequest(commentId=commentId, content=content).to_payload(),
            result_processor=response_parser(AddReplyResponse),
        )

    @validate_request
    def confirm_compromise(
        self, commentId: str, picList: List[Any], content: str
    ) -> ConfirmCompromiseResponse:
        """接口英文名：confirmCompromise

        该接口用于确认和解。

        :param commentId: 评价的 id。
        :type commentId: str
        :param picList: 和解的图片mediaId集合,可参考素材管理。
        :type picList: List[Any]
        :param content: 和解的文本内容。
        :type content: str
        :returns: ConfirmCompromiseResponse 对象中的 success 表示请求是否成功状态。
        :rtype: ConfirmCompromiseResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_confirmcompromise.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_confirmcompromise.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/confirmcompromise",
            json=ConfirmCompromiseRequest(
                commentId=commentId, picList=picList, content=content
            ).to_payload(),
            result_processor=response_parser(ConfirmCompromiseResponse),
        )

    @validate_request
    def delete_comment_reply(
        self, commentId: str, replyId: str, commentReplyId: str
    ) -> DeleteCommentReplyResponse:
        """接口英文名：deleteCommenTreply

        该接口用于删除回复。

        :param commentId: 评价的 id。
        :type commentId: str
        :param replyId: 评论的 id。
        :type replyId: str
        :param commentReplyId: 回复评论的 id。
        :type commentReplyId: str
        :returns: DeleteCommentReplyResponse 对象中的 success 表示请求是否成功状态。
        :rtype: DeleteCommentReplyResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletecommentreply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletecommentreply.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/commentreply/delete",
            json=DeleteCommentReplyRequest(
                commentId=commentId, replyId=replyId, commentReplyId=commentReplyId
            ).to_payload(),
            result_processor=response_parser(DeleteCommentReplyResponse),
        )

    @validate_request
    def delete_reply(self, commentId: str, replyId: str) -> DeleteReplyResponse:
        """接口英文名：deleteReply

        该接口用于删除评论。

        :param commentId: 评价的 id。
        :type commentId: str
        :param replyId: 评论的 id。
        :type replyId: str
        :returns: DeleteReplyResponse 对象中的 success 表示请求是否成功状态。
        :rtype: DeleteReplyResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletereply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletereply.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/reply/delete",
            json=DeleteReplyRequest(commentId=commentId, replyId=replyId).to_payload(),
            result_processor=response_parser(DeleteReplyResponse),
        )

    @validate_request
    def get_c_comment_list(
        self,
        startTime: str,
        endTime: str,
        *,
        filterType: Optional[int] = None,
        offset: Optional[int] = 0,
        limit: Optional[int] = 8,
    ) -> GetCCommentListResponse:
        """接口英文名：getCcommentList

        该接口用于查询评价列表。

        :param startTime: 查询时间段的开始时间。
        :type startTime: str
        :param endTime: 查询时间段的结束时间。
        :type endTime: str
        :param filterType: 过滤的数据类型。
        :type filterType: Optional[int]
        :param offset: 开始读取评论的位置，首页从 0 开始。
        :type offset: Optional[int]
        :param limit: 查询每页中的数量，默认值为 8。
        :type limit: Optional[int]
        :returns: GetCCommentListResponse 对象，包含 offset、total、commentList。
        :rtype: GetCCommentListResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getccommentlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getccommentlist.md
        """
        return self._request(
            "GET",
            "/wxaapi/comment/mpcommentlist/get",
            params=parse_query(
                GetCCommentListParams,
                {
                    "startTime": startTime,
                    "endTime": endTime,
                    "filterType": filterType,
                    "offset": offset,
                    "limit": limit,
                },
            ),
            result_processor=response_parser(GetCCommentListResponse),
        )

    @validate_request
    def get_comment_info(self, commentId: str) -> GetCommentInfoResponse:
        """接口英文名：getCommentInfo

        该接口用于查询评价详情。

        :param commentId: 评价的 id。
        :type commentId: str
        :returns: GetCommentInfoResponse 对象，包含 info、processInfo、oldComment。
        :rtype: GetCommentInfoResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentinfo.md
        """
        return self._request(
            "GET",
            "/wxaapi/comment/commentinfo/get",
            params=parse_query(CommentIdParams, {"commentId": commentId}),
            result_processor=response_parser(GetCommentInfoResponse),
        )

    @validate_request
    def get_comment_reply_list(self, commentId: str) -> GetCommentReplyListResponse:
        """接口英文名：getCommenTreplyList

        该接口用于查询评论列表。

        :param commentId: 评价的 id。
        :type commentId: str
        :returns: GetCommentReplyListResponse 对象中的 list 表示评论（评论回复第一条内容）。
        :rtype: GetCommentReplyListResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentreplylist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentreplylist.md
        """
        return self._request(
            "GET",
            "/wxaapi/comment/replyandcommentreplylist/get",
            params=parse_query(CommentIdParams, {"commentId": commentId}),
            result_processor=response_parser(GetCommentReplyListResponse),
        )

    @validate_request
    def reset_api_kf_quota(self, commentId: str) -> ResetApiKfQuotaResponse:
        """接口英文名：resetApiKfQuota

        该接口用于重置Api客服quota。

        :param commentId: 评价的 id。
        :type commentId: str
        :returns: ResetApiKfQuotaResponse 对象中的 success 表示请求是否成功状态。
        :rtype: ResetApiKfQuotaResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_resetapikfquota.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_resetapikfquota.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/apikfquota/reset",
            json=ResetApiKfQuotaRequest(commentId=commentId).to_payload(),
            result_processor=response_parser(ResetApiKfQuotaResponse),
        )
