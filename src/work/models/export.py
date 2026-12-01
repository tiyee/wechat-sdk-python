from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class DepartmentBody(TypedDict, total=False):
    """导出部门的 JSON 业务字段。"""

    encoding_aes_key: Required[Annotated[JSONValue, Field(alias="encoding_aeskey")]]
    block_size: JSONValue


class DepartmentResponse(StatusResponse):
    """导出部门的返回字段。"""

    job_id: JSONValue = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


class GetResultResponse(StatusResponse):
    """获取导出结果的返回字段。"""

    status: JSONValue = Field(
        None, description="任务状态:0-未处理，1-处理中，2-完成，3-异常失败"
    )
    data_list: JSONValue = Field(None, description="数据文件列表")


class SimpleUserBody(TypedDict, total=False):
    """导出成员的 JSON 业务字段。"""

    encoding_aes_key: Required[Annotated[JSONValue, Field(alias="encoding_aeskey")]]
    block_size: JSONValue


class SimpleUserResponse(StatusResponse):
    """导出成员的返回字段。"""

    job_id: JSONValue = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


class TagUserBody(TypedDict, total=False):
    """导出标签成员的 JSON 业务字段。"""

    tag_id: Required[Annotated[JSONValue, Field(alias="tagid")]]
    encoding_aes_key: Required[Annotated[JSONValue, Field(alias="encoding_aeskey")]]
    block_size: JSONValue


class TagUserResponse(StatusResponse):
    """导出标签成员的返回字段。"""

    job_id: JSONValue = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


class UserBody(TypedDict, total=False):
    """导出成员详情的 JSON 业务字段。"""

    encoding_aes_key: Required[Annotated[JSONValue, Field(alias="encoding_aeskey")]]
    block_size: JSONValue


class UserResponse(StatusResponse):
    """导出成员详情的返回字段。"""

    job_id: JSONValue = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


TaguserBody = TagUserBody
TaguserResponse = TagUserResponse
