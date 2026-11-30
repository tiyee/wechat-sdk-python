from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.cloudbase.functions import (
    AddDelayedFunctionTaskRequest,
    InvokeCloudFunctionRequest,
    InvokeCloudFunctionResponse,
    StatusResponse,
)


class FunctionsAPI(MiniAppAPI):
    @validate_request
    def adddelayedfunctiontask(
        self, env: str, function_name: str, data: str, delay_time: int
    ) -> StatusResponse:
        """接口英文名：addDelayedFunctionTask

        该接口用于延时调用云函数。

        :param env: 环境ID。
        :type env: str
        :param function_name: 函数名称。
        :type function_name: str
        :param data: 发送的数据包，格式必须为JSONString。
        :type data: str
        :param delay_time: 延迟时间，单位：秒，合法范围：6秒-30天。
        :type delay_time: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、小游戏、第三方平台（使用 component_access_token）。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/functions/api_adddelayedfunctiontask.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/functions/api_adddelayedfunctiontask.md
        """
        return self._request(
            "POST",
            "/tcb/adddelayedfunctiontask",
            json=AddDelayedFunctionTaskRequest(
                env=env, function_name=function_name, data=data, delay_time=delay_time
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def invokecloudfunction(
        self, env: str, name: str, req_data: str
    ) -> AccountResponse[InvokeCloudFunctionResponse]:
        """接口英文名：invokeCloudFunction

        该接口用于触发云函数。

        :param env: 云开发环境 ID，用于指定要触发云函数的环境。
        :type env: str
        :param name: 云函数名称，即要触发的云函数的函数名。
        :type name: str
        :param req_data: 传递给云函数的输入参数，为 JSON 字符串格式。
        :type req_data: str
        :returns: InvokeCloudFunctionResponse 对象中的 resp_data 表示云函数返回的数据，为 JSON 字符串格式。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InvokeCloudFunctionResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/functions/api_invokecloudfunction.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/functions/api_invokecloudfunction.md
        """
        return self._request(
            "POST",
            "/tcb/invokecloudfunction",
            json=InvokeCloudFunctionRequest(
                env=env, name=name, req_data=req_data
            ).to_payload(),
            result_processor=account_response_parser(InvokeCloudFunctionResponse),
        )
