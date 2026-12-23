# Generated from src/pay/api/smart_guide/guides.py by tools/generate_aio_api.py.
"""微信支付智慧导购员接口."""

from typing import Optional

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ..._resource import PayResource, segment
from ...models.smart_guide.guides import (
    AssignRequest,
    CreateGuideRequest,
    CreateGuideResponse,
    EmptyResponse,
    GetGuidesParams,
    GetGuidesResponse,
    UpdateGuideRequest,
)


class GuidesAPI(PayResource):
    """微信支付智慧导购员接口."""

    @renamed_keywords(userid="user_id")
    @validate_request
    async def get_guides(
        self,
        *,
        store_id: int,
        user_id: Optional[str] = None,
        mobile: Optional[str] = None,
        work_id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> GetGuidesResponse:
        """接口英文名：GET /v3/smartguide/guides.

        该接口用于服务人员查询。

        Args:
            store_id (int): 门店ID。
            user_id (Optional[str]): 企业微信的员工ID。
            mobile (Optional[str]): 手机号码。传入明文，由 Client 加密后发送。
            work_id (Optional[str]): 工号。
            limit (Optional[int]): 最大资源条数。
            offset (Optional[int]): 请求资源起始位置。

        Returns:
            GetGuidesResponse: 包含 data、total_count、limit、offset。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012535123.md
        """
        return await self.client._sensitive_request(
            "GET",
            self._url("/v3/smartguide/guides"),
            parse_query(
                GetGuidesParams,
                {
                    "store_id": store_id,
                    "userid": user_id,
                    "mobile": mobile,
                    "work_id": work_id,
                    "limit": limit,
                    "offset": offset,
                },
            ),
            ("mobile",),
            asynchronous=True,
            result_processor=response_parser(GetGuidesResponse),
        )

    @renamed_keywords(corpid="corp_id", userid="user_id", group_qrcode="group_qr_code")
    @validate_request
    async def create_guide(
        self,
        *,
        corp_id: str,
        store_id: int,
        user_id: str,
        name: str,
        mobile: str,
        qr_code: str,
        avatar: str,
        group_qr_code: Optional[str] = None,
    ) -> CreateGuideResponse:
        """接口英文名：POST /v3/smartguide/guides.

        该接口用于服务人员注册。

        Args:
            corp_id (str): 企业ID。
            store_id (int): 门店ID。
            user_id (str): 企业微信的员工ID。
            name (str): 企业微信的员工姓名。传入明文，由 Client 加密后发送。
            mobile (str): 手机号码。传入明文，由 Client 加密后发送。
            qr_code (str): 员工个人二维码URL。
            avatar (str): 头像URL。
            group_qr_code (Optional[str]): 群二维码URL。

        Returns:
            CreateGuideResponse: guide_id 表示服务人员ID。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012535138.md
        """
        return await self.client._sensitive_request(
            "POST",
            self._url("/v3/smartguide/guides"),
            CreateGuideRequest(
                corpid=corp_id,
                store_id=store_id,
                userid=user_id,
                name=name,
                mobile=mobile,
                qr_code=qr_code,
                avatar=avatar,
                group_qrcode=group_qr_code,
            ).to_payload(),
            ("name", "mobile"),
            asynchronous=True,
            result_processor=response_parser(CreateGuideResponse),
        )

    @renamed_keywords(group_qrcode="group_qr_code")
    @validate_request
    async def update_guide(
        self,
        *,
        guide_id: str,
        name: Optional[str] = None,
        mobile: Optional[str] = None,
        qr_code: Optional[str] = None,
        avatar: Optional[str] = None,
        group_qr_code: Optional[str] = None,
    ) -> EmptyResponse:
        """接口英文名：PATCH /v3/smartguide/guides/{guide_id}.

        该接口用于服务人员更新。

        Args:
            guide_id (str): 服务人员ID。
            name (Optional[str]): 服务人员姓名。传入明文，由 Client 加密后发送。
            mobile (Optional[str]): 服务人员手机号码。传入明文，由 Client 加密后发送。
            qr_code (Optional[str]): 服务人员二维码URL。
            avatar (Optional[str]): 服务人员头像URL。
            group_qr_code (Optional[str]): 群二维码URL。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012535160.md
        """
        return await self.client._sensitive_request(
            "PATCH",
            self._url(f"/v3/smartguide/guides/{segment(guide_id)}"),
            UpdateGuideRequest(
                name=name,
                mobile=mobile,
                qr_code=qr_code,
                avatar=avatar,
                group_qrcode=group_qr_code,
            ).to_payload(),
            ("name", "mobile"),
            asynchronous=True,
            result_processor=response_parser(EmptyResponse),
        )

    @validate_request
    async def assign(self, *, guide_id: str, out_trade_no: str) -> EmptyResponse:
        """接口英文名：POST /v3/smartguide/guides/{guide_id}/assign.

        该接口用于为订单分配服务人员。

        Args:
            guide_id (str): 服务人员ID。
            out_trade_no (str): 商户订单号。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012535161.md
        """
        return await self._arequest(
            "POST",
            f"/v3/smartguide/guides/{segment(guide_id)}/assign",
            json=AssignRequest(out_trade_no=out_trade_no).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )
