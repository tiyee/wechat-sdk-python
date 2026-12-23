"""公众号自定义菜单的数据模型."""

from typing import Annotated, List, Optional

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
    max_utf8_bytes,
)
from ...core.models import StatusResponse as StatusResponse


class MatchRuleFields(RequestFields, total=False):
    """个性化菜单的用户匹配条件.

    Attributes:
        tag_id: 用户标签 ID，可通过用户标签管理接口获取。
        client_platform_type: 客户端平台类型。
    """

    tag_id: Optional[str]
    client_platform_type: Optional[str]


class SubMenuButton(RequestFields, total=False):
    """自定义菜单的二级按钮.

    Attributes:
        name: 菜单标题，UTF-8 编码后最多 60 字节。
        key: 菜单点击事件的键值，UTF-8 编码后最多 128 字节。
        url: 点击按钮后打开的链接，UTF-8 编码后最多 1024 字节。
    """

    name: Optional[Annotated[str, max_utf8_bytes(60)]]
    key: Optional[Annotated[str, max_utf8_bytes(128)]]
    url: Optional[Annotated[str, max_utf8_bytes(1024)]]


class MenuButton(RequestFields, total=False):
    """自定义菜单的一级按钮.

    Attributes:
        name: 菜单标题，UTF-8 编码后最多 16 字节。
        key: 菜单点击事件的键值，UTF-8 编码后最多 128 字节。
        url: 点击按钮后打开的链接，UTF-8 编码后最多 1024 字节。
        sub_button: 二级菜单按钮列表，最大长度为 5。
    """

    name: Optional[Annotated[str, max_utf8_bytes(16)]]
    key: Optional[Annotated[str, max_utf8_bytes(128)]]
    url: Optional[Annotated[str, max_utf8_bytes(1024)]]
    sub_button: Optional[
        Annotated[list[RequestObject[SubMenuButton]], Field(max_length=5)]
    ]


class AddConditionalMenuResponse(BaseResponse):
    """按用户匹配规则创建个性化菜单的响应数据.

    Attributes:
        menu_id: 菜单ID。协议字段为 menuid。
    """

    menu_id: Optional[str] = Field(None, alias="menuid", description="菜单ID")


class GetCurrentSelfMenuInfoSelfMenuInfoButtonNewsInfoList(BaseResponse):
    """图文消息条目.

    Attributes:
        title: 标题。
        digest: 摘要。
        author: 作者。
        show_cover: 是否显示封面，0为不显示，1为显示。
        cover_url: 封面图片的URL。
        content_url: 正文的URL。
        source_url: 原文的URL，若置空则无查看原文入口。
    """

    title: Optional[str] = Field(None, description="标题")
    digest: Optional[str] = Field(None, description="摘要")
    author: Optional[str] = Field(None, description="作者")
    show_cover: Optional[JSONNumber] = Field(
        None, description="是否显示封面，0为不显示，1为显示"
    )
    cover_url: Optional[str] = Field(None, description="封面图片的URL")
    content_url: Optional[str] = Field(None, description="正文的URL")
    source_url: Optional[JSONValue] = Field(
        None, description="原文的URL，若置空则无查看原文入口"
    )


class GetCurrentSelfMenuInfoSelfMenuInfoButtonNewsInfo(BaseResponse):
    """图文消息信息.

    Attributes:
        list: 图文消息列表。
    """

    list: Optional[List[GetCurrentSelfMenuInfoSelfMenuInfoButtonNewsInfoList]] = Field(
        None, description="图文消息列表"
    )


class GetCurrentSelfMenuInfoSelfMenuInfoButtonSubButtonListNewsInfoList(BaseResponse):
    """子菜单的图文条目.

    Attributes:
        title: 标题。
        author: 作者。
        digest: 摘要。
        show_cover: 是否展示封面。
        cover_url: 封面链接。
        content_url: 内容链接。
        source_url: 来源链接。
    """

    title: Optional[str] = Field(None, description="标题")
    author: Optional[str] = Field(None, description="作者")
    digest: Optional[str] = Field(None, description="摘要")
    show_cover: Optional[int] = Field(None, description="是否展示封面")
    cover_url: Optional[str] = Field(None, description="封面链接")
    content_url: Optional[str] = Field(None, description="内容链接")
    source_url: Optional[str] = Field(None, description="来源链接")


