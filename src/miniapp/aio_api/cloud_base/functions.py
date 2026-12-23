# Generated from src/miniapp/api/cloud_base/functions.py by tools/generate_aio_api.py.
"""小程序云开发云函数接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.cloud_base.functions import (
    AddDelayedFunctionTaskRequest,
    InvokeCloudFunctionRequest,
    InvokeCloudFunctionResponse,
    StatusResponse,
)
from .._base import MiniAppAPI


class FunctionsAPI(MiniAppAPI):
    """小程序云开发云函数接口."""

    @validate_request
    async def add_delayed_function_task(
        self, env: str, function_name: str, data: str, delay_time: int
    ) -> StatusResponse:
        """接口英文名：addDelayedFunctionTask.

        该接口用于延时调用云函数。

        Args:
            env (str): 环境ID。
            function_name (str): 函数名称。
            data (str): 发送的数据包，格式必须为JSONString。
            delay_time (int): 延迟时间，单位：秒，合法范围：6秒-30天。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：小程序、小游戏、第三方平台（使用 component_access_token）。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/functions/api_adddelayedfunctiontask.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/functions/api_adddelayedfunctiontask.md
        """
        return await self._arequest(
            "POST",
            "/tcb/adddelayedfunctiontask",
            json=AddDelayedFunctionTaskRequest(
                env=env, function_name=function_name, data=data, delay_time=delay_time
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def invoke_cloud_function(
        self, env: str, name: str, req_data: str
    ) -> InvokeCloudFunctionResponse:
        """接口英文名：invokeCloudFunction.

        该接口用于触发云函数。

        Args:
            env (str): 云开发环境 ID，用于指定要触发云函数的环境。
            name (str): 云函数名称，即要触发的云函数的函数名。
            req_data (str): 传递给云函数的输入参数，为 JSON 字符串格式。

        Returns:
            InvokeCloudFunctionResponse: resp_data 表示云函数返回的数据，为 JSON 字符串格式。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/functions/api_invokecloudfunction.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/functions/api_invokecloudfunction.md
        """
        return await self._arequest(
            "POST",
            "/tcb/invokecloudfunction",
            json=InvokeCloudFunctionRequest(
                env=env, name=name, req_data=req_data
            ).to_payload(),
            result_processor=response_parser(InvokeCloudFunctionResponse),
        )
