# Generated from src/miniapp/api/plugin_management.py by tools/generate_aio_api.py.
"""小程序插件管理接口."""

from typing import Optional

from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.plugin_management import (
    ManagePluginApplicationRequest,
    ManagePluginApplicationResponse,
    ManagePluginRequest,
    ManagePluginResponse,
)
from ._base import MiniAppAPI


class PluginManagementAPI(MiniAppAPI):
    """小程序插件管理接口."""

    @renamed_keywords(plugin_appid="plugin_app_id")
    @validate_request
    async def manage_plugin(
        self,
        action: str,
        plugin_app_id: Optional[str] = None,
        *,
        reason: Optional[str] = None,
        user_version: Optional[str] = None,
    ) -> ManagePluginResponse:
        """接口英文名：managePlugin.

        该接口用于管理小程序使用的插件。

        Args:
            action (str): action可取值为"list"、"apply"、 "unbind"、"update"。
            plugin_app_id (Optional[str]): 插件的 appid。
            reason (Optional[str]): 当action是"apply"时必填，申请原因。
            user_version (Optional[str]): 当action是"update"时使用。

        Returns:
            ManagePluginResponse: plugin_list 表示申请或使用中的插件信息列表，当 action == 'list' 时返回。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/plugin-management/api_manageplugin.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/plugin-management/api_manageplugin.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxa/plugin",
            json=ManagePluginRequest(
                action=action,
                plugin_appid=plugin_app_id,
                reason=reason,
                user_version=user_version,
            ).to_payload(),
            result_processor=response_parser(ManagePluginResponse),
        )

    @renamed_keywords(appid="app_id")
    @validate_request
    async def manage_plugin_application(
        self,
        action: str,
        *,
        app_id: Optional[str] = None,
        page: Optional[int] = None,
        num: Optional[int] = None,
        reason: Optional[str] = None,
    ) -> ManagePluginApplicationResponse:
        """接口英文名：managePluginApplication.

        该接口用于处理其他小程序使用插件的申请。

        Args:
            action (str): 插件申请管理操作。
            app_id (Optional[str]): action为"dev_agree"时填写，使用者的 appid，同意申请时填写。
            page (Optional[int]): action为"dev_apply_list"时填写，要拉取第几页的数据。
            num (Optional[int]): action为"dev_apply_list"时填写，每页的记录数。
            reason (Optional[str]): action为"dev_refuse"时填写，拒绝理由。

        Returns:
            ManagePluginApplicationResponse: apply_list 表示插件使用方列表，action为"dev_apply_list"时返回。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/plugin-management/api_managepluginapplication.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/plugin-management/api_managepluginapplication.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxa/devplugin",
            json=ManagePluginApplicationRequest(
                action=action, appid=app_id, page=page, num=num, reason=reason
            ).to_payload(),
            result_processor=response_parser(ManagePluginApplicationResponse),
        )
