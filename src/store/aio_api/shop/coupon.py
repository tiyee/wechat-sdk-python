# Generated from src/store/api/shop/coupon.py by tools/generate_aio_api.py.
"""微信小店优惠券接口."""

from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.shop.coupon import (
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
    UpdateCouponStatusRequest,
)
from .._api import StoreAPI


class CouponAPI(StoreAPI):
    """微信小店优惠券接口."""

    @renamed_keywords(type="coupon_type")
    @validate_request
    async def create_coupon(
        self,
        *,
        coupon_type: int,
        name: str,
        promote_info: JSON,
        receive_info: JSON,
        discount_info: Optional[JSON] = None,
        valid_info: Optional[JSON] = None,
        ext_info: Optional[JSON] = None,
        auto_valid_info: Optional[JSON] = None,
    ) -> CreateCouponResponse:
        """接口英文名：createcoupon.

        该接口用于创建优惠券。

        Args:
            coupon_type (int): 优惠券类型。
            name (str): 优惠券名称，最长 10 个中文字符。
            promote_info (JSON): 推广信息。

                - promote_type（数值，推广类型）
            receive_info (JSON): 领取信息。

                - start_time（数值，优惠券领用开始时间（秒级时间戳））
                - end_time（数值，优惠券领用结束时间（秒级时间戳））
                - limit_num_one_person（数值，单人限领张数）
                - total_num（数值，优惠券领用总数）
            discount_info (Optional[JSON]): 优惠信息。

                - discount_condition（对象，优惠门槛）
                - discount_num（数值）
                - discount_fee（数值）
            valid_info (Optional[JSON]): 有效期信息。

                - valid_type（数值，有效期类型）
                - valid_day_num（数值，优惠券有效期天数，valid_type=2 时必填）
                - start_time（数值，优惠券有效期开始时间（秒级时间戳），valid_type=1 时必填）
                - end_time（数值，优惠券有效期结束时间（秒级时间戳），valid_type=1 时必填）
            ext_info (Optional[JSON]): 扩展信息。

                - jump_product_id（数值，商品折扣券领取后跳转的商品 id）
                - notes（str，备注信息）
            auto_valid_info (Optional[JSON]): 自动生效信息。

                - auto_valid_type（数值，自动生效类型）

        Returns:
            CreateCouponResponse: 业务结果位于 data，其中的字段有 coupon_id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_createcoupon.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/coupon/create",
            json=CreateCouponRequest(
                type=coupon_type,
                name=name,
                promote_info=promote_info,
                discount_info=discount_info,
                receive_info=receive_info,
                valid_info=valid_info,
                ext_info=ext_info,
                auto_valid_info=auto_valid_info,
            ).to_payload(),
            result_processor=response_parser(CreateCouponResponse),
        )

    @validate_request
    async def get_coupon(self, *, coupon_id: str) -> GetCouponResponse:
        """接口英文名：getcoupon.

        该接口用于获取优惠券详情。

        Args:
            coupon_id (str): 优惠券 ID。

        Returns:
            GetCouponResponse: coupon 表示优惠券信息。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getcoupon.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/coupon/get",
            json=GetCouponRequest(coupon_id=coupon_id).to_payload(),
            result_processor=response_parser(GetCouponResponse),
        )

    @validate_request
    async def get_coupon_list(
        self, *, status: int, page: int, page_size: int, page_ctx: Optional[str] = None
    ) -> GetCouponListResponse:
        """接口英文名：getcouponlist.

        该接口用于获取优惠券ID列表。

        Args:
            status (int): 优惠券状态。
            page (int): 页码（最小填 1）。
            page_size (int): 每页数量（不超过 200）。
            page_ctx (Optional[str]): 翻页上下文，第一次请求填空，后续请求填上次返回值。

        Returns:
            GetCouponListResponse: 包含 coupons、total_num、page_ctx。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getcouponlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/coupon/get_list",
            json=GetCouponListRequest(
                status=status, page=page, page_size=page_size, page_ctx=page_ctx
            ).to_payload(),
            result_processor=response_parser(GetCouponListResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_user_coupon(
        self, *, user_coupon_id: str, open_id: str
    ) -> GetUserCouponResponse:
        """接口英文名：getusercoupon.

        该接口用于获取用户优惠券详情。

        Args:
            user_coupon_id (str): 用户优惠券 ID。
            open_id (str): 用户 openid。

        Returns:
            GetUserCouponResponse: 包含 open_id、union_id、user_coupon。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getusercoupon.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/coupon/get_user_coupon",
            json=GetUserCouponRequest(
                user_coupon_id=user_coupon_id, openid=open_id
            ).to_payload(),
            result_processor=response_parser(GetUserCouponResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_user_coupon_list(
        self,
        *,
        open_id: str,
        page: int,
        page_size: int,
        status: Optional[int] = None,
        page_ctx: Optional[str] = None,
    ) -> GetUserCouponListResponse:
        """接口英文名：getusercouponlist.

        该接口用于获取用户优惠券ID列表。

        Args:
            open_id (str): 用户 openid。
            page (int): 页码。
            page_size (int): 每页数量。
            status (Optional[int]): 优惠券状态，不填时获取所有状态。
            page_ctx (Optional[str]): 翻页上下文，第一次请求填空，后续请求填上次返回值。

        Returns:
            GetUserCouponListResponse: 包含 user_coupon_list、page_ctx。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getusercouponlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/coupon/get_user_coupon_list",
            json=GetUserCouponListRequest(
                openid=open_id,
                status=status,
                page=page,
                page_size=page_size,
                page_ctx=page_ctx,
            ).to_payload(),
            result_processor=response_parser(GetUserCouponListResponse),
        )

    @renamed_keywords(type="coupon_type")
    @validate_request
    async def update_coupon(
        self,
        *,
        coupon_id: str,
        coupon_type: int,
        name: str,
        promote_info: JSON,
        receive_info: JSON,
        valid_info: JSON,
        discount_info: Optional[JSON] = None,
        ext_info: Optional[JSON] = None,
    ) -> UpdateCouponResponse:
        """接口英文名：updatecoupon.

        该接口用于更新优惠券内容。

        Args:
            coupon_id (str): 优惠券 ID。
            coupon_type (int): 优惠券类型。
            name (str): 优惠券名称，最长 10 个中文字符。
            promote_info (JSON): 推广信息。

                - promote_type（数值，推广类型）
            receive_info (JSON): 领取信息。

                - start_time（数值，领用开始时间（秒级时间戳））
                - end_time（数值，领用结束时间（秒级时间戳））
                - limit_num_one_person（数值，单人限领张数）
                - total_num（数值，领用总数）
            valid_info (JSON): 有效期信息。

                - valid_type（数值，有效期类型）
                - valid_day_num（数值，有效期天数，valid_type=2 时必填）
                - start_time（数值，有效期开始时间（秒级时间戳），valid_type=1 时必填）
                - end_time（数值，有效期结束时间（秒级时间戳），valid_type=1 时必填）
            discount_info (Optional[JSON]): 优惠信息。

                - discount_condition（对象，优惠门槛）
                - discount_num（数值）
                - discount_fee（数值）
            ext_info (Optional[JSON]): 扩展信息。

                - jump_product_id（str，商品折扣券领取后跳转的商品 id）
                - notes（str，备注信息）

        Returns:
            UpdateCouponResponse: 业务结果位于 data，其中的字段有 coupon_id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_updatecoupon.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/coupon/update",
            json=UpdateCouponRequest(
                coupon_id=coupon_id,
                type=coupon_type,
                name=name,
                promote_info=promote_info,
                discount_info=discount_info,
                receive_info=receive_info,
                valid_info=valid_info,
                ext_info=ext_info,
            ).to_payload(),
            result_processor=response_parser(UpdateCouponResponse),
        )

    @validate_request
    async def update_coupon_status(
        self, *, coupon_id: str, status: int
    ) -> StatusResponse:
        """接口英文名：updatecouponstatus.

        该接口用于更新优惠券状态。

        Args:
            coupon_id (str): 优惠券 ID。
            status (int): 目标状态。2=生效，4=作废，5=删除。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_updatecouponstatus.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/coupon/update_status",
            json=UpdateCouponStatusRequest(
                coupon_id=coupon_id, status=status
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
