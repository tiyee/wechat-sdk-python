from .....core.request import validate_request
from .....core.responses import response_parser
from ....models.shop.api_mgnt.common import (
    GetRidInfoRequest,
    RidInfoResponse,
)
from ..._account import StableAccountAPI


class CommonAPI(StableAccountAPI):
    @validate_request
    def get_rid_info(self, *, rid: str) -> RidInfoResponse:
        """接口英文名：getRidInfo

        该接口用于查询rid信息。

        :param rid: 调用接口报错返回的rid。
        :type rid: str
        :returns: RidInfoResponse 对象中的 request 表示该rid对应的请求详情。
        :rtype: RidInfoResponse

        https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getridinfo.md
        """
        return self._encryptable_request(
            "POST",
            "/cgi-bin/openapi/rid/get",
            json=GetRidInfoRequest(rid=rid).to_payload(),
            result_processor=response_parser(RidInfoResponse),
        )
