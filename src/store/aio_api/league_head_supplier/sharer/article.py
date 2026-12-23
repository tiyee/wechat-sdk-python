# Generated from src/store/api/league_head_supplier/sharer/article.py by tools/generate_aio_api.py.
"""微信小店分享员文章接口."""

from typing import Optional

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.league_head_supplier.sharer.article import (
    GetShopMpArticleListRequest,
    GetShopMpArticleListResponse,
    GetTalentBizArticleListRequest,
    GetTalentBizArticleListResponse,
)
from ..._api import StoreAPI


class ArticleAPI(StoreAPI):
    """微信小店分享员文章接口."""

    @renamed_keywords(shop_appid="shop_app_id", sharer_appid="sharer_app_id")
    @validate_request
    async def get_shop_mp_article_list(
        self,
        *,
        page_size: int,
        shop_app_id: str,
        promoter_id: str,
        promoter_type: int,
        sharer_app_id: str,
        next_key: Optional[str] = None,
    ) -> GetShopMpArticleListResponse:
        """接口英文名：getshopmparticlelist.

        该接口用于获取小店关联账号的文章列表。

        Args:
            page_size (int): 一页获取多少个数据，最大 10。
            shop_app_id (str): 小店的 appid。
            promoter_id (str): 关联账号的id，可从获取合作小店的关联账号列表中获取。
            promoter_type (int): 关联账号类型【需要是公众号或服务号】。
            sharer_app_id (str): 推客appid【为了生成某个推客推广的 link】。
            next_key (Optional[str]): 分页参数，第一页为空，后面返回前面一页返回的数据。

        Returns:
            GetShopMpArticleListResponse: 包含 next_key、has_more、article_list。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/article/api_getshopmparticlelist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_shop_mp_article_list",
            json=GetShopMpArticleListRequest(
                next_key=next_key,
                page_size=page_size,
                shop_appid=shop_app_id,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
                sharer_appid=sharer_app_id,
            ).to_payload(),
            result_processor=response_parser(GetShopMpArticleListResponse),
        )

    @renamed_keywords(
        talent_appid="talent_app_id",
        sharer_appid="sharer_app_id",
        biz_appid="biz_app_id",
    )
    @validate_request
    async def get_talent_biz_article_list(
        self,
        *,
        talent_app_id: str,
        page_size: int,
        next_key: Optional[str] = None,
        sharer_app_id: Optional[str] = None,
        biz_app_id: Optional[str] = None,
    ) -> GetTalentBizArticleListResponse:
        """接口英文名：gettalentbizarticlelist.

        该接口用于获取某个带货者可推广文章列表。

        Args:
            talent_app_id (str): 带货者 appid。
            page_size (int): 一页获取多少个数据，最大 10。
            next_key (Optional[str]): 分页参数，第一页为空，后面返回前面一页返回的数据。
            sharer_app_id (Optional[str]): 推客appid【为了生成某个推客推广的 link】。
            biz_app_id (Optional[str]): 公众号 appid。

        Returns:
            GetTalentBizArticleListResponse: 包含 next_key、has_more、article_list。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/article/api_gettalentbizarticlelist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/promoter/get_talent_biz_article_list",
            json=GetTalentBizArticleListRequest(
                talent_appid=talent_app_id,
                next_key=next_key,
                page_size=page_size,
                sharer_appid=sharer_app_id,
                biz_appid=biz_app_id,
            ).to_payload(),
            result_processor=response_parser(GetTalentBizArticleListResponse),
        )