class GetCurrentSelfMenuInfoSelfMenuInfoButtonSubButtonListNewsInfo(BaseResponse):
    """图文消息信息.

    Attributes:
        list: 子菜单的图文条目。
    """

    list: Optional[
        List[GetCurrentSelfMenuInfoSelfMenuInfoButtonSubButtonListNewsInfoList]
    ] = Field(None, description="子菜单的图文条目")


class GetCurrentSelfMenuInfoSelfMenuInfoButtonSubButtonList(BaseResponse):
    """子菜单按钮条目.

    Attributes:
        type: 子菜单按钮类型。
        name: 子菜单按钮名称。
        url: 资源链接。
        value: 按钮对应的内容。
        news_info: 图文消息信息。
    """

    type: Optional[str] = Field(None, description="子菜单按钮类型")
    name: Optional[str] = Field(None, description="子菜单按钮名称")
    url: Optional[str] = Field(None, description="资源链接")
    value: Optional[str] = Field(None, description="按钮对应的内容")
    news_info: Optional[
        GetCurrentSelfMenuInfoSelfMenuInfoButtonSubButtonListNewsInfo
    ] = Field(None, description="图文消息信息")


class GetCurrentSelfMenuInfoSelfMenuInfoButtonSubButton(BaseResponse):
    """子菜单按钮的字段.

    Attributes:
        list: 子菜单按钮列表。
    """

    list: Optional[List[GetCurrentSelfMenuInfoSelfMenuInfoButtonSubButtonList]] = Field(
        None, description="子菜单按钮列表"
    )


class GetCurrentSelfMenuInfoSelfMenuInfoButton(BaseResponse):
    """菜单按钮条目.

    Attributes:
        type: 菜单的类型，具体参考新增 API 的描述。
        name: 菜单名称。
        value: 对于不同的菜单类型，value的值意义不同。
        url: 对于不同的菜单类型，value的值意义不同。
        key: 对于不同的菜单类型，value的值意义不同。
        news_info: 图文消息的信息。
        sub_button: 子菜单按钮。
    """

    type: Optional[str] = Field(None, description="菜单的类型，具体参考新增 API 的描述")
    name: Optional[str] = Field(None, description="菜单名称")
    value: Optional[str] = Field(
        None, description="对于不同的菜单类型，value的值意义不同"
    )
    url: Optional[str] = Field(
        None, description="对于不同的菜单类型，value的值意义不同"
    )
    key: Optional[str] = Field(
        None, description="对于不同的菜单类型，value的值意义不同"
    )
    news_info: Optional[GetCurrentSelfMenuInfoSelfMenuInfoButtonNewsInfo] = Field(
        None, description="图文消息的信息"
    )
    sub_button: Optional[GetCurrentSelfMenuInfoSelfMenuInfoButtonSubButton] = Field(
        None, description="子菜单按钮"
    )


class GetCurrentSelfMenuInfoSelfMenuInfo(BaseResponse):
    """菜单信息.

    Attributes:
        button: 菜单按钮。
    """

    button: Optional[list[GetCurrentSelfMenuInfoSelfMenuInfoButton]] = Field(
        None, description="菜单按钮"
    )


class GetCurrentSelfMenuInfoResponse(BaseResponse):
    """查询账号当前使用的菜单，包含在公众平台后台配置的菜单的响应数据.

    Attributes:
        is_menu_open: 菜单是否开启，0代表未开启，1代表开启。
        self_menu_info: 菜单信息。协议字段为 selfmenu_info。
    """

    is_menu_open: Optional[JSONNumber] = Field(
        None, description="菜单是否开启，0代表未开启，1代表开启"
    )
    self_menu_info: Optional[GetCurrentSelfMenuInfoSelfMenuInfo] = Field(
        None, alias="selfmenu_info", description="菜单信息"
    )


