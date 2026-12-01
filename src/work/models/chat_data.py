from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.work.models.multipart import MediaUploadResponse as MediaUploadResponse


class AsyncProgramResultBody(TypedDict, total=False):
    """获取专区程序任务结果的 JSON 业务字段。"""

    job_id: Required[Annotated[JSONValue, Field(alias="jobid")]]


class AsyncProgramResultResponse(StatusResponse):
    """获取专区程序任务结果的返回字段。"""

    response_err_code: JSONValue = Field(
        None, alias="response_errcode", description="上报异步任务结果中上报的errcode"
    )
    response_data: JSONValue = Field(None, description="上报异步任务结果中上报的result")


class AsyncProgramTaskBody(TypedDict, total=False):
    """创建专区程序调用任务的 JSON 业务字段。"""

    program_id: Required[JSONValue]
    ability_id: Required[JSONValue]
    request_data: Required[JSONValue]


class AsyncProgramTaskResponse(StatusResponse):
    """创建专区程序调用任务的返回字段。"""

    job_id: JSONValue = Field(None, alias="jobid", description="任务id")


class CheckDebugModeBody(TypedDict, total=False):
    """获取专区调试模式状态的 JSON 业务字段。"""

    program_id: Required[JSONValue]


class CheckDebugModeResponse(StatusResponse):
    """获取专区调试模式状态的返回字段。"""

    debug_mode_status: JSONValue = Field(
        None, description="程序当前的调试模式状态，1为关闭，2为开启"
    )


class CloseDebugModeBody(TypedDict, total=False):
    """关闭专区调试模式的 JSON 业务字段。"""

    program_id: Required[JSONValue]


class GetAuthUserListBody(TypedDict, total=False):
    """获取会话存档授权成员列表的 JSON 业务字段。"""

    cursor: str
    limit: JSONValue


class GetAuthUserListResponse(StatusResponse):
    """获取会话存档授权成员列表的返回字段。"""

    auth_user_list: JSONValue = Field(None, description="生效成员列表，详见**AuthUser")
    next_cursor: Optional[str] = Field(
        None, description="下一次查询时使用，将值填到请求包的cursor字段中"
    )
    has_more: JSONValue = Field(None, description="是否还有更多未拉取的数据，1：是")


class GetCorpAuthInfoResponse(StatusResponse):
    """获取数据与智能专区授权信息的返回字段。"""

    auth_edition_list: JSONValue = Field(None, description="企业授权的会话版本")


class GetHideSensitiveInfoConfigBody(TypedDict, total=False):
    """获取成员会话组件敏感信息隐藏配置的 JSON 业务字段。"""

    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]


class GetHideSensitiveInfoConfigResponse(StatusResponse):
    """获取成员会话组件敏感信息隐藏配置的返回字段。"""

    config: JSONValue = Field(None, description="敏感信息隐藏配置，详见Config结构说明")


class GetLogLevelBody(TypedDict, total=False):
    """获取当前日志打印级别的 JSON 业务字段。"""

    program_id: Required[str]


class GetLogLevelResponse(StatusResponse):
    """获取当前日志打印级别的返回字段。"""

    log_level: Optional[int] = Field(None, description="日志级别")


class OpenDebugModeBody(TypedDict, total=False):
    """开启专区调试模式的 JSON 业务字段。"""

    program_id: Required[JSONValue]
    debug_token: Required[JSONValue]


class SetHideSensitiveInfoConfigBody(TypedDict, total=False):
    """设置成员会话组件敏感信息隐藏配置的 JSON 业务字段。"""

    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]
    config: Required[JSONObject]


class SetLogLevelBody(TypedDict, total=False):
    """设置日志打印级别的 JSON 业务字段。"""

    program_id: Required[str]
    log_level: Required[int]


class SetPublicKeyBody(TypedDict, total=False):
    """设置公钥的 JSON 业务字段。"""

    public_key: Required[JSONValue]
    public_key_ver: Required[JSONValue]


class SetReceiveCallbackBody(TypedDict, total=False):
    """设置专区接收回调事件的 JSON 业务字段。"""

    program_id: Required[JSONValue]


class SyncCallProgramBody(TypedDict, total=False):
    """应用同步调用专区程序的 JSON 业务字段。"""

    program_id: Required[JSONValue]
    ability_id: Required[JSONValue]
    notify_id: JSONValue
    request_data: Required[JSONValue]


class SyncCallProgramResponse(StatusResponse):
    """应用同步调用专区程序的返回字段。"""

    response_data: JSONValue = Field(
        None,
        description="专区程序的输出结果，为自定义的JSON字符串，要求与管理端配置的**输出协议**格式匹配，如需使用专区程序示例，请留意Java版本的demo没有在输出的response_data内包裹一层output对象",
    )


GetHideSensitiveinfoConfigBody = GetHideSensitiveInfoConfigBody
GetHideSensitiveinfoConfigResponse = GetHideSensitiveInfoConfigResponse
SetHideSensitiveinfoConfigBody = SetHideSensitiveInfoConfigBody
