# Generated from src/store/api/shop/homepage/banner.py by tools/generate_aio_api.py.
"""微信小店首页横幅接口."""

from .....core.request import JSON, validate_request
from .....core.responses import response_parser
from ....models.shop.homepage.banner import (
    CancelBannerApplyRequest,
    GetBannerResponse,
    StatusResponse,
    SubmitBannerApplyRequest,
    SubmitBannerApplyResponse,
)
from ..._api import StoreAPI


class BannerAPI(StoreAPI):
    """微信小店首页横幅接口."""

    @validate_request
    async def submit_banner_apply(self, *, banner: JSON) -> SubmitBannerApplyResponse:
        """接口英文名：submitbannerapply.

        该接口用于提交精选展示位申请。

        Args:
            banner (JSON): 精选展示位。

                - banner（对象列表，精选展示位）
                - scale（数值，展示位的展示样式）
                - title（str，模块标题）

        Returns:
            SubmitBannerApplyResponse: apply_id 表示申请编号。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_submitbannerapply.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/basics/homepage/banner/apply/submit",
            json=SubmitBannerApplyRequest(banner=banner).to_payload(),
            result_processor=response_parser(SubmitBannerApplyResponse),
        )

    @validate_request
    async def get_banner(self) -> GetBannerResponse:
        """接口英文名：getbanner.

        该接口用于查询精选展示位。

        Returns:
            GetBannerResponse: 包含 banner、apply。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_getbanner.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/basics/homepage/banner/get",
            result_processor=response_parser(GetBannerResponse),
        )

    @validate_request
    async def remove_banner(self) -> StatusResponse:
        """接口英文名：removebanner.

        该接口用于清空精选展示位并撤销流程中的申请。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_removebanner.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/basics/homepage/banner/remove",
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def cancel_banner_apply(self, *, apply_id: int) -> StatusResponse:
        """接口英文名：cancelbannerapply.

        该接口用于撤销精选展示位申请。

        Args:
            apply_id (int): 申请编号。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_cancelbannerapply.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/basics/homepage/banner/apply/cancel",
            json=CancelBannerApplyRequest(apply_id=apply_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
