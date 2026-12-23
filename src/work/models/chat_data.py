"""企业微信会话内容的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse
from .multipart import (
    MediaUploadResponse as MediaUploadResponse,
)


class AsyncProgramResultBody(TypedDict, total=False):
    """获取专区程序任务结果的 JSON 业务字段.

    Attributes:
        job_id: 任务 ID。协议字段为 jobid。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class AsyncProgramResultResponse(StatusResponse):
    """获取专区程序任务结果的返回字段.

    Attributes:
        response_err_code: 上报异步任务结果中上报的errcode。协议字段为 response_errcode。
        response_data: 上报异步任务结果中上报的result。
    """

    response_err_code: JSONValue = Field(
        None, alias="response_errcode", description="上报异步任务结果中上报的errcode"
    )
    response_data: JSONValue = Field(None, description="上报异步任务结果中上报的result")


class AsyncProgramTaskBody(TypedDict, total=False):
    """创建专区程序调用任务的 JSON 业务字段.

    Attributes:
        program_id: 节目 ID。
        ability_id: 能力 ID。
        request_data: 请求数据。
    """

    program_id: Required[str]
    ability_id: Required[str]
    request_data: Required[JSONValue]


class AsyncProgramTaskResponse(StatusResponse):
    """创建专区程序调用任务的返回字段.

    Attributes:
        job_id: 任务id。协议字段为 jobid。
    """

    job_id: JSONValue = Field(None, alias="jobid", description="任务id")


class CheckDebugModeBody(TypedDict, total=False):
    """获取专区调试模式状态的 JSON 业务字段.

    Attributes:
        program_id: 节目 ID。
    """

    program_id: Required[str]


class CheckDebugModeResponse(StatusResponse):
    """获取专区调试模式状态的返回字段.

    Attributes:
        debug_mode_status: 程序当前的调试模式状态，1为关闭，2为开启。
    """

    debug_mode_status: JSONValue = Field(
        None, description="程序当前的调试模式状态，1为关闭，2为开启"
    )


class CloseDebugModeBody(TypedDict, total=False):
    """关闭专区调试模式的 JSON 业务字段.

    Attributes:
        program_id: 节目 ID。
    """

    program_id: Required[str]


class GetAuthUserListBody(TypedDict, total=False):
    """获取会话存档授权成员列表的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    cursor: str
    limit: int


class GetAuthUserListResponse(StatusResponse):
    """获取会话存档授权成员列表的返回字段.

    Attributes:
        auth_user_list: 生效成员列表，详见**AuthUser。
        next_cursor: 下一次查询时使用，将值填到请求包的cursor字段中。
        has_more: 是否还有更多未拉取的数据，1：是。
    """

    auth_user_list: JSONValue = Field(None, description="生效成员列表，详见**AuthUser")
    next_cursor: Optional[str] = Field(
        None, description="下一次查询时使用，将值填到请求包的cursor字段中"
    )
    has_more: JSONValue = Field(None, description="是否还有更多未拉取的数据，1：是")


class GetCorpAuthInfoResponse(StatusResponse):
    """获取数据与智能专区授权信息的返回字段.

    Attributes:
        auth_edition_list: 企业授权的会话版本。
    """

    auth_edition_list: JSONValue = Field(None, description="企业授权的会话版本")


class GetHideSensitiveInfoConfigBody(TypedDict, total=False):
    """获取成员会话组件敏感信息隐藏配置的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetHideSensitiveInfoConfigResponse(StatusResponse):
    """获取成员会话组件敏感信息隐藏配置的返回字段.

    Attributes:
        config: 敏感信息隐藏配置，详见Config结构说明。
    """

    config: JSONValue = Field(None, description="敏感信息隐藏配置，详见Config结构说明")


class GetLogLevelBody(TypedDict, total=False):
    """获取当前日志打印级别的 JSON 业务字段.

    Attributes:
        program_id: 节目 ID。
    """

    program_id: Required[str]


class GetLogLevelResponse(StatusResponse):
    """获取当前日志打印级别的返回字段.

    Attributes:
        log_level: 日志级别。
    """

    log_level: Optional[int] = Field(None, description="日志级别")


class OpenDebugModeBody(TypedDict, total=False):
    """开启专区调试模式的 JSON 业务字段.

    Attributes:
        program_id: 节目 ID。
        debug_token: 调试凭证。
    """

    program_id: Required[str]
    debug_token: Required[str]


class SetHideSensitiveInfoConfigBody(TypedDict, total=False):
    """设置成员会话组件敏感信息隐藏配置的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        config: 配置内容。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    config: Required[JSONObject]


class SetLogLevelBody(TypedDict, total=False):
    """设置日志打印级别的 JSON 业务字段.

    Attributes:
        program_id: 节目 ID。
        log_level: 日志级别。
    """

    program_id: Required[str]
    log_level: Required[int]


class SetPublicKeyBody(TypedDict, total=False):
    """设置公钥的 JSON 业务字段.

    Attributes:
        public_key: 平台公钥。
        public_key_ver: 公钥版本。
    """

    public_key: Required[str]
    public_key_ver: Required[int]


class SetReceiveCallbackBody(TypedDict, total=False):
    """设置专区接收回调事件的 JSON 业务字段.

    Attributes:
        program_id: 节目 ID。
    """

    program_id: Required[str]


class SyncCallProgramBody(TypedDict, total=False):
    """应用同步调用专区程序的 JSON 业务字段.

    Attributes:
        program_id: 节目 ID。
        ability_id: 能力 ID。
        notify_id: 通知 ID。
        request_data: 请求数据。
    """

    program_id: Required[str]
    ability_id: Required[str]
    notify_id: str
    request_data: Required[JSONValue]


class SyncCallProgramResponse(StatusResponse):
    """应用同步调用专区程序的返回字段.

    Attributes:
        response_data: 专区程序的输出结果，为自定义的JSON字符串，要求与管理端配置的**输出协议**格式匹配，如需使用专区程序示例，请留意Java版本的demo没有在输出的response_data内包裹一层output对象。
    """

    response_data: JSONValue = Field(
        None,
        description="专区程序的输出结果，为自定义的JSON字符串，要求与管理端配置的**输出协议**格式匹配，如需使用专区程序示例，请留意Java版本的demo没有在输出的response_data内包裹一层output对象",
    )


GetHideSensitiveinfoConfigBody = GetHideSensitiveInfoConfigBody
GetHideSensitiveinfoConfigResponse = GetHideSensitiveInfoConfigResponse
SetHideSensitiveinfoConfigBody = SetHideSensitiveInfoConfigBody
