from typing import Any, List, Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.transaction_guarantee.comment import (
    AddCommenTreplyRequest,
    AddCommenTreplyResponse,
    AddReplyRequest,
    AddReplyResponse,
    CommentIdParams,
    ConfirmCompromiseRequest,
    ConfirmCompromiseResponse,
    DeleteCommenTreplyRequest,
    DeleteCommenTreplyResponse,
    DeleteReplyRequest,
    DeleteReplyResponse,
    GetCcommentListParams,
    GetCcommentListResponse,
    GetCommentInfoResponse,
    GetCommenTreplyListResponse,
    ResetApiKfQuotaRequest,
    ResetApiKfQuotaResponse,
)


class CommentAPI(MiniAppAPI):
    @validate_request
    def addcommentreply(
        self, commentId: str, replyId: str, content: str
    ) -> AccountResponse[AddCommenTreplyResponse]:
        """接口英文名：addCommenTreply

        该接口用于创建回复。

        :param commentId: 评价的 id。
        :type commentId: str
        :param replyId: 评论的 id。
        :type replyId: str
        :param content: 回复评论的内容。
        :type content: str
        :returns: AddCommenTreplyResponse 对象中的 success 表示请求是否成功状态。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddCommenTreplyResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addcommentreply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addcommentreply.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/commentreply/add",
            json=AddCommenTreplyRequest(
                commentId=commentId, replyId=replyId, content=content
            ).to_payload(),
            result_processor=account_response_parser(AddCommenTreplyResponse),
        )

    @validate_request
    def addreply(
        self, commentId: str, content: str
    ) -> AccountResponse[AddReplyResponse]:
        """接口英文名：addReply

        该接口用于创建评论。

        :param commentId: 评价的 id。
        :type commentId: str
        :param content: 评论的内容。
        :type content: str
        :returns: AddReplyResponse 对象中的 success 表示请求是否成功状态。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddReplyResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addreply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_addreply.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/reply/add",
            json=AddReplyRequest(commentId=commentId, content=content).to_payload(),
            result_processor=account_response_parser(AddReplyResponse),
        )

    @validate_request
    def confirmcompromise(
        self, commentId: str, picList: List[Any], content: str
    ) -> AccountResponse[ConfirmCompromiseResponse]:
        """接口英文名：confirmCompromise

        该接口用于确认和解。

        :param commentId: 评价的 id。
        :type commentId: str
        :param picList: 和解的图片mediaId集合,可参考素材管理。
        :type picList: List[Any]
        :param content: 和解的文本内容。
        :type content: str
        :returns: ConfirmCompromiseResponse 对象中的 success 表示请求是否成功状态。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ConfirmCompromiseResponse]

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
            result_processor=account_response_parser(ConfirmCompromiseResponse),
        )

    @validate_request
    def deletecommentreply(
        self, commentId: str, replyId: str, commentReplyId: str
    ) -> AccountResponse[DeleteCommenTreplyResponse]:
        """接口英文名：deleteCommenTreply

        该接口用于删除回复。

        :param commentId: 评价的 id。
        :type commentId: str
        :param replyId: 评论的 id。
        :type replyId: str
        :param commentReplyId: 回复评论的 id。
        :type commentReplyId: str
        :returns: DeleteCommenTreplyResponse 对象中的 success 表示请求是否成功状态。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DeleteCommenTreplyResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletecommentreply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletecommentreply.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/commentreply/delete",
            json=DeleteCommenTreplyRequest(
                commentId=commentId, replyId=replyId, commentReplyId=commentReplyId
            ).to_payload(),
            result_processor=account_response_parser(DeleteCommenTreplyResponse),
        )

    @validate_request
    def deletereply(
        self, commentId: str, replyId: str
    ) -> AccountResponse[DeleteReplyResponse]:
        """接口英文名：deleteReply

        该接口用于删除评论。

        :param commentId: 评价的 id。
        :type commentId: str
        :param replyId: 评论的 id。
        :type replyId: str
        :returns: DeleteReplyResponse 对象中的 success 表示请求是否成功状态。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DeleteReplyResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletereply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_deletereply.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/reply/delete",
            json=DeleteReplyRequest(commentId=commentId, replyId=replyId).to_payload(),
            result_processor=account_response_parser(DeleteReplyResponse),
        )

    @validate_request
    def getccommentlist(
        self,
        startTime: str,
        endTime: str,
        *,
        filterType: Optional[int] = None,
        offset: Optional[int] = 0,
        limit: Optional[int] = 8,
    ) -> AccountResponse[GetCcommentListResponse]:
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
        :returns: GetCcommentListResponse 对象，包含 offset、total、commentList。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCcommentListResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getccommentlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getccommentlist.md
        """
        return self._request(
            "GET",
            "/wxaapi/comment/mpcommentlist/get",
            params=parse_query(
                GetCcommentListParams,
                {
                    "startTime": startTime,
                    "endTime": endTime,
                    "filterType": filterType,
                    "offset": offset,
                    "limit": limit,
                },
            ),
            result_processor=account_response_parser(GetCcommentListResponse),
        )

    @validate_request
    def getcommentinfo(self, commentId: str) -> AccountResponse[GetCommentInfoResponse]:
        """接口英文名：getCommentInfo

        该接口用于查询评价详情。

        :param commentId: 评价的 id。
        :type commentId: str
        :returns: GetCommentInfoResponse 对象，包含 info、processInfo、oldComment。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCommentInfoResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentinfo.md
        """
        return self._request(
            "GET",
            "/wxaapi/comment/commentinfo/get",
            params=parse_query(CommentIdParams, {"commentId": commentId}),
            result_processor=account_response_parser(GetCommentInfoResponse),
        )

    @validate_request
    def getcommentreplylist(
        self, commentId: str
    ) -> AccountResponse[GetCommenTreplyListResponse]:
        """接口英文名：getCommenTreplyList

        该接口用于查询评论列表。

        :param commentId: 评价的 id。
        :type commentId: str
        :returns: GetCommenTreplyListResponse 对象中的 list 表示评论（评论回复第一条内容）。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCommenTreplyListResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentreplylist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_getcommentreplylist.md
        """
        return self._request(
            "GET",
            "/wxaapi/comment/replyandcommentreplylist/get",
            params=parse_query(CommentIdParams, {"commentId": commentId}),
            result_processor=account_response_parser(GetCommenTreplyListResponse),
        )

    @validate_request
    def resetapikfquota(
        self, commentId: str
    ) -> AccountResponse[ResetApiKfQuotaResponse]:
        """接口英文名：resetApiKfQuota

        该接口用于重置Api客服quota。

        :param commentId: 评价的 id。
        :type commentId: str
        :returns: ResetApiKfQuotaResponse 对象中的 success 表示请求是否成功状态。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ResetApiKfQuotaResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_resetapikfquota.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/comment/api_resetapikfquota.md
        """
        return self._request(
            "POST",
            "/wxaapi/comment/apikfquota/reset",
            json=ResetApiKfQuotaRequest(commentId=commentId).to_payload(),
            result_processor=account_response_parser(ResetApiKfQuotaResponse),
        )
