from typing import List, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class MiniProgramFields(RequestFields, total=False):
    appid: Optional[str]
    pagepath: Optional[str]


class AddTemplateResponse(BaseResponse):
    template_id: Optional[str] = Field(None, description="模板ID")


class GetAllTemplatesTemplateList(BaseResponse):
    template_id: Optional[str] = Field(None, description="模板ID")
    title: Optional[str] = Field(None, description="模板标题")
    primary_industry: Optional[str] = Field(None, description="模板所属行业的一级行业")
    deputy_industry: Optional[str] = Field(None, description="模板所属行业的二级行业")
    content: Optional[str] = Field(None, description="模板内容")
    example: Optional[str] = Field(None, description="模板示例")


class GetAllTemplatesResponse(BaseResponse):
    template_list: Optional[list[GetAllTemplatesTemplateList]] = Field(
        None, description="模版列表"
    )


class GetIndustryPrimaryIndustry(BaseResponse):
    first_class: Optional[str] = Field(None, description="一级类目")
    second_class: Optional[str] = Field(None, description="二级类目")


class GetIndustrySecondaryIndustry(BaseResponse):
    first_class: Optional[str] = Field(None, description="一级类目")
    second_class: Optional[str] = Field(None, description="二级类目")


class GetIndustryResponse(BaseResponse):
    primary_industry: Optional[GetIndustryPrimaryIndustry] = Field(
        None, description="账号设置的主营行业"
    )
    secondary_industry: Optional[GetIndustrySecondaryIndustry] = Field(
        None, description="账号设置的副营行业"
    )


class QueryBlockTmplMsgMsgInfo(BaseResponse):
    id: Optional[Union[str, int]] = Field(
        None, description="记录唯一ID，用于多次查询的largest_id"
    )
    tmpl_msg_id: Optional[str] = Field(None, description="被拦截的模板消息id")
    title: Optional[str] = Field(None, description="模板消息的标题")
    content: Optional[str] = Field(None, description="模板消息的内容")
    send_timestamp: Optional[int] = Field(None, description="下发的时间戳")
    open_id: Optional[str] = Field(
        None, alias="openid", description="下发目标用户的openid"
    )


class QueryBlockTmplMsgResponse(BaseResponse):
    msg_info: Optional[QueryBlockTmplMsgMsgInfo] = Field(
        None, alias="msginfo", description="消息信息"
    )


class SendTemplateMessageResponse(BaseResponse):
    msg_id: Optional[JSONNumber] = Field(None, alias="msgid", description="消息id")


class AddTemplateRequest(BaseRequest):
    template_id_short: str = Field(
        description="模板库中模板的编号，有“TM”和“OPENTMTM”等形式,对于类目模板，为纯数字ID。"
    )
    keyword_name_list: List[str] = Field(
        description="选用的类目模板的关键词,按顺序传入,如果为空，或者关键词不在模板库中，会返回40246错误码。"
    )


class DeleteTemplateRequest(BaseRequest):
    template_id: str = Field(description="公众账号下模板消息ID, 包括类目模板ID。")


class QueryBlockTmplMsgRequest(BaseRequest):
    tmpl_msg_id: str = Field(description="被拦截的模板消息id。")
    largest_id: int = Field(description="上一页查询结果最大的id，用于翻页，第一次传0。")
    limit: int = Field(le=100, description="单页查询的大小，最大100。")


class SendTemplateMessageRequest(BaseRequest):
    to_user: str = Field(alias="touser", description="接收者（用户）的 openid。")
    template_id: str = Field(description="所需下发的订阅模板id。")
    url: Optional[str] = Field(
        None,
        description="模板跳转链接（海外账号没有跳转能力,url 和 miniprogram 同时不填，无跳转，url 和 miniprogram 同时填写，优先跳转小程序）。",
    )
    mini_program: Optional[RequestObject[MiniProgramFields]] = Field(
        None,
        alias="miniprogram",
        description="跳转小程序时填写（url 和 miniprogram 同时不填，无跳转，page 和 miniprogram 同时填写，优先跳转小程序）。",
    )
    data: JSONObject = Field(description="模板内容。")
    client_msg_id: Optional[str] = Field(None, description="防重入id。")


class SetIndustryRequest(BaseRequest):
    industry_id1: str = Field(description="公众号模板消息所属行业编号。")
    industry_id2: str = Field(description="公众号模板消息所属行业编号。")
