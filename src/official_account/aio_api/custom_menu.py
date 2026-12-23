# Generated from src/official_account/api/custom_menu.py by tools/generate_aio_api.py.
"""公众号自定义菜单接口."""

from ...core.request import JSON, renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.custom_menu import (
    AddConditionalMenuRequest,
    AddConditionalMenuResponse,
    CreateCustomMenuRequest,
    DeleteConditionalMenuRequest,
    GetCurrentSelfMenuInfoResponse,
    GetMenuResponse,
    StatusResponse,
    TryMatchMenuRequest,
    TryMatchMenuResponse,
)
from ._base import OfficialAccountAPI


class CustomMenuAPI(OfficialAccountAPI):
    """公众号自定义菜单接口."""

    @renamed_keywords(matchrule="match_rule")
    @validate_request
    async def add_conditional_menu(
        self, button: list[JSON], match_rule: JSON
    ) -> AddConditionalMenuResponse:
        """接口英文名：addConditionalMenu.

        该接口用于按用户匹配规则创建个性化菜单。

        Args:
            button (list[JSON]): 一级菜单数组(1-3个)。
                每个元素使用以下字段。

                - type（str，菜单的响应动作类型（与 sub_button 互斥））
                - name（str，菜单标题，不超过16个字节，子菜单不超过60个字节）
                - key（str，菜单KEY值，用于消息接口推送，不超过128字节）
                - url（str，网页链接，用户点击菜单可打开链接，不超过1024字节）
                - media_id（str，调用新增永久素材接口返回的合法media_id）
                - appid（str，小程序的appid（仅认证公众号可配置），miniprogram类型必须）
                - pagepath（str，小程序的页面路径，miniprogram类型必须）
                - article_id（str）
                - sub_button（对象列表，二级菜单结构体数组）
            match_rule (JSON): 菜单匹配规则(至少一个非空字段)。

                - tag_id（str，用户标签的id，可通过用户标签管理接口获取）
                - client_platform_type（str）

        Returns:
            AddConditionalMenuResponse: menu_id 表示菜单ID。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            普通公众号每日最多新增 2000 次。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_addconditionalmenu.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_addconditionalmenu.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/custommenu/api_addconditionalmenu.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/custommenu/api_addconditionalmenu.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/menu/addconditional",
            json=AddConditionalMenuRequest(
                button=button, matchrule=match_rule
            ).to_payload(),
            result_processor=response_parser(AddConditionalMenuResponse),
        )

    @validate_request
    async def create_custom_menu(self, button: list[JSON]) -> StatusResponse:
        """接口英文名：createCustomMenu.

        该接口用于创建公众号/服务号的自定义菜单。

        Args:
            button (list[JSON]): 最多 3 个一级按钮，每个按钮的 name（str）为标题。父按钮用 sub_button（对象列表）给出二级按钮。
                叶子按钮的 type（str）决定其余字段：click 使用 key，view 使用 url，miniprogram 使用 appid、pagepath 和回退 url；
                素材按钮使用 media_id，图文文章按钮使用 article_id。上述 ID、路径、链接和事件键均为字符串。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_createcustommenu.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_createcustommenu.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/custommenu/api_createcustommenu.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/custommenu/api_createcustommenu.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/menu/create",
            json=CreateCustomMenuRequest(button=button).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(menuid="menu_id")
    @validate_request
    async def delete_conditional_menu(self, menu_id: str) -> StatusResponse:
        """接口英文名：deleteConditionalMenu.

        该接口用于根据菜单 ID 删除指定的个性化菜单。

        Args:
            menu_id (str): 菜单ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            每日最多删除 2000 次。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_deleteconditionalmenu.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_deleteconditionalmenu.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/custommenu/api_deleteconditionalmenu.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/custommenu/api_deleteconditionalmenu.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/menu/delconditional",
            json=DeleteConditionalMenuRequest(menuid=menu_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def delete_menu(self) -> StatusResponse:
        """接口英文名：deleteMenu.

        该接口用于删除账号的默认菜单和全部个性化菜单。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（可调用）。
            客户端只提交一次。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_deletemenu.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_deletemenu.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/custommenu/api_deletemenu.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/custommenu/api_deletemenu.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/menu/delete",
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_current_self_menu_info(self) -> GetCurrentSelfMenuInfoResponse:
        """接口英文名：getCurrentSelfmenuInfo.

        该接口用于查询账号当前使用的菜单，包含在公众平台后台配置的菜单。

        Returns:
            GetCurrentSelfMenuInfoResponse: 包含 is_menu_open、self_menu_info。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_getcurrentselfmenuinfo.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_getcurrentselfmenuinfo.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/custommenu/api_getcurrentselfmenuinfo.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/custommenu/api_getcurrentselfmenuinfo.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/get_current_selfmenu_info",
            result_processor=response_parser(GetCurrentSelfMenuInfoResponse),
        )

    @validate_request
    async def get_menu(self) -> GetMenuResponse:
        """接口英文名：getMenu.

        该接口用于查询通过接口创建的默认菜单和个性化菜单的结构。

        Returns:
            GetMenuResponse: menu.button 为默认菜单按钮列表。有个性化菜单时，conditional_menu 包含相应按钮及匹配规则。

        Notes:
            适用账号：公众号（仅认证）、服务号（可调用）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_getmenu.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_getmenu.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/custommenu/api_getmenu.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/custommenu/api_getmenu.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/menu/get",
            result_processor=response_parser(GetMenuResponse),
        )

    @validate_request
    async def try_match_menu(self, user_id: str) -> TryMatchMenuResponse:
        """接口英文名：tryMatchMenu.

        该接口用于查询指定用户按当前匹配规则会看到的菜单。

        Args:
            user_id (str): 用户OpenID或微信号。

        Returns:
            TryMatchMenuResponse: 包含 button 的 TryMatchMenuResponse 对象。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            每日最多测试匹配 20000 次。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_trymatchmenu.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_trymatchmenu.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/custommenu/api_trymatchmenu.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/custommenu/api_trymatchmenu.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/menu/trymatch",
            json=TryMatchMenuRequest(user_id=user_id).to_payload(),
            result_processor=response_parser(TryMatchMenuResponse),
        )
