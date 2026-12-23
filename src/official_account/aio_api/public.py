# Generated from src/official_account/api/public.py by tools/generate_aio_api.py.
"""公众号发布管理接口."""

from typing import Optional

from ...core.request import validate_request
from ...core.responses import response_parser
from ..models.public import (
    FreePublishBatchGetRequest,
    FreePublishBatchGetResponse,
    FreePublishDeleteRequest,
    FreePublishGetArticleRequest,
    FreePublishGetArticleResponse,
    FreePublishGetRequest,
    FreePublishGetResponse,
    FreePublishSubmitRequest,
    FreePublishSubmitResponse,
    StatusResponse,
)
from ._base import OfficialAccountAPI


class PublicAPI(OfficialAccountAPI):
    """公众号发布管理接口."""

    @validate_request
    async def free_publish_batch_get(
        self,
        offset: int,
        count: int,
        *,
        no_content: Optional[int] = 0,
    ) -> FreePublishBatchGetResponse:
        """接口英文名：freepublish_batchget.

        该接口用于分页获取已经成功发布的消息列表。

        Args:
            offset (int): 从全部素材的该偏移位置开始返回，0表示从第一个素材返回。
            count (int): 返回素材的数量，取值在1到20之间。
            no_content (Optional[int]): 1 表示不返回content字段，0表示正常返回，默认为0。

        Returns:
            FreePublishBatchGetResponse: 包含 total_count、item_count、item。

        Notes:
            适用账号：公众号（仅认证）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_batchget.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_batchget.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/freepublish/batchget",
            json=FreePublishBatchGetRequest(
                offset=offset, count=count, no_content=no_content
            ).to_payload(),
            result_processor=response_parser(FreePublishBatchGetResponse),
        )

    @validate_request
    async def free_publish_get(self, publish_id: str) -> FreePublishGetResponse:
        """接口英文名：freepublish_get.

        该接口用于根据发布任务 ID 查询状态和发布结果。

        Args:
            publish_id (str): 发布任务id。

        Returns:
            FreePublishGetResponse: 包含 publish_id、publish_status、article_id、article_detail 等字段。

        Notes:
            适用账号：公众号（仅认证）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_get.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_get.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_get.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_get.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/freepublish/get",
            json=FreePublishGetRequest(publish_id=publish_id).to_payload(),
            result_processor=response_parser(FreePublishGetResponse),
        )

    @validate_request
    async def free_publish_submit(self, media_id: str) -> FreePublishSubmitResponse:
        """接口英文名：freepublish_submit.

        该接口用于将指定草稿提交发布并获取发布任务 ID。

        Args:
            media_id (str): 要发布的草稿的media_id。

        Returns:
            FreePublishSubmitResponse: 包含 publish_id、msg_data_id。

        Notes:
            适用账号：公众号（仅认证）、服务号（可调用）。
            提交后使用 public.freepublish_get 查询 publish_id 的状态。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_submit.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_submit.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_submit.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_submit.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/freepublish/submit",
            json=FreePublishSubmitRequest(media_id=media_id).to_payload(),
            result_processor=response_parser(FreePublishSubmitResponse),
        )

    @validate_request
    async def free_publish_delete(
        self,
        article_id: str,
        *,
        index: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：freepublishDelete.

        该接口用于删除已发布的文章。

        Args:
            article_id (str): 成功发布时返回的 article_id。
            index (Optional[int]): 要删除的文章在图文消息中的位置，第一篇编号为1，该字段不填或填0会删除全部文章。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishdelete.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishdelete.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/public/api_freepublishdelete.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/public/api_freepublishdelete.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/freepublish/delete",
            json=FreePublishDeleteRequest(
                article_id=article_id, index=index
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def free_publish_get_article(
        self, article_id: str
    ) -> FreePublishGetArticleResponse:
        """接口英文名：freepublishGetarticle.

        该接口用于根据文章 ID 获取已发布的图文内容。

        Args:
            article_id (str): 要获取的草稿的article_id。

        Returns:
            FreePublishGetArticleResponse: news_item 表示图文信息集合。

        Notes:
            适用账号：公众号（仅认证）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishgetarticle.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishgetarticle.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/public/api_freepublishgetarticle.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/public/api_freepublishgetarticle.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/freepublish/getarticle",
            json=FreePublishGetArticleRequest(article_id=article_id).to_payload(),
            result_processor=response_parser(FreePublishGetArticleResponse),
        )
