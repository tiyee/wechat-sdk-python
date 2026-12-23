"""微信支付商户服务投诉通知接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ..._resource import PayResource
from ...models.merchant_service.complaint_notifications import (
    CreateCallbackRequest,
    CreateCallbackResponse,
    EmptyResponse,
    GetCallbackResponse,
    UpdateCallbackRequest,
    UpdateCallbackResponse,
)


class ComplaintNotificationsAPI(PayResource):
    """微信支付商户服务投诉通知接口."""

    @validate_request
    def create_callback(self, *, url: str) -> CreateCallbackResponse:
        """接口英文名：POST /v3/merchant-service/complaint-notifications.

        该接口用于创建投诉通知回调地址。

        Args:
            url (str): 通知地址。

        Returns:
            CreateCallbackResponse: 包含 mch_id、url。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012458679.md
        """
        return self._request(
            "POST",
            "/v3/merchant-service/complaint-notifications",
            json=CreateCallbackRequest(url=url).to_payload(),
            result_processor=response_parser(CreateCallbackResponse),
        )

    @validate_request
    def get_callback(self) -> GetCallbackResponse:
        """接口英文名：GET /v3/merchant-service/complaint-notifications.

        该接口用于查询投诉通知回调地址。

        Returns:
            GetCallbackResponse: 包含 mch_id、url。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012459014.md
        """
        return self._request(
            "GET",
            "/v3/merchant-service/complaint-notifications",
            result_processor=response_parser(GetCallbackResponse),
        )

    @validate_request
    def update_callback(self, *, url: str) -> UpdateCallbackResponse:
        """接口英文名：PUT /v3/merchant-service/complaint-notifications.

        该接口用于更新投诉通知回调地址。

        Args:
            url (str): 通知地址。

        Returns:
            UpdateCallbackResponse: 包含 mch_id、url。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012459282.md
        """
        return self._request(
            "PUT",
            "/v3/merchant-service/complaint-notifications",
            json=UpdateCallbackRequest(url=url).to_payload(),
            result_processor=response_parser(UpdateCallbackResponse),
        )

    @validate_request
    def delete_callback(self) -> EmptyResponse:
        """接口英文名：DELETE /v3/merchant-service/complaint-notifications.

        该接口用于删除投诉通知回调地址。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012460452.md
        """
        return self._request(
            "DELETE",
            "/v3/merchant-service/complaint-notifications",
            result_processor=response_parser(EmptyResponse),
        )
