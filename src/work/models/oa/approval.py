"""企业微信办公审批的数据模型."""

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class CopyTemplateResponse(StatusResponse):
    """复制/更新模板到企业的返回字段.

    Attributes:
        template_id: 企业模板id，即将服务商模板复制/更新到企业后，企业审批应用中目标模板的id ，同一个服务商模板复制到不同企业，将获得不同的模板id。
    """

    template_id: JSONValue = Field(
        None,
        description="企业模板id，即将服务商模板复制/更新到企业后，企业审批应用中目标模板的id ，同一个服务商模板复制到不同企业，将获得不同的模板id",
    )


class CreateTemplateBody(TypedDict, total=False):
    """创建审批模板的 JSON 业务字段.

    Attributes:
        template_name: 模板名称。
        template_content: 模板内容。
    """

    template_name: Required[list[JSONObject]]
    template_content: Required[JSONObject]


class CreateTemplateResponse(StatusResponse):
    """创建审批模板的返回字段.

    Attributes:
        template_id: 模版创建成功后返回的模版id。
    """

    template_id: JSONValue = Field(None, description="模版创建成功后返回的模版id")


class UpdateTemplateBody(TypedDict, total=False):
    """更新审批模板的 JSON 业务字段.

    Attributes:
        template_id: 模板 ID。
        template_name: 模板名称。
        template_content: 模板内容。
    """

    template_id: Required[str]
    template_name: Required[list[JSONObject]]
    template_content: Required[JSONObject]


CopytemplateResponse = CopyTemplateResponse


class CopyTemplateBody(TypedDict):
    """复制/更新模板到企业的请求体.

    Attributes:
        open_template_id: 开放模板 ID。
    """

    open_template_id: str
