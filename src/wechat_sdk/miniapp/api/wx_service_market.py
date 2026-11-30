from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.wx_service_market import (
    InvokeServiceRequest,
    InvokeServiceResponse,
    ServicemarketretrieveRequest,
    ServicemarketretrieveResponse,
)


class WxServiceMarketAPI(MiniAppAPI):
    @validate_request
    def invokeservice(
        self,
        service: str,
        api: str,
        data: JSON,
        client_msg_id: str,
        *,
        async_: Optional[bool] = None,
    ) -> AccountResponse[InvokeServiceResponse]:
        """接口英文名：invokeService

        该接口用于调用服务市场接口。

        :param service: 服务 ID，在每个接口详情页面中均可以找到服务id，请查看文档末尾截图。
        :type service: str
        :param api: 接口名。
        :type api: str
        :param data: 服务提供方接口定义的 JSON 格式的数据，请看每个服务的接口文档详情。
        :type data: JSON
        :param client_msg_id: 随机字符串 ID，调用方请求的唯一标识。
        :type client_msg_id: str
        :param async_: 是否是异步API，当是异步调用时，必须填true。
        :type async_: Optional[bool]
        :returns: InvokeServiceResponse 对象，包含 data、request_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InvokeServiceResponse]

        适用账号：小程序、公众号、服务号、小游戏、移动应用、视频号助手。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/wx-service-market/api_invokeservice.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/wx-service-market/api_invokeservice.md
        """
        return self._encryptable_request(
            "POST",
            "/wxa/servicemarket",
            json=InvokeServiceRequest(
                service=service,
                api=api,
                data=data,
                client_msg_id=client_msg_id,
                async_=async_,
            ).to_payload(),
            result_processor=account_response_parser(InvokeServiceResponse),
        )

    @validate_request
    def servicemarketretrieve(
        self, request_id: str
    ) -> AccountResponse[ServicemarketretrieveResponse]:
        """接口英文名：servicemarketretrieve

        该接口用于异步获取处理数据。

        :param request_id: 调用接口invokeService接口返回的request_id。
        :type request_id: str
        :returns: ServicemarketretrieveResponse 对象，包含 data、request_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ServicemarketretrieveResponse]

        适用账号：小程序、公众号、服务号、小游戏、移动应用、视频号助手。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/wx-service-market/api_servicemarketretrieve.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/wx-service-market/api_servicemarketretrieve.md
        """
        return self._request(
            "POST",
            "/wxa/servicemarketretrieve",
            json=ServicemarketretrieveRequest(request_id=request_id).to_payload(),
            result_processor=account_response_parser(ServicemarketretrieveResponse),
        )