class GetMenuMenuButtonSubButton(BaseResponse):
    """二级菜单结构体数组条目.

    Attributes:
        type: 子菜单按钮类型。
        name: 菜单标题，UTF-8 编码最多 60 字节。
        key: 菜单KEY值，用于消息接口推送，不超过128字节。
        url: 网页链接，用户点击菜单可打开链接，不超过1024字节。
        media_id: 调用新增永久素材接口返回的合法media_id。
        app_id: 小程序的appid（仅认证公众号可配置），miniprogram类型必须。
        page_path: 小程序的页面路径，miniprogram类型必须。协议字段为 pagepath。
        article_id: 发布后获得的合法 article_id，article_id类型和article_view_limited类型必须。
    """

    type: Optional[str] = Field(None, description="子菜单按钮类型")
    name: Optional[Annotated[str, max_utf8_bytes(60)]] = Field(
        None, description="菜单标题，UTF-8 编码最多 60 字节"
    )
    key: Optional[Annotated[str, max_utf8_bytes(128)]] = Field(
        None, description="菜单KEY值，用于消息接口推送，不超过128字节"
    )
    url: Optional[Annotated[str, max_utf8_bytes(1024)]] = Field(
        None, description="网页链接，用户点击菜单可打开链接，不超过1024字节"
    )
    media_id: Optional[str] = Field(
        None, description="调用新增永久素材接口返回的合法media_id"
    )
    app_id: Optional[str] = Field(
        None,
        alias="appid",
        description="小程序的appid（仅认证公众号可配置），miniprogram类型必须",
    )
    page_path: Optional[str] = Field(
        None, alias="pagepath", description="小程序的页面路径，miniprogram类型必须"
    )
    article_id: Optional[str] = Field(
        None,
        description="发布后获得的合法 article_id，article_id类型和article_view_limited类型必须",
    )


class GetMenuMenuButton(BaseResponse):
    """一级菜单数组条目.

    Attributes:
        type: 菜单的响应动作类型（与 sub_button 互斥）。
        name: 菜单标题，UTF-8 编码最多 16 字节。
        key: 菜单KEY值，用于消息接口推送，不超过128字节。
        url: 网页链接，用户点击菜单可打开链接，不超过1024字节。
        media_id: 调用新增永久素材接口返回的合法media_id。
        app_id: 小程序的appid（仅认证公众号可配置），miniprogram类型必须。
        page_path: 小程序的页面路径，miniprogram类型必须。协议字段为 pagepath。
        article_id: 发布后获得的合法 article_id，article_id类型和article_view_limited类型必须。
        sub_button: 二级菜单结构体数组。
    """

    type: Optional[str] = Field(
        None, description="菜单的响应动作类型（与 sub_button 互斥）"
    )
    name: Optional[Annotated[str, max_utf8_bytes(16)]] = Field(
        None, description="菜单标题，UTF-8 编码最多 16 字节"
    )
    key: Optional[Annotated[str, max_utf8_bytes(128)]] = Field(
        None, description="菜单KEY值，用于消息接口推送，不超过128字节"
    )
    url: Optional[Annotated[str, max_utf8_bytes(1024)]] = Field(
        None, description="网页链接，用户点击菜单可打开链接，不超过1024字节"
    )
    media_id: Optional[str] = Field(
        None, description="调用新增永久素材接口返回的合法media_id"
    )
    app_id: Optional[str] = Field(
        None,
        alias="appid",
        description="小程序的appid（仅认证公众号可配置），miniprogram类型必须",
    )
    page_path: Optional[str] = Field(
        None, alias="pagepath", description="小程序的页面路径，miniprogram类型必须"
    )
    article_id: Optional[str] = Field(
        None,
        description="发布后获得的合法 article_id，article_id类型和article_view_limited类型必须",
    )
    sub_button: Optional[list[GetMenuMenuButtonSubButton]] = Field(
        None, description="二级菜单结构体数组"
    )


class GetMenuMenu(BaseResponse):
    """默认菜单信息.

    Attributes:
        button: 一级菜单数组(1-3个)。
        menu_id: 菜单标识。协议字段为 menuid。
    """

    button: Optional[list[GetMenuMenuButton]] = Field(
        None, description="一级菜单数组(1-3个)"
    )
    menu_id: Optional[int] = Field(None, alias="menuid", description="菜单标识")


