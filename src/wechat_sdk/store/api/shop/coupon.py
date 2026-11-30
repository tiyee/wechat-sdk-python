from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.coupon import (
    CreateCouponRequest,
    CreateCouponResponse,
    GetCouponListRequest,
    GetCouponListResponse,
    GetCouponRequest,
    GetCouponResponse,
    GetUserCouponListRequest,
    GetUserCouponListResponse,
    GetUserCouponRequest,
    GetUserCouponResponse,
    StatusResponse,
    UpdateCouponRequest,
    UpdateCouponResponse,
    UpdatecouponstatusRequest,
)


class CouponAPI(StoreAPI):
    @validate_request
    def createcoupon(
        self,
        *,
        type: int,
        name: str,
        promote_info: JSON,
        receive_info: JSON,
        discount_info: Optional[JSON] = None,
        valid_info: Optional[JSON] = None,
        ext_info: Optional[JSON] = None,
        auto_valid_info: Optional[JSON] = None,
    ) -> AccountResponse[CreateCouponResponse]:
        """接口英文名：createcoupon

        该接口用于创建优惠券。

        :param type: 优惠券类型。
        :type type: int
        :param name: 优惠券名称，最长 10 个中文字符。
        :type name: str
        :param promote_info: 推广信息。

            - promote_type（数值，推广类型）

        :type promote_info: JSON
        :param receive_info: 领取信息。

            - start_time（数值，优惠券领用开始时间（秒级时间戳））
            - end_time（数值，优惠券领用结束时间（秒级时间戳））
            - limit_num_one_person（数值，单人限领张数）
            - total_num（数值，优惠券领用总数）

        :type receive_info: JSON
        :param discount_info: 优惠信息。

            - discount_condition（对象，优惠门槛）
            - discount_num（数值）
            - discount_fee（数值）

        :type discount_info: Optional[JSON]
        :param valid_info: 有效期信息。

            - valid_type（数值，有效期类型）
            - valid_day_num（数值，优惠券有效期天数，valid_type=2 时必填）
            - start_time（数值，优惠券有效期开始时间（秒级时间戳），valid_type=1 时必填）
            - end_time（数值，优惠券有效期结束时间（秒级时间戳），valid_type=1 时必填）

        :type valid_info: Optional[JSON]
        :param ext_info: 扩展信息。

            - jump_product_id（数值，商品折扣券领取后跳转的商品 id）
            - notes（str，备注信息）

        :type ext_info: Optional[JSON]
        :param auto_valid_info: 自动生效信息。

            - auto_valid_type（数值，自动生效类型）

        :type auto_valid_info: Optional[JSON]
        :returns: CreateCouponResponse 对象，业务结果位于 data，其中的字段有 coupon_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreateCouponResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_createcoupon.md
        """
        return self._request(
            "POST",
            "/channels/ec/coupon/create",
            json=CreateCouponRequest(
                type=type,
                name=name,
                promote_info=promote_info,
                discount_info=discount_info,
                receive_info=receive_info,
                valid_info=valid_info,
                ext_info=ext_info,
                auto_valid_info=auto_valid_info,
            ).to_payload(),
            result_processor=account_response_parser(CreateCouponResponse),
        )

    @validate_request
    def getcoupon(self, *, coupon_id: str) -> AccountResponse[GetCouponResponse]:
        """接口英文名：getcoupon

        该接口用于获取优惠券详情。

        :param coupon_id: 优惠券 ID。
        :type coupon_id: str
        :returns: GetCouponResponse 对象中的 coupon 表示优惠券信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCouponResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getcoupon.md
        """
        return self._request(
            "POST",
            "/channels/ec/coupon/get",
            json=GetCouponRequest(coupon_id=coupon_id).to_payload(),
            result_processor=account_response_parser(GetCouponResponse),
        )

    @validate_request
    def getcouponlist(
        self, *, status: int, page: int, page_size: int, page_ctx: Optional[str] = None
    ) -> AccountResponse[GetCouponListResponse]:
        """接口英文名：getcouponlist

        该接口用于获取优惠券ID列表。

        :param status: 优惠券状态。
        :type status: int
        :param page: 页码（最小填 1）。
        :type page: int
        :param page_size: 每页数量（不超过 200）。
        :type page_size: int
        :param page_ctx: 翻页上下文，第一次请求填空，后续请求填上次返回值。
        :type page_ctx: Optional[str]
        :returns: GetCouponListResponse 对象，包含 coupons、total_num、page_ctx。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCouponListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getcouponlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/coupon/get_list",
            json=GetCouponListRequest(
                status=status, page=page, page_size=page_size, page_ctx=page_ctx
            ).to_payload(),
            result_processor=account_response_parser(GetCouponListResponse),
        )

    @validate_request
    def getusercoupon(
        self, *, user_coupon_id: str, openid: str
    ) -> AccountResponse[GetUserCouponResponse]:
        """接口英文名：getusercoupon

        该接口用于获取用户优惠券详情。

        :param user_coupon_id: 用户优惠券 ID。
        :type user_coupon_id: str
        :param openid: 用户 openid。
        :type openid: str
        :returns: GetUserCouponResponse 对象，包含 openid、unionid、user_coupon。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetUserCouponResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getusercoupon.md
        """
        return self._request(
            "POST",
            "/channels/ec/coupon/get_user_coupon",
            json=GetUserCouponRequest(
                user_coupon_id=user_coupon_id, openid=openid
            ).to_payload(),
            result_processor=account_response_parser(GetUserCouponResponse),
        )

    @validate_request
    def getusercouponlist(
        self,
        *,
        openid: str,
        page: int,
        page_size: int,
        status: Optional[int] = None,
        page_ctx: Optional[str] = None,
    ) -> AccountResponse[GetUserCouponListResponse]:
        """接口英文名：getusercouponlist

        该接口用于获取用户优惠券ID列表。

        :param openid: 用户 openid。
        :type openid: str
        :param page: 页码。
        :type page: int
        :param page_size: 每页数量。
        :type page_size: int
        :param status: 优惠券状态，不填时获取所有状态。
        :type status: Optional[int]
        :param page_ctx: 翻页上下文，第一次请求填空，后续请求填上次返回值。
        :type page_ctx: Optional[str]
        :returns: GetUserCouponListResponse 对象，包含 user_coupon_list、page_ctx。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetUserCouponListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getusercouponlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/coupon/get_user_coupon_list",
            json=GetUserCouponListRequest(
                openid=openid,
                status=status,
                page=page,
                page_size=page_size,
                page_ctx=page_ctx,
            ).to_payload(),
            result_processor=account_response_parser(GetUserCouponListResponse),
        )

    @validate_request
    def updatecoupon(
        self,
        *,
        coupon_id: str,
        type: int,
        name: str,
        promote_info: JSON,
        receive_info: JSON,
        valid_info: JSON,
        discount_info: Optional[JSON] = None,
        ext_info: Optional[JSON] = None,
    ) -> AccountResponse[UpdateCouponResponse]:
        """接口英文名：updatecoupon

        该接口用于更新优惠券内容。

        :param coupon_id: 优惠券 ID。
        :type coupon_id: str
        :param type: 优惠券类型。
        :type type: int
        :param name: 优惠券名称，最长 10 个中文字符。
        :type name: str
        :param promote_info: 推广信息。

            - promote_type（数值，推广类型）

        :type promote_info: JSON
        :param receive_info: 领取信息。

            - start_time（数值，领用开始时间（秒级时间戳））
            - end_time（数值，领用结束时间（秒级时间戳））
            - limit_num_one_person（数值，单人限领张数）
            - total_num（数值，领用总数）

        :type receive_info: JSON
        :param valid_info: 有效期信息。

            - valid_type（数值，有效期类型）
            - valid_day_num（数值，有效期天数，valid_type=2 时必填）
            - start_time（数值，有效期开始时间（秒级时间戳），valid_type=1 时必填）
            - end_time（数值，有效期结束时间（秒级时间戳），valid_type=1 时必填）

        :type valid_info: JSON
        :param discount_info: 优惠信息。

            - discount_condition（对象，优惠门槛）
            - discount_num（数值）
            - discount_fee（数值）

        :type discount_info: Optional[JSON]
        :param ext_info: 扩展信息。

            - jump_product_id（str，商品折扣券领取后跳转的商品 id）
            - notes（str，备注信息）

        :type ext_info: Optional[JSON]
        :returns: UpdateCouponResponse 对象，业务结果位于 data，其中的字段有 coupon_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UpdateCouponResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_updatecoupon.md
        """
        return self._request(
            "POST",
            "/channels/ec/coupon/update",
            json=UpdateCouponRequest(
                coupon_id=coupon_id,
                type=type,
                name=name,
                promote_info=promote_info,
                discount_info=discount_info,
                receive_info=receive_info,
                valid_info=valid_info,
                ext_info=ext_info,
            ).to_payload(),
            result_processor=account_response_parser(UpdateCouponResponse),
        )

    @validate_request
    def updatecouponstatus(self, *, coupon_id: str, status: int) -> StatusResponse:
        """接口英文名：updatecouponstatus

        该接口用于更新优惠券状态。

        :param coupon_id: 优惠券 ID。
        :type coupon_id: str
        :param status: 目标状态。2=生效，4=作废，5=删除。
        :type status: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_updatecouponstatus.md
        """
        return self._request(
            "POST",
            "/channels/ec/coupon/update_status",
            json=UpdatecouponstatusRequest(
                coupon_id=coupon_id, status=status
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
