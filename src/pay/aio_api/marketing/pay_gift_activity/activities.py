# Generated from src/pay/api/marketing/pay_gift_activity/activities.py by tools/generate_aio_api.py.
"""微信支付有礼活动接口."""

from typing import Optional

from .....core.request import parse_query, validate_request
from .....core.responses import response_parser
from ...._resource import PayResource, segment
from ....models.marketing.pay_gift_activity.activities import (
    ActivityPageParams,
    AddMerchantsRequest,
    AddMerchantsResponse,
    DeleteMerchantsRequest,
    DeleteMerchantsResponse,
    GetActivitiesParams,
    GetActivitiesResponse,
    GetActivityResponse,
    GetGoodsResponse,
    GetMerchantsResponse,
    TerminateResponse,
)


class ActivitiesAPI(PayResource):
    """微信支付有礼活动接口."""

    @validate_request
    async def get_activities(
        self,
        *,
        offset: int,
        limit: int,
        activity_name: Optional[str] = None,
        activity_status: Optional[str] = None,
        award_type: Optional[str] = None,
    ) -> GetActivitiesResponse:
        """接口英文名：GET /v3/marketing/paygiftactivity/activities.

        该接口用于获取支付有礼活动列表。

        Args:
            offset (int): 分页页码。
            limit (int): 分页大小。
            activity_name (Optional[str]): 活动名称。
            activity_status (Optional[str]): 活动状态。
            award_type (Optional[str]): 奖品类型。

        Returns:
            GetActivitiesResponse: 包含 data、total_count、offset、limit。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012489126.md
        """
        return await self._arequest(
            "GET",
            "/v3/marketing/paygiftactivity/activities",
            params=parse_query(
                GetActivitiesParams,
                {
                    "offset": offset,
                    "limit": limit,
                    "activity_name": activity_name,
                    "activity_status": activity_status,
                    "award_type": award_type,
                },
            ),
            result_processor=response_parser(GetActivitiesResponse),
        )

    @validate_request
    async def get_activity(self, *, activity_id: str) -> GetActivityResponse:
        """接口英文名：GET /v3/marketing/paygiftactivity/activities/{activity_id}.

        该接口用于获取活动详情。

        Args:
            activity_id (str): 活动Id。

        Returns:
            GetActivityResponse: 包含 activity_id、activity_type、activity_base_info、award_send_rule 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012487971.md
        """
        return await self._arequest(
            "GET",
            f"/v3/marketing/paygiftactivity/activities/{segment(activity_id)}",
            result_processor=response_parser(GetActivityResponse),
        )

    @validate_request
    async def get_merchants(
        self,
        *,
        activity_id: str,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> GetMerchantsResponse:
        """接口英文名：GET /v3/marketing/paygiftactivity/activities/{activity_id}/merchants.

        该接口用于获取活动发券商户号。

        Args:
            activity_id (str): 活动Id。
            offset (Optional[int]): 分页页码。
            limit (Optional[int]): 分页大小。

        Returns:
            GetMerchantsResponse: 包含 data、total_count、offset、limit 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012466149.md
        """
        return await self._arequest(
            "GET",
            f"/v3/marketing/paygiftactivity/activities/{segment(activity_id)}/merchants",
            params=parse_query(ActivityPageParams, {"offset": offset, "limit": limit}),
            result_processor=response_parser(GetMerchantsResponse),
        )

    @validate_request
    async def get_goods(
        self,
        *,
        activity_id: str,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> GetGoodsResponse:
        """接口英文名：GET /v3/marketing/paygiftactivity/activities/{activity_id}/goods.

        该接口用于获取活动指定商品列表。

        Args:
            activity_id (str): 活动Id。
            offset (Optional[int]): 分页页码。
            limit (Optional[int]): 分页大小。

        Returns:
            GetGoodsResponse: 包含 data、total_count、offset、limit 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012466448.md
        """
        return await self._arequest(
            "GET",
            f"/v3/marketing/paygiftactivity/activities/{segment(activity_id)}/goods",
            params=parse_query(ActivityPageParams, {"offset": offset, "limit": limit}),
            result_processor=response_parser(GetGoodsResponse),
        )

    @validate_request
    async def terminate(self, *, activity_id: str) -> TerminateResponse:
        """接口英文名：POST /v3/marketing/paygiftactivity/activities/{activity_id}/terminate.

        该接口用于终止活动。

        Args:
            activity_id (str): 活动Id。

        Returns:
            TerminateResponse: 包含 terminate_time、activity_id。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012466523.md
        """
        return await self._arequest(
            "POST",
            f"/v3/marketing/paygiftactivity/activities/{segment(activity_id)}/terminate",
            result_processor=response_parser(TerminateResponse),
        )

    @validate_request
    async def add_merchants(
        self, *, activity_id: str, merchant_id_list: list, add_request_no: str
    ) -> AddMerchantsResponse:
        """接口英文名：POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/add.

        该接口用于新增活动发券商户号。

        Args:
            activity_id (str): 活动Id。
            merchant_id_list (list): 添加的发券商户号。
            add_request_no (str): 请求业务单据号。

        Returns:
            AddMerchantsResponse: 包含 activity_id、invalid_merchant_id_list、add_time。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012466671.md
        """
        return await self._arequest(
            "POST",
            f"/v3/marketing/paygiftactivity/activities/{segment(activity_id)}/merchants/add",
            json=AddMerchantsRequest(
                merchant_id_list=merchant_id_list, add_request_no=add_request_no
            ).to_payload(),
            result_processor=response_parser(AddMerchantsResponse),
        )

    @validate_request
    async def delete_merchants(
        self, *, activity_id: str, merchant_id_list: list, delete_request_no: str
    ) -> DeleteMerchantsResponse:
        """接口英文名：POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/delete.

        该接口用于删除活动发券商户号。

        Args:
            activity_id (str): 活动Id。
            merchant_id_list (list): 删除的发券商户号。
            delete_request_no (str): 请求业务单据号。

        Returns:
            DeleteMerchantsResponse: 包含 activity_id、delete_time。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012466787.md
        """
        return await self._arequest(
            "POST",
            f"/v3/marketing/paygiftactivity/activities/{segment(activity_id)}/merchants/delete",
            json=DeleteMerchantsRequest(
                merchant_id_list=merchant_id_list, delete_request_no=delete_request_no
            ).to_payload(),
            result_processor=response_parser(DeleteMerchantsResponse),
        )
