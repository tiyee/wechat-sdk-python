"""微信公众号 public 接口。"""

from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.public import (
    FreePublishBatchGetRequest,
    FreePublishBatchGetResponse,
    FreepublishDeleteRequest,
    FreepublishGetarticleRequest,
    FreePublishGetArticleResponse,
    FreePublishGetRequest,
    FreePublishGetResponse,
    FreePublishSubmitRequest,
    FreePublishSubmitResponse,
    StatusResponse,
)

from ..base_api import OfficialAccountAPI


class PublicAPI(OfficialAccountAPI):
    @validate_request
    def freepublish_batchget(
        self,
        offset: int,
        count: int,
        *,
        no_content: Optional[int] = 0,
    ) -> AccountResponse[FreePublishBatchGetResponse]:
        """接口英文名：freepublish_batchget

        该接口用于分页获取已经成功发布的消息列表。

        :param offset: 从全部素材的该偏移位置开始返回，0表示从第一个素材返回。
        :type offset: int
        :param count: 返回素材的数量，取值在1到20之间。
        :type count: int
        :param no_content: 1 表示不返回content字段，0表示正常返回，默认为0。
        :type no_content: Optional[int]
        :returns: FreePublishBatchGetResponse 对象，包含 total_count、item_count、item。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[FreePublishBatchGetResponse]

        适用账号：公众号（仅认证）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_batchget.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_batchget.md
        """
        return self._request(
            "POST",
            "/cgi-bin/freepublish/batchget",
            json=FreePublishBatchGetRequest(
                offset=offset, count=count, no_content=no_content
            ).to_payload(),
            result_processor=account_response_parser(FreePublishBatchGetResponse),
        )

    @validate_request
    def freepublish_get(
        self, publish_id: str
    ) -> AccountResponse[FreePublishGetResponse]:
        """接口英文名：freepublish_get

        该接口用于根据发布任务 ID 查询状态和发布结果。

        :param publish_id: 发布任务id。
        :type publish_id: str
        :returns: FreePublishGetResponse 对象，包含 publish_id、publish_status、article_id、article_detail 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[FreePublishGetResponse]

        适用账号：公众号（仅认证）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_get.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_get.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_get.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_get.md
        """
        return self._request(
            "POST",
            "/cgi-bin/freepublish/get",
            json=FreePublishGetRequest(publish_id=publish_id).to_payload(),
            result_processor=account_response_parser(FreePublishGetResponse),
        )

    @validate_request
    def freepublish_submit(
        self, media_id: str
    ) -> AccountResponse[FreePublishSubmitResponse]:
        """接口英文名：freepublish_submit

        该接口用于将指定草稿提交发布并获取发布任务 ID。

        :param media_id: 要发布的草稿的media_id。
        :type media_id: str
        :returns: FreePublishSubmitResponse 对象，包含 publish_id、msg_data_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[FreePublishSubmitResponse]

        适用账号：公众号（仅认证）、服务号（可调用）。
        提交后使用 public.freepublish_get 查询 publish_id 的状态。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_submit.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_submit.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_submit.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_submit.md
        """
        return self._request(
            "POST",
            "/cgi-bin/freepublish/submit",
            json=FreePublishSubmitRequest(media_id=media_id).to_payload(),
            result_processor=account_response_parser(FreePublishSubmitResponse),
        )

    @validate_request
    def freepublishdelete(
        self,
        article_id: str,
        *,
        index: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：freepublishDelete

        该接口用于删除已发布的文章。

        :param article_id: 成功发布时返回的 article_id。
        :type article_id: str
        :param index: 要删除的文章在图文消息中的位置，第一篇编号为1，该字段不填或填0会删除全部文章。
        :type index: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishdelete.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishdelete.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/public/api_freepublishdelete.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/public/api_freepublishdelete.md
        """
        return self._request(
            "POST",
            "/cgi-bin/freepublish/delete",
            json=FreepublishDeleteRequest(
                article_id=article_id, index=index
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def freepublishgetarticle(
        self, article_id: str
    ) -> AccountResponse[FreePublishGetArticleResponse]:
        """接口英文名：freepublishGetarticle

        该接口用于根据文章 ID 获取已发布的图文内容。

        :param article_id: 要获取的草稿的article_id。
        :type article_id: str
        :returns: FreePublishGetArticleResponse 对象中的 news_item 表示图文信息集合。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[FreePublishGetArticleResponse]

        适用账号：公众号（仅认证）、服务号（可调用）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishgetarticle.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishgetarticle.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/public/api_freepublishgetarticle.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/public/api_freepublishgetarticle.md
        """
        return self._request(
            "POST",
            "/cgi-bin/freepublish/getarticle",
            json=FreepublishGetarticleRequest(article_id=article_id).to_payload(),
            result_processor=account_response_parser(FreePublishGetArticleResponse),
        )
