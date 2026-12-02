# Generated from src/pay/api/marketing/favor/callbacks.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource
from wechat_sdk.pay.models.marketing.favor.callbacks import (
    GetCallbackParams,
    GetCallbackResponse,
    UpdateCallbackRequest,
    UpdateCallbackResponse,
)


class CallbacksAPI(PayResource):
    @validate_request
    async def get_callback(self) -> GetCallbackResponse:
        """接口英文名：GET /v3/marketing/favor/callbacks

        该接口用于查询代金券消息通知地址。

        :returns: GetCallbackResponse 对象，包含 notify_url、mch_id。
        :rtype: GetCallbackResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012464070.md
        """
        return await self._arequest(
            "GET",
            "/v3/marketing/favor/callbacks",
            params=parse_query(
                GetCallbackParams, {"mchid": self.client.merchant.mchid}
            ),
            result_processor=response_parser(GetCallbackResponse),
        )

    @validate_request
    async def update_callback(
        self,
        *,
        notify_url: str,
        switch: Optional[bool] = None,
    ) -> UpdateCallbackResponse:
        """接口英文名：POST /v3/marketing/favor/callbacks

        该接口用于设置代金券消息通知地址。

        :param notify_url: 接收代金券营销事件通知的回调地址，须为可访问且不含查询参数的 HTTPS URL。
        :type notify_url: str
        :param switch: 营销事件推送开关，传 True 开启。关闭推送须在商户平台操作。
        :type switch: Optional[bool]
        :returns: UpdateCallbackResponse 对象，包含 update_time、notify_url。
        :rtype: UpdateCallbackResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012464198.md
        """
        return await self._arequest(
            "POST",
            "/v3/marketing/favor/callbacks",
            json=UpdateCallbackRequest(
                mchid=self.client.merchant.mchid,
                notify_url=notify_url,
                switch=switch,
                appid=self.client.app_id,
            ).to_payload(),
            result_processor=response_parser(UpdateCallbackResponse),
        )
