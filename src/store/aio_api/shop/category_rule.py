# Generated from src/store/api/shop/category_rule.py by tools/generate_aio_api.py.
"""微信小店类目规则接口."""

from typing import Optional

from ....core.request import parse_query, validate_request
from ....core.responses import response_parser
from ...models.shop.category_rule import (
    GetCategoryProductRuleRequest,
    GetCategoryProductRuleResponse,
    GetCategoryRuleParams,
    GetCategoryRuleRequest,
    GetCategoryRuleResponse,
    GetDeliveryMethodCategoryRuleParams,
    GetDeliveryMethodCategoryRuleRequest,
    GetDeliveryMethodCategoryRuleResponse,
)
from .._api import StoreAPI


class CategoryRuleAPI(StoreAPI):
    """微信小店类目规则接口."""

    @validate_request
    async def get_category_rule(self, *, category_id: int) -> GetCategoryRuleResponse:
        """接口英文名：get_category_rule.

        该接口用于获取保证金类目规则。

        Args:
            category_id (int): 类目id。

        Returns:
            GetCategoryRuleResponse: deposit 表示保证金，单位：分。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_get_category_rule.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/category/getcategoryrule",
            params=parse_query(GetCategoryRuleParams, {"rule_id": 1}),
            json=GetCategoryRuleRequest(category_id=category_id).to_payload(),
            result_processor=response_parser(GetCategoryRuleResponse),
        )

    @validate_request
    async def get_delivery_method_category_rule(
        self, *, category_id: int
    ) -> GetDeliveryMethodCategoryRuleResponse:
        """接口英文名：get_delivery_method_category_rule.

        该接口用于获取发货方式类目规则。

        Args:
            category_id (int): 类目id。

        Returns:
            GetDeliveryMethodCategoryRuleResponse: list 属性可为 GetDeliveryMethodCategoryRuleList 对象或其列表，缺省为 None。
                每项可读取 deliver_type（发货方式）、acct_type（支持的账号类型）。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_get_delivery_method_category_rule.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/category/getcategoryrule",
            params=parse_query(GetDeliveryMethodCategoryRuleParams, {"rule_id": 2}),
            json=GetDeliveryMethodCategoryRuleRequest(
                category_id=category_id
            ).to_payload(),
            result_processor=response_parser(GetDeliveryMethodCategoryRuleResponse),
        )

    @validate_request
    async def get_category_product_rule(
        self, *, cat_id: int, release_mode: int, brand_id: Optional[int] = None
    ) -> GetCategoryProductRuleResponse:
        """接口英文名：getcategoryproductrule.

        该接口用于获取类目下商品发布规则。

        Args:
            cat_id (int): 类目ID。
            release_mode (int): 发布模式。0: 普通模式；1: 极简模式。
            brand_id (Optional[int]): 品牌ID。

        Returns:
            GetCategoryProductRuleResponse: 包含 info、product_attr_list、sale_attr_list、product_qua_list 等字段。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_getcategoryproductrule.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/category/getcategoryproductrule",
            json=GetCategoryProductRuleRequest(
                cat_id=cat_id, release_mode=release_mode, brand_id=brand_id
            ).to_payload(),
            result_processor=response_parser(GetCategoryProductRuleResponse),
        )
