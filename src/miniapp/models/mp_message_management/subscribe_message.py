"""小程序消息管理订阅消息的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
)
from ....core.models import StatusResponse as StatusResponse
from ....core.models.account import (
    TemplateKeywordsParams as TemplateKeywordsParams,
)
from ....core.models.account import (
    TemplateTitlesParams as TemplateTitlesParams,
)


class AddWxaNewTemplateResponse(BaseResponse):
    """选用模板的响应数据.

    Attributes:
        pri_tmpl_id: 添加至帐号下的模板id，发送小程序订阅消息时所需。协议字段为 priTmplId。
    """

    pri_tmpl_id: Optional[str] = Field(
        None,
        alias="priTmplId",
        description="添加至帐号下的模板id，发送小程序订阅消息时所需",
    )


class GetCategoryData(BaseResponse):
    """类目条目.

    Attributes:
        id: 类目id，查询公共模板库时需要。
        name: 类目的中文名。
    """

    id: Optional[int] = Field(None, description="类目id，查询公共模板库时需要")
    name: Optional[str] = Field(None, description="类目的中文名")


class GetCategoryResponse(BaseResponse):
    """获取类目的响应数据.

    Attributes:
        data: 类目列表。
    """

    data: Optional[list[GetCategoryData]] = Field(None, description="类目列表")


class GetPubNewTemplateKeywordsData(BaseResponse):
    """关键词条目.

    Attributes:
        kid: 关键词 id，选用模板时需要。
        name: 关键词内容。
        example: 关键词内容对应的示例。
        rule: 参数类型。
    """

    kid: Optional[JSONNumber] = Field(None, description="关键词 id，选用模板时需要")
    name: Optional[str] = Field(None, description="关键词内容")
    example: Optional[str] = Field(None, description="关键词内容对应的示例")
    rule: Optional[str] = Field(None, description="参数类型")


class GetPubNewTemplateKeywordsResponse(BaseResponse):
    """获取模板中的关键词的响应数据.

    Attributes:
        count: 模版标题列表总数。
        data: 关键词列表。
    """

    count: Optional[int] = Field(None, description="模版标题列表总数")
    data: Optional[list[GetPubNewTemplateKeywordsData]] = Field(
        None, description="关键词列表"
    )


class GetPubNewTemplateTitlesData(BaseResponse):
    """模板标题条目.

    Attributes:
        tid: 模版标题 id。
        title: 模版标题。
        type: 模版类型，2 为一次性订阅，3 为长期订阅。
        category_id: 模版所属类目 id。协议字段为 categoryId。
    """

    tid: Optional[JSONNumber] = Field(None, description="模版标题 id")
    title: Optional[str] = Field(None, description="模版标题")
    type: Optional[int] = Field(
        None, description="模版类型，2 为一次性订阅，3 为长期订阅"
    )
    category_id: Optional[Union[JSONNumber, str]] = Field(
        None, alias="categoryId", description="模版所属类目 id"
    )


class GetPubNewTemplateTitlesResponse(BaseResponse):
    """获取类目下的公共模板的响应数据.

    Attributes:
        count: 模版标题列表总数。
        data: 模板标题列表。
    """

    count: Optional[int] = Field(None, description="模版标题列表总数")
    data: Optional[list[GetPubNewTemplateTitlesData]] = Field(
        None, description="模板标题列表"
    )


class GetUserNotifyNotifyInfo(BaseResponse):
    """卡片状态的字段.

    Attributes:
        notify_type: 卡片id。
        content_json: 上次有效推送的卡片状态与状态相关字段，没推送过为空字符串。
        code_state: code 状态：0 正常。
        code_expire_time: code 过期时间，秒级时间戳。
    """

    notify_type: Optional[int] = Field(None, description="卡片id")
    content_json: Optional[str] = Field(
        None, description="上次有效推送的卡片状态与状态相关字段，没推送过为空字符串"
    )
    code_state: Optional[int] = Field(None, description="code 状态：0 正常")
    code_expire_time: Optional[int] = Field(
        None, description="code 过期时间，秒级时间戳"
    )


class GetUserNotifyResponse(BaseResponse):
    """查询服务卡片状态的响应数据.

    Attributes:
        notify_info: 卡片状态。
    """

    notify_info: Optional[GetUserNotifyNotifyInfo] = Field(None, description="卡片状态")


class GetWxaPubNewTemplateDataKeywordEnumValueList(BaseResponse):
    """枚举参数值范围条目.

    Attributes:
        keyword_code: 枚举参数的 key。协议字段为 keywordCode。
        enum_value_list: 枚举参数值范围列表。协议字段为 enumValueList。
    """

    keyword_code: Optional[str] = Field(
        None, alias="keywordCode", description="枚举参数的 key"
    )
    enum_value_list: Optional[list[str]] = Field(
        None, alias="enumValueList", description="枚举参数值范围列表"
    )


class GetWxaPubNewTemplateData(BaseResponse):
    """模板条目.

    Attributes:
        pri_tmpl_id: 添加至帐号下的模板 id，发送小程序订阅消息时所需。协议字段为 priTmplId。
        title: 模版标题。
        content: 模版内容。
        example: 模板内容示例。
        type: 模版类型，2 为一次性订阅，3 为长期订阅。
        keyword_enum_value_list: 枚举参数值范围。协议字段为 keywordEnumValueList。
    """

    pri_tmpl_id: Optional[str] = Field(
        None,
        alias="priTmplId",
        description="添加至帐号下的模板 id，发送小程序订阅消息时所需",
    )
    title: Optional[str] = Field(None, description="模版标题")
    content: Optional[str] = Field(None, description="模版内容")
    example: Optional[str] = Field(None, description="模板内容示例")
    type: Optional[int] = Field(
        None, description="模版类型，2 为一次性订阅，3 为长期订阅"
    )
    keyword_enum_value_list: Optional[
        list[GetWxaPubNewTemplateDataKeywordEnumValueList]
    ] = Field(None, alias="keywordEnumValueList", description="枚举参数值范围")


class GetWxaPubNewTemplateResponse(BaseResponse):
    """获取已有模板列表的响应数据.

    Attributes:
        data: 模板列表。
    """

    data: Optional[list[GetWxaPubNewTemplateData]] = Field(None, description="模板列表")


class AddWxaNewTemplateRequest(BaseRequest):
    """选用模板的请求参数.

    Attributes:
        tid: 模板标题 id，可通过接口获取，也可登录小程序后台查看获取。
        kid_list: 开发者自行组合好的模板关键词列表，关键词顺序可以自由搭配（例如 [3,5,4] 或 [4,5,3]），最多支持5个，最少2个关键词组合。协议字段为 kidList。
        scene_desc: 服务场景描述，15个字以内。协议字段为 sceneDesc。
    """

    tid: str = Field(
        description="模板标题 id，可通过接口获取，也可登录小程序后台查看获取。"
    )
    kid_list: List[int] = Field(
        alias="kidList",
        min_length=2,
        max_length=5,
        description="开发者自行组合好的模板关键词列表，关键词顺序可以自由搭配（例如 [3,5,4] 或 [4,5,3]），最多支持5个，最少2个关键词组合。",
    )
    scene_desc: str = Field(
        alias="sceneDesc", max_length=15, description="服务场景描述，15个字以内。"
    )


class DelWxaNewTemplateRequest(BaseRequest):
    """删除模板的请求参数.

    Attributes:
        pri_tmpl_id: 要删除的模板id。协议字段为 priTmplId。
    """

    pri_tmpl_id: str = Field(alias="priTmplId", description="要删除的模板id。")


class GetUserNotifyRequest(BaseRequest):
    """查询服务卡片状态的请求参数.

    Attributes:
        open_id: 用户身份标识符。协议字段为 openid。
        notify_code: 动态更新令牌。
        notify_type: 卡片id。
    """

    open_id: str = Field(alias="openid", description="用户身份标识符。")
    notify_code: str = Field(description="动态更新令牌。")
    notify_type: int = Field(description="卡片id。")


class SendMessageRequest(BaseRequest):
    """发送订阅消息的请求参数.

    Attributes:
        template_id: 所需下发的订阅模板id。
        page: 点击模板卡片后的跳转页面，仅限本小程序内的页面。
        to_user: 接收者（用户）的 openid。协议字段为 touser。
        data: 按所选模板的关键词名传入对象，每个关键词包含 value 字段。例如 ``{"phrase3": {"value": "审核通过"}}``。
        mini_program_state: 跳转小程序类型：developer为开发版。协议字段为 miniprogram_state。
        lang: 进入小程序查看”的语言类型，支持zh_CN(简体中文)、en_US(英文)、zh_HK(繁体中文)、zh_TW(繁体中文)，默认为zh_CN。
    """

    template_id: str = Field(description="所需下发的订阅模板id。")
    page: Optional[str] = Field(
        None, description="点击模板卡片后的跳转页面，仅限本小程序内的页面。"
    )
    to_user: str = Field(alias="touser", description="接收者（用户）的 openid。")
    data: JSONObject = Field(
        description='按所选模板的关键词名传入对象，每个关键词包含 value 字段。例如 ``{"phrase3": {"value": "审核通过"}}``。'
    )
    mini_program_state: Optional[str] = Field(
        None,
        alias="miniprogram_state",
        description="跳转小程序类型：developer为开发版。",
    )
    lang: Optional[str] = Field(
        "zh_CN",
        description="进入小程序查看”的语言类型，支持zh_CN(简体中文)、en_US(英文)、zh_HK(繁体中文)、zh_TW(繁体中文)，默认为zh_CN。",
    )


class SetUserNotifyRequest(BaseRequest):
    """激活与更新服务卡片的请求参数.

    Attributes:
        open_id: 用户身份标识符。协议字段为 openid。
        notify_type: 卡片id。
        notify_code: 动态更新令牌。
        content_json: 卡片状态及业务字段组成的 JSON 字符串。cur_status 和其余字段的取值按卡片模板定义。
        check_json: 使用微信支付订单号激活卡片时必填的 JSON 字符串。pay_amount 和 pay_time 均为无符号整数，分别为支付金额和秒级支付时间戳。可选 pay_channel 为 0（普通微信支付）或 1001（支付分）。
    """

    open_id: str = Field(alias="openid", description="用户身份标识符。")
    notify_type: int = Field(description="卡片id。")
    notify_code: str = Field(description="动态更新令牌。")
    content_json: str = Field(
        description="卡片状态及业务字段组成的 JSON 字符串。cur_status 和其余字段的取值按卡片模板定义。"
    )
    check_json: Optional[str] = Field(
        None,
        description="使用微信支付订单号激活卡片时必填的 JSON 字符串。pay_amount 和 pay_time 均为无符号整数，分别为支付金额和秒级支付时间戳。可选 pay_channel 为 0（普通微信支付）或 1001（支付分）。",
    )


class SetUserNotifyExtRequest(BaseRequest):
    """更新服务卡片扩展信息的请求参数.

    Attributes:
        open_id: 用户身份标识符。协议字段为 openid。
        notify_type: 卡片id。
        notify_code: 动态更新令牌。
        ext_json: 扩展信息，不同卡片的定义不同，可在文中（1.1中各模版定义链接）中查阅。
    """

    open_id: str = Field(alias="openid", description="用户身份标识符。")
    notify_type: int = Field(description="卡片id。")
    notify_code: str = Field(description="动态更新令牌。")
    ext_json: str = Field(
        description="扩展信息，不同卡片的定义不同，可在文中（1.1中各模版定义链接）中查阅。"
    )
