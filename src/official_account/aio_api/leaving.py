# Generated from src/official_account/api/leaving.py by tools/generate_aio_api.py.
"""公众号留言接口."""

from typing import Optional

from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.leaving import (
    CloseCommentRequest,
    DelCommentRequest,
    DelReplyCommentRequest,
    ElectCommentRequest,
    ListCommentRequest,
    ListCommentResponse,
    OpenArticleCommentRequest,
    ReplyCommentRequest,
    StatusResponse,
    UnelectCommentRequest,
)
from ._base import OfficialAccountAPI


class LeavingAPI(OfficialAccountAPI):
    """公众号留言接口."""

    @validate_request
    async def close_comment(
        self,
        msg_data_id: int,
        *,
        index: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：closecomment.

        该接口用于关闭指定群发文章的留言功能。

        Args:
            msg_data_id (int): 群发返回的msg_data_id。
            index (Optional[int]): 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_closecomment.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_closecomment.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/leaving/api_closecomment.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/leaving/api_closecomment.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/comment/close",
            json=CloseCommentRequest(msg_data_id=msg_data_id, index=index).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def del_comment(
        self,
        msg_data_id: int,
        user_comment_id: int,
        *,
        index: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：delcomment.

        该接口用于删除指定文章中的一条留言。

        Args:
            msg_data_id (int): 群发返回的msg_data_id。
            user_comment_id (int): 评论id。
            index (Optional[int]): 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_delcomment.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_delcomment.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/leaving/api_delcomment.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/leaving/api_delcomment.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/comment/delete",
            json=DelCommentRequest(
                msg_data_id=msg_data_id, index=index, user_comment_id=user_comment_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def del_reply_comment(
        self,
        msg_data_id: int,
        user_comment_id: int,
        *,
        index: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：delreplycomment.

        该接口用于删除公众号对指定留言的回复。

        Args:
            msg_data_id (int): 群发返回的msg_data_id。
            user_comment_id (int): 评论id。
            index (Optional[int]): 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_delreplycomment.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_delreplycomment.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/leaving/api_delreplycomment.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/leaving/api_delreplycomment.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/comment/reply/delete",
            json=DelReplyCommentRequest(
                msg_data_id=msg_data_id, index=index, user_comment_id=user_comment_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def elect_comment(
        self,
        msg_data_id: int,
        user_comment_id: int,
        *,
        index: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：electcomment.

        该接口用于将指定文章中的一条留言设为精选。

        Args:
            msg_data_id (int): 群发返回的msg_data_id。
            user_comment_id (int): 用户评论id。
            index (Optional[int]): 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_electcomment.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_electcomment.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/leaving/api_electcomment.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/leaving/api_electcomment.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/comment/markelect",
            json=ElectCommentRequest(
                msg_data_id=msg_data_id, index=index, user_comment_id=user_comment_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(type="comment_type")
    @validate_request
    async def list_comment(
        self,
        msg_data_id: int,
        begin: int,
        count: int,
        comment_type: int,
        *,
        index: Optional[int] = 0,
    ) -> ListCommentResponse:
        """接口英文名：listComment.

        该接口用于分页查询指定群发文章的留言。

        Args:
            msg_data_id (int): 群发返回的msg_data_id。
            begin (int): 起始位置。
            count (int): 获取数目（>=50会被拒绝）。
            comment_type (int): 0 表示全部评论，1 表示普通评论，2 表示精选评论。
            index (Optional[int]): 多图文时，用来指定第几篇图文，从0开始，不带默认返回该msg_data_id的第一篇图文。

        Returns:
            ListCommentResponse: 包含 comment、total。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_listcomment.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_listcomment.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/leaving/api_listcomment.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/leaving/api_listcomment.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/comment/list",
            json=ListCommentRequest(
                msg_data_id=msg_data_id,
                index=index,
                begin=begin,
                count=count,
                type=comment_type,
            ).to_payload(),
            result_processor=response_parser(ListCommentResponse),
        )

    @validate_request
    async def open_article_comment(
        self,
        msg_data_id: int,
        *,
        index: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：openArticleComment.

        该接口用于开启指定群发文章的留言功能。

        Args:
            msg_data_id (int): 群发返回的msg_data_id。
            index (Optional[int]): 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_openarticlecomment.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_openarticlecomment.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/leaving/api_openarticlecomment.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/leaving/api_openarticlecomment.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/comment/open",
            json=OpenArticleCommentRequest(
                msg_data_id=msg_data_id, index=index
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def reply_comment(
        self,
        msg_data_id: int,
        user_comment_id: int,
        content: str,
        *,
        index: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：replycomment.

        该接口用于以公众号身份回复指定文章中的留言。

        Args:
            msg_data_id (int): 群发返回的msg_data_id。
            user_comment_id (int): 评论id。
            content (str): 回复内容。
            index (Optional[int]): 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_replycomment.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_replycomment.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/leaving/api_replycomment.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/leaving/api_replycomment.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/comment/reply/add",
            json=ReplyCommentRequest(
                msg_data_id=msg_data_id,
                index=index,
                user_comment_id=user_comment_id,
                content=content,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def unelect_comment(
        self,
        msg_data_id: int,
        user_comment_id: int,
        *,
        index: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：unelectcomment.

        该接口用于取消指定留言的精选状态。

        Args:
            msg_data_id (int): 群发返回的msg_data_id。
            user_comment_id (int): 用户评论id。
            index (Optional[int]): 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_unelectcomment.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/leaving/api_unelectcomment.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/leaving/api_unelectcomment.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/leaving/api_unelectcomment.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/comment/unmarkelect",
            json=UnelectCommentRequest(
                msg_data_id=msg_data_id, index=index, user_comment_id=user_comment_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
