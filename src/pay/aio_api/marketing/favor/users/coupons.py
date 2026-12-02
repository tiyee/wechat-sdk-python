# Generated from src/pay/api/marketing/favor/users/coupons.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay.models.marketing.favor.users.coupons import (
    CreateCouponRequest,
    CreateCouponResponse,
    GetCouponParams,
    GetCouponResponse,
    GetCouponsParams,
    GetCouponsResponse,
)


class CouponsAPI(PayResource):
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
        """接口英文名：GET /v3/marketing/favor/users/{openid}/coupons

        该接口用于根据商户号查用户的券。

        :param open_id: 用户标识。
        :type open_id: str
        :param stock_id: 批次号。
        :type stock_id: Optional[str]
        :param status: 券或消费金状态。
        :type status: Optional[str]
        :param business_type: 业务类型。
        :type business_type: Optional[str]
        :param creator_mch_id: 按制券商户筛选，返回未过期的用户券。与 available_mchid 二选一，同时填写时优先使用本字段。
        :type creator_mch_id: Optional[str]
        :param available_mch_id: 按可用商户筛选，仅返回可使用的券。与 creator_mchid 二选一，同时填写时优先按制券商户查询。
        :type available_mch_id: Optional[str]
        :param offset: 分页页码。
        :type offset: Optional[int]
        :param limit: 分页大小。
        :type limit: Optional[int]
        :returns: GetCouponsResponse 对象，包含 data、total_count、limit、offset。
        :rtype: GetCouponsResponse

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
        """接口英文名：POST /v3/marketing/favor/users/{openid}/coupons

        该接口用于发放指定批次的代金券。

        :param open_id: 用户openid。
        :type open_id: str
        :param stock_id: 批次id。
        :type stock_id: str
        :param out_request_no: 商户单据号。
        :type out_request_no: str
        :param stock_creator_mch_id: 创建批次的商户号。
        :type stock_creator_mch_id: str
        :param coupon_value: 指定面额发券，面额，单位为分。
        :type coupon_value: Optional[int]
        :param coupon_minimum: 指定面额发券，券门槛，单位为分。
        :type coupon_minimum: Optional[int]
        :returns: CreateCouponResponse 对象中的 coupon_id 表示代金券id。
        :rtype: CreateCouponResponse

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
        """接口英文名：GET /v3/marketing/favor/users/{openid}/coupons/{coupon_id}

        该接口用于查询代金券详情。

        :param open_id: 用户openid。
        :type open_id: str
        :param coupon_id: 代金券或消费金id。
        :type coupon_id: str
        :returns: GetCouponResponse 对象，包含 stock_creator_mch_id、stock_id、coupon_id、cut_to_message 等字段。
        :rtype: GetCouponResponse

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
