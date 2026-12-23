# Generated from src/official_account/api/draft_box/draft_manage.py by tools/generate_aio_api.py.
"""公众号草稿箱草稿管理接口."""

from typing import Optional

from ....core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.draft_box.draft_manage import (
    DraftAddRequest,
    DraftAddResponse,
    DraftBatchGetRequest,
    DraftBatchGetResponse,
    DraftCountResponse,
    DraftDeleteRequest,
    DraftSwitchParams,
    DraftSwitchResponse,
    DraftUpdateRequest,
    GetDraftRequest,
    GetDraftResponse,
    StatusResponse,
)
from .._base import OfficialAccountAPI


class DraftManageAPI(OfficialAccountAPI):
    """公众号草稿箱草稿管理接口."""

    @validate_request
    async def draft_add(self, articles: list[JSON]) -> DraftAddResponse:
        """接口英文名：draft_add.

        该接口用于将新建的图文或图片消息保存到草稿箱。

        Args:
            articles (list[JSON]): 图文素材集合。
                每个元素使用以下字段。

                - article_type（str）
                - title（str，标题，总长度不超过32个字）
                - author（str，作者，总长度不超过16个字）
                - digest（str，图文消息的摘要，总长度不超过120个字）
                - content（str）
                - content_source_url（str，图文消息的原文地址，大小不可超过1 kb，即点击“阅读原文”后的URL）
                - thumb_media_id（str）
                - need_open_comment（数值，是否打开评论，0不打开(默认)，1打开）
                - only_fans_can_comment（数值，是否粉丝才可评论，0所有人可评论(默认)，1粉丝才可评论）
                - image_info（对象，图片消息里的图片相关信息，图片数量最多为20张，首张图片即为封面图）
                - cover_info（对象，封面信息，图文消息（news）和图片消息（newspic）均适用）
                - product_info（对象，商品信息）

        Returns:
            DraftAddResponse: media_id 表示上传后的获取标志(不超过128字符)。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_add.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_add.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_add.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_add.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/draft/add",
            json=DraftAddRequest(articles=articles).to_payload(),
            result_processor=response_parser(DraftAddResponse),
        )

    @validate_request
    async def draft_batch_get(
        self,
        offset: int,
        count: int,
        *,
        no_content: Optional[int] = 0,
    ) -> DraftBatchGetResponse:
        """接口英文名：draft_batchget.

        该接口用于分页读取草稿箱中的草稿列表。

        Args:
            offset (int): 从全部素材的该偏移位置开始返回，0表示从第一个素材返回。
            count (int): 返回素材的数量，取值在1到20之间。
            no_content (Optional[int]): 1 表示不返回 content 字段，0 表示正常返回，默认为 0。

        Returns:
            DraftBatchGetResponse: 包含 total_count、item_count、item。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_batchget.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_batchget.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_batchget.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_batchget.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/draft/batchget",
            json=DraftBatchGetRequest(
                offset=offset, count=count, no_content=no_content
            ).to_payload(),
            result_processor=response_parser(DraftBatchGetResponse),
        )

    @validate_request
    async def draft_count(self) -> DraftCountResponse:
        """接口英文名：draft_count.

        该接口用于查询草稿箱中的草稿总数。

        Returns:
            DraftCountResponse: total_count 表示草稿的总数。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_count.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_count.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_count.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_count.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/draft/count",
            result_processor=response_parser(DraftCountResponse),
        )

    @validate_request
    async def draft_delete(self, media_id: str) -> StatusResponse:
        """接口英文名：draft_delete.

        该接口用于根据素材 ID 删除指定草稿。

        Args:
            media_id (str): 要删除的草稿的media_id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_delete.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_delete.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_delete.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_delete.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/draft/delete",
            json=DraftDeleteRequest(media_id=media_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(checkonly="check_only")
    @validate_request
    async def draft_switch(
        self, *, check_only: Optional[int] = None
    ) -> DraftSwitchResponse:
        """接口英文名：draft_switch.

        该接口用于查询或设置旧版草稿箱开关。

        Args:
            check_only (Optional[int]): 仅检查状态时传1。

        Returns:
            DraftSwitchResponse: 包含 is_open 的 DraftSwitchResponse 对象。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            已废弃。请直接使用草稿箱与发布接口。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_switch.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_switch.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_switch.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_switch.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/draft/switch",
            params=parse_query(DraftSwitchParams, {"checkonly": check_only}),
            result_processor=response_parser(DraftSwitchResponse),
        )

    @validate_request
    async def draft_update(
        self, media_id: str, index: int, articles: JSON
    ) -> StatusResponse:
        """接口英文名：draft_update.

        该接口用于修改指定草稿中的图文或图片消息。

        Args:
            media_id (str): 要修改的图文消息的id。
            index (int): 要更新的文章在图文消息中的位置（多图文消息时，此字段才有意义），第一篇为0。
            articles (JSON): 图文信息。

                - article_type（str）
                - title（str，标题）
                - author（str，作者）
                - digest（str，图文消息的摘要，仅有单图文消息才有摘要，多图文此处为空）
                - content（str）
                - content_source_url（str，图文消息的原文地址，即点击“阅读原文”后的URL）
                - thumb_media_id（str，图文消息的封面图片素材id（必须是永久MediaID））
                - need_open_comment（数值，是否打开评论，0不打开(默认)，1打开）
                - only_fans_can_comment（数值，是否粉丝才可评论，0所有人可评论(默认)，1粉丝才可评论）
                - image_info（对象，图片消息里的图片相关信息，图片数量最多为20张，首张图片即为封面图）
                - cover_info（对象，封面信息，图文消息（news）和图片消息（newspic）均适用）
                - product_info（对象，商品信息）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_update.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_update.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_update.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_update.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/draft/update",
            json=DraftUpdateRequest(
                media_id=media_id, index=index, articles=articles
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_draft(self, media_id: str) -> GetDraftResponse:
        """接口英文名：getDraft.

        该接口用于根据素材 ID 读取草稿内容。

        Args:
            media_id (str): 要获取的草稿的media_id。

        Returns:
            GetDraftResponse: news_item 表示图文素材列表。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_getdraft.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_getdraft.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_getdraft.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_getdraft.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/draft/get",
            json=GetDraftRequest(media_id=media_id).to_payload(),
            result_processor=response_parser(GetDraftResponse),
        )
