from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.qrcode_link.url_link import (
    GenerateUrlLinkRequest,
    GenerateUrlLinkResponse,
    QueryUrlLinkRequest,
    QueryUrlLinkResponse,
)


class UrlLinkAPI(MiniAppAPI):
    @validate_request
    def generateurllink(
        self,
        *,
        path: Optional[str] = None,
        query: Optional[str] = None,
        expire_type: Optional[int] = 0,
        expire_time: Optional[int] = None,
        expire_interval: Optional[int] = None,
        cloud_base: Optional[JSON] = None,
        env_version: Optional[str] = "release",
    ) -> AccountResponse[GenerateUrlLinkResponse]:
        """接口英文名：generateUrlLink

        该接口用于获取加密URLLink。

        :param path: 通过 URL Link 进入的小程序页面路径，必须是已经发布的小程序存在的页面，不可携带 query。
        :type path: Optional[str]
        :param query: 通过 URL Link 进入小程序时的query，最大1024个字符，只支持数字，大小写英文以及部分特殊字符：!#$&'()*+,/:;=?@-._~%。
        :type query: Optional[str]
        :param expire_type: 默认值0.小程序 URL Link 失效类型，失效时间：0，失效间隔天数：1。
        :type expire_type: Optional[int]
        :param expire_time: 到期失效的 URL Link 的失效时间，为 Unix 时间戳。
        :type expire_time: Optional[int]
        :param expire_interval: 到期失效的URL Link的失效间隔天数。
        :type expire_interval: Optional[int]
        :param cloud_base: 云开发静态网站自定义 H5 配置参数，可配置中转的云开发 H5 页面。

            - env（str，云开发环境）
            - domain（str，静态网站自定义域名，不填则使用默认域名）
            - path（str，云开发静态网站 H5 页面路径，不可携带 query）
            - query（str）
            - resource_appid（str，第三方批量代云开发时必填，表示创建该 env 的 appid （小程序/第三方平台））

        :type cloud_base: Optional[JSON]
        :param env_version: 默认值"release"。
        :type env_version: Optional[str]
        :returns: GenerateUrlLinkResponse 对象中的 url_link 表示生成的小程序 URL Link。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GenerateUrlLinkResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/url-link/api_generateurllink.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/url-link/api_generateurllink.md
        """
        return self._request(
            "POST",
            "/wxa/generate_urllink",
            json=GenerateUrlLinkRequest(
                path=path,
                query=query,
                expire_type=expire_type,
                expire_time=expire_time,
                expire_interval=expire_interval,
                cloud_base=cloud_base,
                env_version=env_version,
            ).to_payload(),
            result_processor=account_response_parser(GenerateUrlLinkResponse),
        )

    @validate_request
    def queryurllink(
        self,
        *,
        url_link: Optional[str] = None,
        query_type: Optional[int] = None,
    ) -> AccountResponse[QueryUrlLinkResponse]:
        """接口英文名：queryUrlLink

        该接口用于查询加密URLLink。

        :param url_link: 小程序加密 url_link。
        :type url_link: Optional[str]
        :param query_type: 查询类型。
        :type query_type: Optional[int]
        :returns: QueryUrlLinkResponse 对象，包含 url_link_info、quota_info。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryUrlLinkResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/url-link/api_queryurllink.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/url-link/api_queryurllink.md
        """
        return self._request(
            "POST",
            "/wxa/query_urllink",
            json=QueryUrlLinkRequest(
                url_link=url_link, query_type=query_type
            ).to_payload(),
            result_processor=account_response_parser(QueryUrlLinkResponse),
        )
