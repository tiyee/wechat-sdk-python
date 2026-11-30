from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.category_rule import (
    GetCategoryProductRuleRequest,
    GetCategoryProductRuleResponse,
    GetCategoryRuleParams,
    GetCategoryRuleRequest,
    GetCategoryRuleResponse,
    GetDeliveryMethodCategoryRuleParams,
    GetDeliveryMethodCategoryRuleRequest,
    GetDeliveryMethodCategoryRuleResponse,
)


class CategoryRuleAPI(StoreAPI):
    @validate_request
    def get_category_rule(
        self, *, category_id: int
    ) -> AccountResponse[GetCategoryRuleResponse]:
        """接口英文名：get_category_rule

        该接口用于获取保证金类目规则。

        :param category_id: 类目id。
        :type category_id: int
        :returns: GetCategoryRuleResponse 对象中的 deposit 表示保证金，单位：分。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCategoryRuleResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_get_category_rule.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/getcategoryrule",
            params=parse_query(GetCategoryRuleParams, {"rule_id": 1}),
            json=GetCategoryRuleRequest(category_id=category_id).to_payload(),
            result_processor=account_response_parser(GetCategoryRuleResponse),
        )

    @validate_request
    def get_delivery_method_category_rule(
        self, *, category_id: int
    ) -> AccountResponse[GetDeliveryMethodCategoryRuleResponse]:
        """接口英文名：get_delivery_method_category_rule

        该接口用于获取发货方式类目规则。

        :param category_id: 类目id。
        :type category_id: int
        :returns: GetDeliveryMethodCategoryRuleResponse 对象。list 属性可为 GetDeliveryMethodCategoryRuleList 对象或其列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 deliver_type（发货方式）、acct_type（支持的账号类型）。
        :rtype: AccountResponse[GetDeliveryMethodCategoryRuleResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_get_delivery_method_category_rule.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/getcategoryrule",
            params=parse_query(GetDeliveryMethodCategoryRuleParams, {"rule_id": 2}),
            json=GetDeliveryMethodCategoryRuleRequest(
                category_id=category_id
            ).to_payload(),
            result_processor=account_response_parser(
                GetDeliveryMethodCategoryRuleResponse
            ),
        )

    @validate_request
    def getcategoryproductrule(
        self, *, cat_id: int, release_mode: int, brand_id: Optional[int] = None
    ) -> AccountResponse[GetCategoryProductRuleResponse]:
        """接口英文名：getcategoryproductrule

        该接口用于获取类目下商品发布规则。

        :param cat_id: 类目ID。
        :type cat_id: int
        :param release_mode: 发布模式。0: 普通模式；1: 极简模式。
        :type release_mode: int
        :param brand_id: 品牌ID。
        :type brand_id: Optional[int]
        :returns: GetCategoryProductRuleResponse 对象，包含 info、product_attr_list、sale_attr_list、product_qua_list 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCategoryProductRuleResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_getcategoryproductrule.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/getcategoryproductrule",
            json=GetCategoryProductRuleRequest(
                cat_id=cat_id, release_mode=release_mode, brand_id=brand_id
            ).to_payload(),
            result_processor=account_response_parser(GetCategoryProductRuleResponse),
        )
