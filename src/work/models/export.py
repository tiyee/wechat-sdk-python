"""企业微信数据导出的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, StatusResponse


class DepartmentBody(TypedDict, total=False):
    """导出部门的 JSON 业务字段.

    Attributes:
        encoding_aes_key: 回调消息加密密钥。协议字段为 encoding_aeskey。
        block_size: 分块大小。
    """

    encoding_aes_key: Required[Annotated[str, Field(alias="encoding_aeskey")]]
    block_size: int


class DepartmentResponse(StatusResponse):
    """导出部门的返回字段.

    Attributes:
        job_id: 任务ID，可通过获取导出结果接口查询任务结果。协议字段为 jobid。
    """

    job_id: JSONValue = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


class GetResultResponse(StatusResponse):
    """获取导出结果的返回字段.

    Attributes:
        status: 任务状态:0-未处理，1-处理中，2-完成，3-异常失败。
        data_list: 数据文件列表。
    """

    status: JSONValue = Field(
        None, description="任务状态:0-未处理，1-处理中，2-完成，3-异常失败"
    )
    data_list: JSONValue = Field(None, description="数据文件列表")


class SimpleUserBody(TypedDict, total=False):
    """导出成员的 JSON 业务字段.

    Attributes:
        encoding_aes_key: 回调消息加密密钥。协议字段为 encoding_aeskey。
        block_size: 分块大小。
    """

    encoding_aes_key: Required[Annotated[str, Field(alias="encoding_aeskey")]]
    block_size: int


class SimpleUserResponse(StatusResponse):
    """导出成员的返回字段.

    Attributes:
        job_id: 任务ID，可通过获取导出结果接口查询任务结果。协议字段为 jobid。
    """

    job_id: JSONValue = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


class TagUserBody(TypedDict, total=False):
    """导出标签成员的 JSON 业务字段.

    Attributes:
        tag_id: 标签 ID。协议字段为 tagid。
        encoding_aes_key: 回调消息加密密钥。协议字段为 encoding_aeskey。
        block_size: 分块大小。
    """

    tag_id: Required[Annotated[int, Field(alias="tagid")]]
    encoding_aes_key: Required[Annotated[str, Field(alias="encoding_aeskey")]]
    block_size: int


class TagUserResponse(StatusResponse):
    """导出标签成员的返回字段.

    Attributes:
        job_id: 任务ID，可通过获取导出结果接口查询任务结果。协议字段为 jobid。
    """

    job_id: JSONValue = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


class UserBody(TypedDict, total=False):
    """导出成员详情的 JSON 业务字段.

    Attributes:
        encoding_aes_key: 回调消息加密密钥。协议字段为 encoding_aeskey。
        block_size: 分块大小。
    """

    encoding_aes_key: Required[Annotated[str, Field(alias="encoding_aeskey")]]
    block_size: int


class UserResponse(StatusResponse):
    """导出成员详情的返回字段.

    Attributes:
        job_id: 任务ID，可通过获取导出结果接口查询任务结果。协议字段为 jobid。
    """

    job_id: JSONValue = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


TaguserBody = TagUserBody
TaguserResponse = TagUserResponse
