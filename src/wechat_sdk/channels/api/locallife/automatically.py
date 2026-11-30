from wechat_sdk.channels.api._api import ChannelsAPI
from wechat_sdk.channels.models.locallife.automatically import (
    GetAftersaleOrderRequest,
    GetAftersaleOrderResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)


class AutomaticallyAPI(ChannelsAPI):
    @validate_request
    def getaftersaleorder(
        self, *, after_sale_order_id: str
    ) -> AccountResponse[GetAftersaleOrderResponse]:
        """接口英文名：getaftersaleorder

        该接口用于获取售后单。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :returns: GetAftersaleOrderResponse 对象中的 after_sale_order 表示售后单。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAftersaleOrderResponse]

        https://developers.weixin.qq.com/doc/channels/api/locallife/automatically/api_getaftersaleorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/getaftersaleorder",
            json=GetAftersaleOrderRequest(
                after_sale_order_id=after_sale_order_id
            ).to_payload(),
            result_processor=account_response_parser(GetAftersaleOrderResponse),
        )
