from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.homepage.background import (
    CancelbackgroundapplyRequest,
    GetBackgroundResponse,
    StatusResponse,
    SubmitbackgroundapplyRequest,
    SubmitbackgroundapplyResponse,
)


class BackgroundAPI(StoreAPI):
    @validate_request
    def submitbackgroundapply(
        self, *, img_url: str
    ) -> AccountResponse[SubmitbackgroundapplyResponse]:
        """接口英文名：submitbackgroundapply

        该接口用于提交背景图申请。

        :param img_url: 图片链接。
        :type img_url: str
        :returns: SubmitbackgroundapplyResponse 对象中的 apply_id 表示申请编号。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[SubmitbackgroundapplyResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_submitbackgroundapply.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/homepage/background/apply/submit",
            json=SubmitbackgroundapplyRequest(img_url=img_url).to_payload(),
            result_processor=account_response_parser(SubmitbackgroundapplyResponse),
        )

    @validate_request
    def getbackground(self) -> AccountResponse[GetBackgroundResponse]:
        """接口英文名：getbackground

        该接口用于查询背景图。

        :returns: GetBackgroundResponse 对象，包含 img_url、apply。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBackgroundResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_getbackground.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/homepage/background/get",
            result_processor=account_response_parser(GetBackgroundResponse),
        )

    @validate_request
    def removebackground(self) -> StatusResponse:
        """接口英文名：removebackground

        该接口用于清空主页背景图并撤销流程中的申请。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_removebackground.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/homepage/background/remove",
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def cancelbackgroundapply(self, *, apply_id: int) -> StatusResponse:
        """接口英文名：cancelbackgroundapply

        该接口用于撤销主页背景图申请。

        :param apply_id: 申请编号。
        :type apply_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_cancelbackgroundapply.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/homepage/background/apply/cancel",
            json=CancelbackgroundapplyRequest(apply_id=apply_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
