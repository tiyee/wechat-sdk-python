# Generated from src/work/api/chat_data.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from ...core.models import JSONValue, StatusResponse, validate_json_object
from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.chat_data import (
    AsyncProgramResultBody,
    AsyncProgramResultResponse,
    AsyncProgramTaskBody,
    AsyncProgramTaskResponse,
    CheckDebugModeBody,
    CheckDebugModeResponse,
    CloseDebugModeBody,
    GetAuthUserListBody,
    GetAuthUserListResponse,
    GetCorpAuthInfoResponse,
    GetHideSensitiveInfoConfigBody,
    GetHideSensitiveInfoConfigResponse,
    GetLogLevelBody,
    GetLogLevelResponse,
    OpenDebugModeBody,
    SetHideSensitiveInfoConfigBody,
    SetLogLevelBody,
    SetPublicKeyBody,
    SetReceiveCallbackBody,
    SyncCallProgramBody,
    SyncCallProgramResponse,
)
from ..models.multipart import MediaUploadResponse
from ..models.query import MediaTypeParams
from . import Upload, WorkAPI


class ChatDataAPI(WorkAPI):
    async def async_program_result(
        self, **fields: Unpack[AsyncProgramResultBody]
    ) -> AsyncProgramResultResponse:
        """接口英文名：async_program_result

        该接口用于获取专区程序任务结果。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AsyncProgramResultBody]
        :returns: AsyncProgramResultResponse 对象，保留微信返回的业务字段。
        :rtype: AsyncProgramResultResponse

        https://developer.work.weixin.qq.com/document/path/99966
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/async_program_result",
            json=self._checked_body(AsyncProgramResultBody, fields),
            result_processor=response_parser(AsyncProgramResultResponse),
        )

    async def async_program_task(
        self, **fields: Unpack[AsyncProgramTaskBody]
    ) -> AsyncProgramTaskResponse:
        """接口英文名：async_program_task

        该接口用于创建专区程序调用任务。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AsyncProgramTaskBody]
        :returns: AsyncProgramTaskResponse 对象，保留微信返回的业务字段。
        :rtype: AsyncProgramTaskResponse

        https://developer.work.weixin.qq.com/document/path/99966
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/async_program_task",
            json=self._checked_body(AsyncProgramTaskBody, fields),
            result_processor=response_parser(AsyncProgramTaskResponse),
        )

    async def check_debug_mode(
        self, **fields: Unpack[CheckDebugModeBody]
    ) -> CheckDebugModeResponse:
        """接口英文名：check_debug_mode

        该接口用于获取专区调试模式状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CheckDebugModeBody]
        :returns: CheckDebugModeResponse 对象，保留微信返回的业务字段。
        :rtype: CheckDebugModeResponse

        https://developer.work.weixin.qq.com/document/path/100113
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/check_debug_mode",
            json=self._checked_body(CheckDebugModeBody, fields),
            result_processor=response_parser(CheckDebugModeResponse),
        )

    async def close_debug_mode(
        self, **fields: Unpack[CloseDebugModeBody]
    ) -> StatusResponse:
        """接口英文名：close_debug_mode

        该接口用于关闭专区调试模式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CloseDebugModeBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/100088
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/close_debug_mode",
            json=self._checked_body(CloseDebugModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_auth_user_list(
        self, **fields: Unpack[GetAuthUserListBody]
    ) -> GetAuthUserListResponse:
        """接口英文名：get_auth_user_list

        该接口用于获取会话存档授权成员列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAuthUserListBody]
        :returns: GetAuthUserListResponse 对象，保留微信返回的业务字段。
        :rtype: GetAuthUserListResponse

        https://developer.work.weixin.qq.com/document/path/99962
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/get_auth_user_list",
            json=wire_body(GetAuthUserListBody, fields),
            result_processor=response_parser(GetAuthUserListResponse),
        )

    async def get_corp_auth_info(self, **fields: JSONValue) -> GetCorpAuthInfoResponse:
        """接口英文名：get_corp_auth_info

        该接口用于获取数据与智能专区授权信息。

        自建应用暂不支持此接口。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: GetCorpAuthInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetCorpAuthInfoResponse

        https://developer.work.weixin.qq.com/document/path/100244
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/get_corp_auth_info",
            json=validate_json_object(fields),
            unsupported=("self-built",),
            result_processor=response_parser(GetCorpAuthInfoResponse),
        )

    async def get_hide_sensitive_info_config(
        self, **fields: Unpack[GetHideSensitiveInfoConfigBody]
    ) -> GetHideSensitiveInfoConfigResponse:
        """接口英文名：get_hide_sensitiveinfo_config

        该接口用于获取成员会话组件敏感信息隐藏配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetHideSensitiveInfoConfigBody]
        :returns: GetHideSensitiveInfoConfigResponse 对象，保留微信返回的业务字段。
        :rtype: GetHideSensitiveInfoConfigResponse

        https://developer.work.weixin.qq.com/document/path/100139
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/get_hide_sensitiveinfo_config",
            json=self._checked_body(GetHideSensitiveInfoConfigBody, fields),
            result_processor=response_parser(GetHideSensitiveInfoConfigResponse),
        )

    async def get_log_level(
        self, **fields: Unpack[GetLogLevelBody]
    ) -> GetLogLevelResponse:
        """接口英文名：get_log_level

        该接口用于获取当前日志打印级别。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetLogLevelBody]
        :returns: GetLogLevelResponse 对象，保留微信返回的业务字段。
        :rtype: GetLogLevelResponse

        https://developer.work.weixin.qq.com/document/path/100108
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/get_log_level",
            json=self._checked_body(GetLogLevelBody, fields),
            result_processor=response_parser(GetLogLevelResponse),
        )

    async def open_debug_mode(
        self, **fields: Unpack[OpenDebugModeBody]
    ) -> StatusResponse:
        """接口英文名：open_debug_mode

        该接口用于开启专区调试模式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[OpenDebugModeBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/100087
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/open_debug_mode",
            json=self._checked_body(OpenDebugModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_hide_sensitive_info_config(
        self, **fields: Unpack[SetHideSensitiveInfoConfigBody]
    ) -> StatusResponse:
        """接口英文名：set_hide_sensitiveinfo_config

        该接口用于设置成员会话组件敏感信息隐藏配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetHideSensitiveInfoConfigBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/100139
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/set_hide_sensitiveinfo_config",
            json=self._checked_body(SetHideSensitiveInfoConfigBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_log_level(self, **fields: Unpack[SetLogLevelBody]) -> StatusResponse:
        """接口英文名：set_log_level

        该接口用于设置日志打印级别。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetLogLevelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/100108
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/set_log_level",
            json=self._checked_body(SetLogLevelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_public_key(
        self, **fields: Unpack[SetPublicKeyBody]
    ) -> StatusResponse:
        """接口英文名：set_public_key

        该接口用于设置公钥。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetPublicKeyBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99961
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/set_public_key",
            json=self._checked_body(SetPublicKeyBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_receive_callback(
        self, **fields: Unpack[SetReceiveCallbackBody]
    ) -> StatusResponse:
        """接口英文名：set_receive_callback

        该接口用于设置专区接收回调事件。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetReceiveCallbackBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99963
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/set_receive_callback",
            json=self._checked_body(SetReceiveCallbackBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def sync_call_program(
        self, **fields: Unpack[SyncCallProgramBody]
    ) -> SyncCallProgramResponse:
        """接口英文名：sync_call_program

        该接口用于应用同步调用专区程序。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SyncCallProgramBody]
        :returns: SyncCallProgramResponse 对象，保留微信返回的业务字段。
        :rtype: SyncCallProgramResponse

        https://developer.work.weixin.qq.com/document/path/99965
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/chatdata/sync_call_program",
            json=self._checked_body(SyncCallProgramBody, fields),
            result_processor=response_parser(SyncCallProgramResponse),
        )

    @renamed_keywords(type="media_type")
    @validate_request
    async def upload_media(
        self, *, media_type: str, media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload_media

        该接口用于上传临时文件到专区。

        :param media_type: 上传素材的类型，按此接口支持的微信素材类型填写。
        :type media_type: str
        :param media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。
        :type media: Upload
        :returns: MediaUploadResponse 对象，保留微信返回的业务字段。
        :rtype: MediaUploadResponse

        https://developer.work.weixin.qq.com/document/path/100174
        """
        return await self._upload(
            "/cgi-bin/chatdata/upload_media",
            params=MediaTypeParams(media_type=media_type).to_payload(),
            media=media,
            result_processor=response_parser(MediaUploadResponse),
        )

    get_hide_sensitiveinfo_config = get_hide_sensitive_info_config
    set_hide_sensitiveinfo_config = set_hide_sensitive_info_config


ChatdataAPI = ChatDataAPI
