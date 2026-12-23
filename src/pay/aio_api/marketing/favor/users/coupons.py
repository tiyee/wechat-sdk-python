# Generated from src/pay/api/marketing/favor/users/coupons.py by tools/generate_aio_api.py.
"""微信支付用户优惠券接口."""

from typing import Optional

from ......core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ......core.responses import response_parser
from ....._resource import PayResource, segment
from .....models.marketing.favor.users.coupons import (
    CreateCouponRequest,
    CreateCouponResponse,
    GetCouponParams,
    GetCouponResponse,
    GetCouponsParams,
    GetCouponsResponse,
)


class CouponsAPI(PayResource):
    """微信支付用户优惠券接口."""

    @renamed_keywords(
        openid="open_id",
        creator_mchid="creator_mch_id",
        available_mchid="available_mch_id",
    )
    @validate_request
    async def get_coupons(
        self,
        *,
        open_id: str,
        stock_id: Optional[str] = None,
        status: Optional[str] = None,
        business_type: Optional[str] = None,
        creator_mch_id: Optional[str] = None,
        available_mch_id: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> GetCouponsResponse:
        """接口英文名：GET /v3/marketing/favor/users/{openid}/coupons.

        该接口用于根据商户号查用户的券。

        Args:
            open_id (str): 用户标识。
            stock_id (Optional[str]): 批次号。
            status (Optional[str]): 券或消费金状态。
            business_type (Optional[str]): 业务类型。
            creator_mch_id (Optional[str]): 按制券商户筛选，返回未过期的用户券。与 available_mchid 二选一，同时填写时优先使用本字段。
            available_mch_id (Optional[str]): 按可用商户筛选，仅返回可使用的券。与 creator_mchid 二选一，同时填写时优先按制券商户查询。
            offset (Optional[int]): 分页页码。
            limit (Optional[int]): 分页大小。

        Returns:
            GetCouponsResponse: 包含 data、total_count、limit、offset。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012534690.md
        """
        return await self._arequest(
            "GET",
            f"/v3/marketing/favor/users/{segment(open_id)}/coupons",
            params=parse_query(
                GetCouponsParams,
                {
                    "appid": self.client._require_credential("app_id"),
                    "stock_id": stock_id,
                    "status": status,
                    "business_type": business_type,
                    "creator_mchid": creator_mch_id,
                    "available_mchid": available_mch_id,
                    "offset": offset,
                    "limit": limit,
                },
            ),
            result_processor=response_parser(GetCouponsResponse),
        )

    @renamed_keywords(openid="open_id", stock_creator_mchid="stock_creator_mch_id")
    @validate_request
    async def create_coupon(
        self,
        *,
        open_id: str,
        stock_id: str,
        out_request_no: str,
        stock_creator_mch_id: str,
        coupon_value: Optional[int] = None,
        coupon_minimum: Optional[int] = None,
    ) -> CreateCouponResponse:
        """接口英文名：POST /v3/marketing/favor/users/{openid}/coupons.

        该接口用于发放指定批次的代金券。

        Args:
            open_id (str): 用户openid。
            stock_id (str): 批次id。
            out_request_no (str): 商户单据号。
            stock_creator_mch_id (str): 创建批次的商户号。
            coupon_value (Optional[int]): 指定面额发券，面额，单位为分。
            coupon_minimum (Optional[int]): 指定面额发券，券门槛，单位为分。

        Returns:
            CreateCouponResponse: coupon_id 表示代金券id。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012463767.md
        """
        return await self._arequest(
            "POST",
            f"/v3/marketing/favor/users/{segment(open_id)}/coupons",
            json=CreateCouponRequest(
                stock_id=stock_id,
                out_request_no=out_request_no,
                appid=self.client._require_credential("app_id"),
                stock_creator_mchid=stock_creator_mch_id,
                coupon_value=coupon_value,
                coupon_minimum=coupon_minimum,
            ).to_payload(),
            result_processor=response_parser(CreateCouponResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_coupon(
        self,
        *,
        open_id: str,
        coupon_id: str,
    ) -> GetCouponResponse:
        """接口英文名：GET /v3/marketing/favor/users/{openid}/coupons/{coupon_id}.

        该接口用于查询代金券详情。

        Args:
            open_id (str): 用户openid。
            coupon_id (str): 代金券或消费金id。

        Returns:
            GetCouponResponse: 包含 stock_creator_mch_id、stock_id、coupon_id、cut_to_message 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012486942.md
        """
        return await self._arequest(
            "GET",
            f"/v3/marketing/favor/users/{segment(open_id)}/coupons/{segment(coupon_id)}",
            params=parse_query(
                GetCouponParams, {"appid": self.client._require_credential("app_id")}
            ),
            result_processor=response_parser(GetCouponResponse),
        )
