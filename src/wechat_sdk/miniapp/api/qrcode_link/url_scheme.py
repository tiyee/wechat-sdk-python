from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.qrcode_link.url_scheme import (
    GenerateNFCSchemeRequest,
    GenerateNfcSchemeResponse,
    GenerateSchemeRequest,
    GenerateSchemeResponse,
    QuerySchemeRequest,
    QuerySchemeResponse,
)


class UrlSchemeAPI(MiniAppAPI):
    @validate_request
    def generatenfcscheme(
        self,
        model_id: str,
        *,
        jump_wxa: Optional[JSON] = None,
        sn: Optional[str] = None,
    ) -> AccountResponse[GenerateNfcSchemeResponse]:
        """接口英文名：generateNFCScheme

        该接口用于获取NFC的小程序scheme。

        :param model_id: scheme对应的设备model_id。
        :type model_id: str
        :param jump_wxa: 跳转到的目标小程序信息。

            - path（str）
            - query（str）
            - env_version（str，要打开的小程序版本）

        :type jump_wxa: Optional[JSON]
        :param sn: scheme对应的设备sn，仅一机一码时填写。
        :type sn: Optional[str]
        :returns: GenerateNfcSchemeResponse 对象中的 openlink 表示生成的小程序 scheme 码。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GenerateNfcSchemeResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/url-scheme/api_generatenfcscheme.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/url-scheme/api_generatenfcscheme.md
        """
        return self._request(
            "POST",
            "/wxa/generatenfcscheme",
            json=GenerateNFCSchemeRequest(
                jump_wxa=jump_wxa, model_id=model_id, sn=sn
            ).to_payload(),
            result_processor=account_response_parser(GenerateNfcSchemeResponse),
        )

    @validate_request
    def generatescheme(
        self,
        *,
        jump_wxa: Optional[JSON] = None,
        expire_time: Optional[int] = None,
        expire_type: Optional[int] = 0,
        expire_interval: Optional[int] = None,
        is_expire: Optional[bool] = None,
    ) -> AccountResponse[GenerateSchemeResponse]:
        """接口英文名：generateScheme

        该接口用于获取加密scheme码。

        :param jump_wxa: 跳转到的目标小程序信息。

            - path（str）
            - query（str）
            - env_version（str，默认值"release"）

        :type jump_wxa: Optional[JSON]
        :param expire_time: 到期失效的 scheme 码的失效时间，为 Unix 时间戳。
        :type expire_time: Optional[int]
        :param expire_type: 默认值0，到期失效的 scheme 码失效类型，失效时间：0，失效间隔天数：1。
        :type expire_type: Optional[int]
        :param expire_interval: 到期失效的 scheme 码的失效间隔天数。
        :type expire_interval: Optional[int]
        :param is_expire: 是否设置链接的失效时间。
        :type is_expire: Optional[bool]
        :returns: GenerateSchemeResponse 对象中的 openlink 表示生成的小程序 scheme 码。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GenerateSchemeResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/url-scheme/api_generatescheme.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/url-scheme/api_generatescheme.md
        """
        return self._request(
            "POST",
            "/wxa/generatescheme",
            json=GenerateSchemeRequest(
                jump_wxa=jump_wxa,
                expire_time=expire_time,
                expire_type=expire_type,
                expire_interval=expire_interval,
                is_expire=is_expire,
            ).to_payload(),
            result_processor=account_response_parser(GenerateSchemeResponse),
        )

    @validate_request
    def queryscheme(
        self,
        *,
        scheme: Optional[str] = None,
        query_type: Optional[int] = None,
    ) -> AccountResponse[QuerySchemeResponse]:
        """接口英文名：queryScheme

        该接口用于查询scheme码。

        :param scheme: 小程序 scheme 码。
        :type scheme: Optional[str]
        :param query_type: 查询类型。
        :type query_type: Optional[int]
        :returns: QuerySchemeResponse 对象，包含 scheme_info、quota_info。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QuerySchemeResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/url-scheme/api_queryscheme.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/url-scheme/api_queryscheme.md
        """
        return self._request(
            "POST",
            "/wxa/queryscheme",
            json=QuerySchemeRequest(scheme=scheme, query_type=query_type).to_payload(),
            result_processor=account_response_parser(QuerySchemeResponse),
        )
