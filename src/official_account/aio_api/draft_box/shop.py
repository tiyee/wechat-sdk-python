# Generated from src/official_account/api/draft_box/shop.py by tools/generate_aio_api.py.
"""公众号文章商品卡片接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.draft_box.shop import (
    EcsGetProductCardInfoRequest,
    EcsGetProductCardInfoResponse,
)
from .._base import OfficialAccountAPI


class ShopAPI(OfficialAccountAPI):
    """公众号文章商品卡片接口."""

    @validate_request
    async def ecs_get_product_card_info(
        self, product_id: str, article_type: str, card_type: int
    ) -> EcsGetProductCardInfoResponse:
        """接口英文名：ecsgetproductcardinfo.

        该接口用于获取在文章中插入商品卡片所需的 DOM 结构。

        Args:
            product_id (str): 商品id。
            article_type (str): 文章类型，当前支持：图片消息(newspic)、图文消息(news)。
            card_type (int): 卡片类型，当前支持：大卡(0)、小卡(1)、文字链接(2)、条卡(3)。

        Returns:
            EcsGetProductCardInfoResponse: 包含 product_key、dom。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/draftbox/shop/api_ecsgetproductcardinfo.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/draftbox/shop/api_ecsgetproductcardinfo.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/draftbox/shop/api_ecsgetproductcardinfo.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/draftbox/shop/api_ecsgetproductcardinfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/service/product/getcardinfo",
            json=EcsGetProductCardInfoRequest(
                product_id=product_id, article_type=article_type, card_type=card_type
            ).to_payload(),
            result_processor=response_parser(EcsGetProductCardInfoResponse),
        )
