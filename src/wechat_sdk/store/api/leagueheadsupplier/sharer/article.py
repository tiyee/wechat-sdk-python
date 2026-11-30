from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.leagueheadsupplier.sharer.article import (
    GetShopmparticlelistRequest,
    GetShopmparticlelistResponse,
    GetTalentBizArticleListRequest,
    GetTalentBizArticleListResponse,
)


class ArticleAPI(StoreAPI):
    @validate_request
    def getshopmparticlelist(
        self,
        *,
        page_size: int,
        shop_appid: str,
        promoter_id: str,
        promoter_type: int,
        sharer_appid: str,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetShopmparticlelistResponse]:
        """接口英文名：getshopmparticlelist

        该接口用于获取小店关联账号的文章列表。

        :param page_size: 一页获取多少个数据，最大 10。
        :type page_size: int
        :param shop_appid: 小店的 appid。
        :type shop_appid: str
        :param promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        :type promoter_id: str
        :param promoter_type: 关联账号类型【需要是公众号或服务号】。
        :type promoter_type: int
        :param sharer_appid: 推客appid【为了生成某个推客推广的 link】。
        :type sharer_appid: str
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetShopmparticlelistResponse 对象，包含 next_key、has_more、article_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShopmparticlelistResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/article/api_getshopmparticlelist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_shop_mp_article_list",
            json=GetShopmparticlelistRequest(
                next_key=next_key,
                page_size=page_size,
                shop_appid=shop_appid,
                promoter_id=promoter_id,
                promoter_type=promoter_type,
                sharer_appid=sharer_appid,
            ).to_payload(),
            result_processor=account_response_parser(GetShopmparticlelistResponse),
        )

    @validate_request
    def gettalentbizarticlelist(
        self,
        *,
        talent_appid: str,
        page_size: int,
        next_key: Optional[str] = None,
        sharer_appid: Optional[str] = None,
        biz_appid: Optional[str] = None,
    ) -> AccountResponse[GetTalentBizArticleListResponse]:
        """接口英文名：gettalentbizarticlelist

        该接口用于获取某个带货者可推广文章列表。

        :param talent_appid: 带货者 appid。
        :type talent_appid: str
        :param page_size: 一页获取多少个数据，最大 10。
        :type page_size: int
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :param sharer_appid: 推客appid【为了生成某个推客推广的 link】。
        :type sharer_appid: Optional[str]
        :param biz_appid: 公众号 appid。
        :type biz_appid: Optional[str]
        :returns: GetTalentBizArticleListResponse 对象，包含 next_key、has_more、article_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetTalentBizArticleListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/article/api_gettalentbizarticlelist.md
        """
        return self._request(
            "POST",
            "/channels/ec/promoter/get_talent_biz_article_list",
            json=GetTalentBizArticleListRequest(
                talent_appid=talent_appid,
                next_key=next_key,
                page_size=page_size,
                sharer_appid=sharer_appid,
                biz_appid=biz_appid,
            ).to_payload(),
            result_processor=account_response_parser(GetTalentBizArticleListResponse),
        )
