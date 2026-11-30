from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.qrcode_link.short_link import (
    GenerateShortLinkRequest,
    GenerateShortLinkResponse,
)


class ShortLinkAPI(MiniAppAPI):
    @validate_request
    def generateshortlink(
        self,
        page_url: str,
        *,
        page_title: Optional[str] = None,
        is_permanent: Optional[bool] = False,
    ) -> AccountResponse[GenerateShortLinkResponse]:
        """接口英文名：generateShortLink

        该接口用于获取ShortLink。

        :param page_url: 通过 Short Link 进入的小程序页面路径，必须是已经发布的小程序存在的页面，可携带 query，最大1024个字符。
        :type page_url: str
        :param page_title: 短链标题，可自定义，不能包含违法信息，超过20字符会用... 截断代替。
        :type page_title: Optional[str]
        :param is_permanent: 默认值false。
        :type is_permanent: Optional[bool]
        :returns: GenerateShortLinkResponse 对象中的 link 表示生成的小程序 Short Link。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GenerateShortLinkResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/short-link/api_generateshortlink.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/short-link/api_generateshortlink.md
        """
        return self._request(
            "POST",
            "/wxa/genwxashortlink",
            json=GenerateShortLinkRequest(
                page_url=page_url, page_title=page_title, is_permanent=is_permanent
            ).to_payload(),
            result_processor=account_response_parser(GenerateShortLinkResponse),
        )
