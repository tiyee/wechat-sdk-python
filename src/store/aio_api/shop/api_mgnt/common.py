# Generated from src/store/api/shop/api_mgnt/common.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._account import StableAccountAPI
from wechat_sdk.store.models.shop.api_mgnt.common import (
    GetRidInfoRequest,
    RidInfoResponse,
)


class CommonAPI(StableAccountAPI):
    @validate_request
    async def get_rid_info(self, *, rid: str) -> RidInfoResponse:
        """接口英文名：getRidInfo

        该接口用于查询rid信息。

        :param rid: 调用接口报错返回的rid。
        :type rid: str
        :returns: RidInfoResponse 对象中的 request 表示该rid对应的请求详情。
        :rtype: RidInfoResponse

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getridinfo.md
        """
        return await self._encryptable_request(
            "POST",
            "/cgi-bin/openapi/rid/get",
            json=GetRidInfoRequest(rid=rid).to_payload(),
            result_processor=response_parser(RidInfoResponse),
        )
