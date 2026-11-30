from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._account import StableAccountAPI
from wechat_sdk.store.models.shop.apimgnt.common import (
    GetRidInfoRequest,
    RidInfoResponse,
)


class CommonAPI(StableAccountAPI):
    @validate_request
    def getridinfo(self, *, rid: str) -> AccountResponse[RidInfoResponse]:
        """接口英文名：getRidInfo

        该接口用于查询rid信息。

        :param rid: 调用接口报错返回的rid。
        :type rid: str
        :returns: RidInfoResponse 对象中的 request 表示该rid对应的请求详情。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[RidInfoResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getridinfo.md
        """
        return self._encryptable_request(
            "POST",
            "/cgi-bin/openapi/rid/get",
            json=GetRidInfoRequest(rid=rid).to_payload(),
            result_processor=account_response_parser(RidInfoResponse),
        )
