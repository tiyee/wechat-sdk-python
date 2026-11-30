from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.homepage.banner import (
    CancelbannerapplyRequest,
    GetBannerResponse,
    StatusResponse,
    SubmitBannerApplyRequest,
    SubmitBannerApplyResponse,
)


class BannerAPI(StoreAPI):
    @validate_request
    def submitbannerapply(
        self, *, banner: JSON
    ) -> AccountResponse[SubmitBannerApplyResponse]:
        """接口英文名：submitbannerapply

        该接口用于提交精选展示位申请。

        :param banner: 精选展示位。

            - banner（对象列表，精选展示位）
            - scale（数值，展示位的展示样式）
            - title（str，模块标题）

        :type banner: JSON
        :returns: SubmitBannerApplyResponse 对象中的 apply_id 表示申请编号。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[SubmitBannerApplyResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_submitbannerapply.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/homepage/banner/apply/submit",
            json=SubmitBannerApplyRequest(banner=banner).to_payload(),
            result_processor=account_response_parser(SubmitBannerApplyResponse),
        )

    @validate_request
    def getbanner(self) -> AccountResponse[GetBannerResponse]:
        """接口英文名：getbanner

        该接口用于查询精选展示位。

        :returns: GetBannerResponse 对象，包含 banner、apply。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBannerResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_getbanner.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/homepage/banner/get",
            result_processor=account_response_parser(GetBannerResponse),
        )

    @validate_request
    def removebanner(self) -> StatusResponse:
        """接口英文名：removebanner

        该接口用于清空精选展示位并撤销流程中的申请。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_removebanner.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/homepage/banner/remove",
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def cancelbannerapply(self, *, apply_id: int) -> StatusResponse:
        """接口英文名：cancelbannerapply

        该接口用于撤销精选展示位申请。

        :param apply_id: 申请编号。
        :type apply_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_cancelbannerapply.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/homepage/banner/apply/cancel",
            json=CancelbannerapplyRequest(apply_id=apply_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
