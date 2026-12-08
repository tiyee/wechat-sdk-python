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
    pri_tmpl_id: Optional[str] = Field(
        None,
        alias="priTmplId",
        description="添加至帐号下的模板id，发送小程序订阅消息时所需",
    )


class GetCategoryData(BaseResponse):
    id: Optional[int] = Field(None, description="类目id，查询公共模板库时需要")
    name: Optional[str] = Field(None, description="类目的中文名")


class GetCategoryResponse(BaseResponse):
    data: Optional[list[GetCategoryData]] = Field(None, description="类目列表")


class GetPubNewTemplateKeywordsData(BaseResponse):
    kid: Optional[JSONNumber] = Field(None, description="关键词 id，选用模板时需要")
    name: Optional[str] = Field(None, description="关键词内容")
    example: Optional[str] = Field(None, description="关键词内容对应的示例")
    rule: Optional[str] = Field(None, description="参数类型")


class GetPubNewTemplateKeywordsResponse(BaseResponse):
    count: Optional[int] = Field(None, description="模版标题列表总数")
    data: Optional[list[GetPubNewTemplateKeywordsData]] = Field(
        None, description="关键词列表"
    )


class GetPubNewTemplateTitlesData(BaseResponse):
    tid: Optional[JSONNumber] = Field(None, description="模版标题 id")
    title: Optional[str] = Field(None, description="模版标题")
    type: Optional[int] = Field(
        None, description="模版类型，2 为一次性订阅，3 为长期订阅"
    )
    category_id: Optional[Union[JSONNumber, str]] = Field(
        None, alias="categoryId", description="模版所属类目 id"
    )


class GetPubNewTemplateTitlesResponse(BaseResponse):
    count: Optional[int] = Field(None, description="模版标题列表总数")
    data: Optional[list[GetPubNewTemplateTitlesData]] = Field(
        None, description="模板标题列表"
    )


class GetWxaPubNewTemplateDataKeywordEnumValueList(BaseResponse):
    keyword_code: Optional[str] = Field(
        None, alias="keywordCode", description="枚举参数的 key"
    )
    enum_value_list: Optional[list[str]] = Field(
        None, alias="enumValueList", description="枚举参数值范围列表"
    )


class GetWxaPubNewTemplateData(BaseResponse):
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
    data: Optional[list[GetWxaPubNewTemplateData]] = Field(None, description="模板列表")


class AddWxaNewTemplateRequest(BaseRequest):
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
    pri_tmpl_id: str = Field(alias="priTmplId", description="要删除的模板id。")


class SendNewSubscribeMsgRequest(BaseRequest):
    to_user: str = Field(alias="touser", description="接收者（用户）的 openid。")
    template_id: str = Field(description="所需下发的订阅模板id。")
    data: JSONObject = Field(
        description='按所选模板的关键词名传入对象，每个关键词包含 value 字段。例如 ``{"phrase3": {"value": "审核通过"}}``。'
    )
    page: Optional[str] = Field(
        None, description="点击模板卡片后的跳转页面，仅限本小程序内的页面。"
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
    mini_program: Optional[JSONObject] = Field(
        None, alias="miniprogram", description="消息关联的小程序信息。"
    )
    client_msg_id: Optional[str] = Field(None, description="调用方生成的消息标识。")
