# Generated from src/miniapp/api/novel/preview.py by tools/generate_aio_api.py.
"""小程序小说预览接口."""

from ....core.request import JSON, validate_request
from ....core.responses import response_parser
from ...models.novel.preview import (
    GetPreviewSettingRequest,
    GetPreviewSettingResponse,
    SetPreviewSettingRequest,
    StatusResponse,
)
from .._base import MiniAppAPI


class PreviewAPI(MiniAppAPI):
    """小程序小说预览接口."""

    @validate_request
    async def get_preview_setting(self, book_id: str) -> GetPreviewSettingResponse:
        """接口英文名：getPreviewSetting.

        该接口用于预览设置获取。

        Args:
            book_id (str): 作品id。

        Returns:
            GetPreviewSettingResponse: 包含 setting 的 GetPreviewSettingResponse 对象。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/preview/api_getpreviewsetting.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/preview/api_getpreviewsetting.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/novelreader/getpreviewsetting",
            json=GetPreviewSettingRequest(book_id=book_id).to_payload(),
            result_processor=response_parser(GetPreviewSettingResponse),
        )

    @validate_request
    async def set_preview_setting(self, setting: JSON) -> StatusResponse:
        """接口英文名：setPreviewSetting.

        该接口用于预览设置修改。

        Args:
            setting (JSON): 预览配置。

        Returns:
            StatusResponse: errcode 表示修改预览设置的结果。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/preview/api_setpreviewsetting.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/preview/api_setpreviewsetting.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/novelreader/setpreviewsetting",
            json=SetPreviewSettingRequest(setting=setting).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
