# Generated from src/miniapp/api/plugin_management.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.plugin_management import (
    ManagePluginApplicationRequest,
    ManagePluginApplicationResponse,
    ManagePluginRequest,
    ManagePluginResponse,
)


class PluginManagementAPI(MiniAppAPI):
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
        """接口英文名：managePlugin

        该接口用于管理小程序使用的插件。

        :param action: action可取值为"list"、"apply"、 "unbind"、"update"。
        :type action: str
        :param plugin_app_id: 插件的 appid。
        :type plugin_app_id: Optional[str]
        :param reason: 当action是"apply"时必填，申请原因。
        :type reason: Optional[str]
        :param user_version: 当action是"update"时使用。
        :type user_version: Optional[str]
        :returns: ManagePluginResponse 对象中的 plugin_list 表示申请或使用中的插件信息列表，当 action == 'list' 时返回。
        :rtype: ManagePluginResponse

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
        """接口英文名：managePluginApplication

        该接口用于处理其他小程序使用插件的申请。

        :param action: 插件申请管理操作。
        :type action: str
        :param app_id: action为"dev_agree"时填写，使用者的 appid，同意申请时填写。
        :type app_id: Optional[str]
        :param page: action为"dev_apply_list"时填写，要拉取第几页的数据。
        :type page: Optional[int]
        :param num: action为"dev_apply_list"时填写，每页的记录数。
        :type num: Optional[int]
        :param reason: action为"dev_refuse"时填写，拒绝理由。
        :type reason: Optional[str]
        :returns: ManagePluginApplicationResponse 对象中的 apply_list 表示插件使用方列表，action为"dev_apply_list"时返回。
        :rtype: ManagePluginApplicationResponse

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
