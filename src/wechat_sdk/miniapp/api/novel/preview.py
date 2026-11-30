from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.novel.preview import (
    GetPreviewSettingRequest,
    GetPreviewSettingResponse,
    SetPreviewSettingRequest,
    StatusResponse,
)


class PreviewAPI(MiniAppAPI):
    @validate_request
    def getpreviewsetting(
        self, book_id: str
    ) -> AccountResponse[GetPreviewSettingResponse]:
        """接口英文名：getPreviewSetting

        该接口用于预览设置获取。

        :param book_id: 作品id。
        :type book_id: str
        :returns: 包含 setting 的 GetPreviewSettingResponse 对象。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPreviewSettingResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/preview/api_getpreviewsetting.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/preview/api_getpreviewsetting.md
        """
        return self._request(
            "POST",
            "/wxa/business/novelreader/getpreviewsetting",
            json=GetPreviewSettingRequest(book_id=book_id).to_payload(),
            result_processor=account_response_parser(GetPreviewSettingResponse),
        )

    @validate_request
    def setpreviewsetting(self, setting: JSON) -> StatusResponse:
        """接口英文名：setPreviewSetting

        该接口用于预览设置修改。

        :param setting: 预览配置。
        :type setting: JSON
        :returns: StatusResponse 对象，errcode 表示修改预览设置的结果。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/preview/api_setpreviewsetting.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/preview/api_setpreviewsetting.md
        """
        return self._request(
            "POST",
            "/wxa/business/novelreader/setpreviewsetting",
            json=SetPreviewSettingRequest(setting=setting).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
