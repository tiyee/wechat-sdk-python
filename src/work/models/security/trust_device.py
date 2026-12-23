"""企业微信安全可信设备的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class ApproveBody(TypedDict, total=False):
    """确认为可信设备的 JSON 业务字段.

    Attributes:
        device_code_list: 设备编码列表。
    """

    device_code_list: Required[list[str]]


class ApproveResponse(StatusResponse):
    """确认为可信设备的返回字段.

    Attributes:
        success_list: 确认成功设备code列表。
        fail_list: 确认失败设备code列表。
    """

    success_list: JSONValue = Field(None, description="确认成功设备code列表")
    fail_list: JSONValue = Field(None, description="确认失败设备code列表")


class DeleteBody(TypedDict, total=False):
    """删除设备信息的 JSON 业务字段.

    Attributes:
        type: 类型。
        device_code_list: 设备编码列表。
    """

    type: Required[int]
    device_code_list: Required[list[str]]


class GetByUserBody(TypedDict, total=False):
    """获取成员使用设备的 JSON 业务字段.

    Attributes:
        last_login_user_id: 最近登录用户 ID。协议字段为 last_login_userid。
        type: 类型。
    """

    last_login_user_id: Required[Annotated[str, Field(alias="last_login_userid")]]
    type: Required[int]


class GetByUserResponse(StatusResponse):
    """获取成员使用设备的返回字段.

    Attributes:
        device_list: 设备列表。
    """

    device_list: JSONValue = Field(None, description="device_list")


class ImportBody(TypedDict, total=False):
    """导入可信企业设备的 JSON 业务字段.

    Attributes:
        device_list: 设备列表。
    """

    device_list: Required[list[JSONObject]]


class ImportResponse(StatusResponse):
    """导入可信企业设备的返回字段.

    Attributes:
        result: 结果。
    """

    result: JSONValue = Field(None, description="result")


class ListBody(TypedDict, total=False):
    """获取设备信息的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
        type: 类型。
    """

    cursor: str
    limit: int
    type: Required[int]


class ListResponse(StatusResponse):
    """获取设备信息的返回字段.

    Attributes:
        device_list: 设备列表。
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
    """

    device_list: JSONValue = Field(None, description="device_list")
    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )


class RejectBody(TypedDict, total=False):
    """驳回可信设备申请的 JSON 业务字段.

    Attributes:
        device_code_list: 设备编码列表。
    """

    device_code_list: Required[list[str]]


class RejectResponse(StatusResponse):
    """驳回可信设备申请的返回字段.

    Attributes:
        success_list: 驳回成功设备code列表。
        fail_list: 驳回失败设备code列表。
    """

    success_list: JSONValue = Field(None, description="驳回成功设备code列表")
    fail_list: JSONValue = Field(None, description="驳回失败设备code列表")