class GetMenuConditionalMenuMatchRule(BaseResponse):
    """菜单匹配规则.

    Attributes:
        tag_id: 用户标签的id，可通过用户标签管理接口获取。
        client_platform_type: 客户端版本，当前只具体到系统型号：IOS(1), Android(2),Others(3)，不填则不做匹配。
        group_id: 分组标识。
        sex: 性别。
    """

    tag_id: Optional[str] = Field(
        None, description="用户标签的id，可通过用户标签管理接口获取"
    )
    client_platform_type: Optional[str] = Field(
        None,
        description="客户端版本，当前只具体到系统型号：IOS(1), Android(2),Others(3)，不填则不做匹配",
    )
    group_id: Optional[int] = Field(None, description="分组标识")
    sex: Optional[int] = Field(None, description="性别")


class GetMenuConditionalMenu(BaseResponse):
    """个性化菜单条目.

    Attributes:
        button: 一级菜单数组(1-3个)。
        match_rule: 菜单匹配规则(至少一个非空字段)。协议字段为 matchrule。
        menu_id: 菜单标识。协议字段为 menuid。
    """

    button: Optional[list[GetMenuMenuButton]] = Field(
        None, description="一级菜单数组(1-3个)"
    )
    match_rule: Optional[GetMenuConditionalMenuMatchRule] = Field(
        None, alias="matchrule", description="菜单匹配规则(至少一个非空字段)"
    )
    menu_id: Optional[int] = Field(None, alias="menuid", description="菜单标识")


class GetMenuResponse(BaseResponse):
    """查询通过接口创建的默认菜单和个性化菜单的结构的响应数据.

    Attributes:
        menu: 默认菜单信息。
        conditional_menu: 个性化菜单列表。协议字段为 conditionalmenu。
    """

    menu: Optional[GetMenuMenu] = Field(None, description="默认菜单信息")
    conditional_menu: Optional[list[GetMenuConditionalMenu]] = Field(
        None, alias="conditionalmenu", description="个性化菜单列表"
    )


class TryMatchMenuResponse(BaseResponse):
    """查询指定用户按当前匹配规则会看到的菜单的响应数据.

    Attributes:
        button: 菜单按钮。
    """

    button: Optional[list[GetMenuMenuButton]] = Field(None, description="菜单按钮")


class AddConditionalMenuRequest(BaseRequest):
    """按用户匹配规则创建个性化菜单的请求参数.

    Attributes:
        button: 一级菜单数组(1-3个)。
        match_rule: 菜单匹配规则(至少一个非空字段)。协议字段为 matchrule。
    """

    button: List[RequestObject[MenuButton]] = Field(
        min_length=1, max_length=3, description="一级菜单数组(1-3个)。"
    )
    match_rule: RequestObject[MatchRuleFields] = Field(
        alias="matchrule", min_length=1, description="菜单匹配规则(至少一个非空字段)。"
    )


class CreateCustomMenuRequest(BaseRequest):
    """创建公众号/服务号的自定义菜单的请求参数.

    Attributes:
        button: 最多 3 个一级按钮，每个按钮的 name（str）为标题。父按钮用 sub_button（对象列表）给出二级按钮。
    """

    button: List[RequestObject[MenuButton]] = Field(
        min_length=1,
        max_length=3,
        description="最多 3 个一级按钮，每个按钮的 name（str）为标题。父按钮用 sub_button（对象列表）给出二级按钮。",
    )


class DeleteConditionalMenuRequest(BaseRequest):
    """根据菜单 ID 删除指定的个性化菜单的请求参数.

    Attributes:
        menu_id: 菜单ID。协议字段为 menuid。
    """

    menu_id: str = Field(alias="menuid", description="菜单ID。")


class TryMatchMenuRequest(BaseRequest):
    """查询指定用户按当前匹配规则会看到的菜单的请求参数.

    Attributes:
        user_id: 用户OpenID或微信号。
    """

    user_id: str = Field(description="用户OpenID或微信号。")
