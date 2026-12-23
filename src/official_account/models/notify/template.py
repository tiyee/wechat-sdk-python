"""公众号通知模板消息的数据模型."""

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
    """小程序页面和跳转参数.

    Attributes:
        appid: 应用 AppID。
        pagepath: 小程序页面路径。
    """

    appid: Optional[str]
    pagepath: Optional[str]


class AddTemplateResponse(BaseResponse):
    """从类目或行业模板库选用模板并获取模板 ID的响应数据.

    Attributes:
        template_id: 模板ID。
    """

    template_id: Optional[str] = Field(None, description="模板ID")


class GetAllTemplatesTemplateList(BaseResponse):
    """模版条目.

    Attributes:
        template_id: 模板ID。
        title: 模板标题。
        primary_industry: 模板所属行业的一级行业。
        deputy_industry: 模板所属行业的二级行业。
        content: 模板内容。
        example: 模板示例。
    """

    template_id: Optional[str] = Field(None, description="模板ID")
    title: Optional[str] = Field(None, description="模板标题")
    primary_industry: Optional[str] = Field(None, description="模板所属行业的一级行业")
    deputy_industry: Optional[str] = Field(None, description="模板所属行业的二级行业")
    content: Optional[str] = Field(None, description="模板内容")
    example: Optional[str] = Field(None, description="模板示例")


class GetAllTemplatesResponse(BaseResponse):
    """列出当前账号已选用的消息模板的响应数据.

    Attributes:
        template_list: 模版列表。
    """

    template_list: Optional[list[GetAllTemplatesTemplateList]] = Field(
        None, description="模版列表"
    )


class GetIndustryPrimaryIndustry(BaseResponse):
    """账号设置的主营行业的字段.

    Attributes:
        first_class: 一级类目。
        second_class: 二级类目。
    """

    first_class: Optional[str] = Field(None, description="一级类目")
    second_class: Optional[str] = Field(None, description="二级类目")


class GetIndustrySecondaryIndustry(BaseResponse):
    """账号设置的副营行业的字段.

    Attributes:
        first_class: 一级类目。
        second_class: 二级类目。
    """

    first_class: Optional[str] = Field(None, description="一级类目")
    second_class: Optional[str] = Field(None, description="二级类目")


class GetIndustryResponse(BaseResponse):
    """查询服务号为模板消息设置的所属行业的响应数据.

    Attributes:
        primary_industry: 账号设置的主营行业。
        secondary_industry: 账号设置的副营行业。
    """

    primary_industry: Optional[GetIndustryPrimaryIndustry] = Field(
        None, description="账号设置的主营行业"
    )
    secondary_industry: Optional[GetIndustrySecondaryIndustry] = Field(
        None, description="账号设置的副营行业"
    )


class QueryBlockTmplMsgMsgInfo(BaseResponse):
    """消息信息.

    Attributes:
        id: 记录唯一ID，用于多次查询的largest_id。
        tmpl_msg_id: 被拦截的模板消息id。
        title: 模板消息的标题。
        content: 模板消息的内容。
        send_timestamp: 下发的时间戳。
        open_id: 下发目标用户的openid。
    """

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
    """查询被微信拦截的模板消息记录的响应数据.

    Attributes:
        msg_info: 消息信息。协议字段为 msginfo。
    """

    msg_info: Optional[QueryBlockTmplMsgMsgInfo] = Field(
        None, alias="msginfo", description="消息信息"
    )


class SendTemplateMessageResponse(BaseResponse):
    """按指定模板和字段值向用户发送服务号模板消息的响应数据.

    Attributes:
        msg_id: 消息id。协议字段为 msgid。
    """

    msg_id: Optional[JSONNumber] = Field(None, alias="msgid", description="消息id")


class AddTemplateRequest(BaseRequest):
    """从类目或行业模板库选用模板并获取模板 ID的请求参数.

    Attributes:
        template_id_short: 模板库中模板的编号，有“TM”和“OPENTMTM”等形式,对于类目模板，为纯数字ID。
        keyword_name_list: 选用的类目模板的关键词,按顺序传入,如果为空，或者关键词不在模板库中，会返回40246错误码。
    """

    template_id_short: str = Field(
        description="模板库中模板的编号，有“TM”和“OPENTMTM”等形式,对于类目模板，为纯数字ID。"
    )
    keyword_name_list: List[str] = Field(
        description="选用的类目模板的关键词,按顺序传入,如果为空，或者关键词不在模板库中，会返回40246错误码。"
    )


class DeleteTemplateRequest(BaseRequest):
    """根据模板 ID 删除账号已选用的消息模板的请求参数.

    Attributes:
        template_id: 公众账号下模板消息ID, 包括类目模板ID。
    """

    template_id: str = Field(description="公众账号下模板消息ID, 包括类目模板ID。")


class QueryBlockTmplMsgRequest(BaseRequest):
    """查询被微信拦截的模板消息记录的请求参数.

    Attributes:
        tmpl_msg_id: 被拦截的模板消息id。
        largest_id: 上一页查询结果最大的id，用于翻页，第一次传0。
        limit: 单页查询的大小，最大100。
    """

    tmpl_msg_id: str = Field(description="被拦截的模板消息id。")
    largest_id: int = Field(description="上一页查询结果最大的id，用于翻页，第一次传0。")
    limit: int = Field(le=100, description="单页查询的大小，最大100。")


class SendTemplateMessageRequest(BaseRequest):
    """按指定模板和字段值向用户发送服务号模板消息的请求参数.

    Attributes:
        to_user: 接收者（用户）的 openid。协议字段为 touser。
        template_id: 所需下发的订阅模板id。
        url: 模板跳转链接（海外账号没有跳转能力,url 和 miniprogram 同时不填，无跳转，url 和 miniprogram 同时填写，优先跳转小程序）。
        mini_program: 跳转小程序时填写（url 和 miniprogram 同时不填，无跳转，page 和 miniprogram 同时填写，优先跳转小程序）。
        data: 模板内容。
        client_msg_id: 防重入id。
    """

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
    """设置服务号模板消息所属的行业的请求参数.

    Attributes:
        industry_id1: 公众号模板消息所属行业编号。
        industry_id2: 公众号模板消息所属行业编号。
    """

    industry_id1: str = Field(description="公众号模板消息所属行业编号。")
    industry_id2: str = Field(description="公众号模板消息所属行业编号。")
