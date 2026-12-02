# Generated from src/pay/api/marketing/favor/coupon_stocks.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON, PayResource
from wechat_sdk.pay.models.marketing.favor.coupon_stocks import (
    CreateStockRequest,
    CreateStockResponse,
)


class CouponStocksAPI(PayResource):
    @validate_request
    async def create_stock(
        self,
        *,
        stock_name: str,
        comment: Optional[str] = None,
        belong_merchant: str,
        available_begin_time: str,
        available_end_time: str,
        stock_use_rule: JSON,
        pattern_info: Optional[JSON] = None,
        coupon_use_rule: JSON,
        no_cash: bool,
        stock_type: str,
        out_request_no: str,
        ext_info: Optional[str] = None,
    ) -> CreateStockResponse:
        """接口英文名：POST /v3/marketing/favor/coupon-stocks

        该接口用于创建代金券批次。

        :param stock_name: 批次名称，最多 9 个汉字或 20 个字母，须符合微信支付的命名规则。
        :type stock_name: str
        :param comment: 批次备注。
        :type comment: Optional[str]
        :param belong_merchant: 归属商户号。
        :type belong_merchant: str
        :param available_begin_time: 批次开始时间，采用 RFC 3339 格式。须在当前时间至未来 365 天内，批次有效期最长 90 天。
        :type available_begin_time: str
        :param available_end_time: 可用时间-结束时间。
        :type available_end_time: str
        :param stock_use_rule: 发放规则。

            - max_coupons（int，发放总上限）
            - max_amount（int，总预算）
            - max_amount_by_day（int，单天预算发放上限）
            - max_coupons_per_user（int，单个用户可领个数）
            - natural_person_limit（bool，是否开启自然人限制）
            - prevent_api_abuse（bool，是否开启防刷拦截）

        :type stock_use_rule: JSON
        :param pattern_info: 代金券详情页。

            - description（str，使用说明）
            - merchant_logo（str，商户logo）
            - merchant_name（str，品牌名称）
            - background_color（str，背景颜色）
            - coupon_image（str，券详情图片）
            - jump_target（str，卡包跳转目标）
            - mini_program_appid（str，小程序appid）
            - mini_program_path（str，小程序path）

        :type pattern_info: Optional[JSON]
        :param coupon_use_rule: 核销规则。

            - coupon_available_time（对象，券生效时间）
            - fixed_normal_coupon（对象，固定面额满减券使用规则）
            - goods_tag（list[str]，订单优惠标记）
            - trade_type（list[str]，指定支付模式）
            - combine_use（bool，是否可叠加其他优惠）
            - available_items（list[str]，可核销商品编码）
            - unavailable_items（list[str]，不参与优惠商品编码）
            - available_merchants（list[str]，可核销商户号）
            - limit_card（对象，指定银行卡BIN）

        :type coupon_use_rule: JSON
        :param no_cash: 传 True 使用免充值模式，由商户承担折扣；传 False 使用预充值的营销经费抵扣。
        :type no_cash: bool
        :param stock_type: 批次类型。
        :type stock_type: str
        :param out_request_no: 商户单据号。
        :type out_request_no: str
        :param ext_info: 扩展属性。
        :type ext_info: Optional[str]
        :returns: CreateStockResponse 对象，包含 stock_id、create_time。
        :rtype: CreateStockResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012534633.md
        """
        return await self._arequest(
            "POST",
            "/v3/marketing/favor/coupon-stocks",
            json=CreateStockRequest(
                stock_name=stock_name,
                comment=comment,
                belong_merchant=belong_merchant,
                available_begin_time=available_begin_time,
                available_end_time=available_end_time,
                stock_use_rule=stock_use_rule,
                pattern_info=pattern_info,
                coupon_use_rule=coupon_use_rule,
                no_cash=no_cash,
                stock_type=stock_type,
                out_request_no=out_request_no,
                ext_info=ext_info,
            ).to_payload(),
            result_processor=response_parser(CreateStockResponse),
        )
