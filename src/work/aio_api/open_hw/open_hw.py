# Generated from src/work/api/open_hw/open_hw.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.open_hw.device import DeviceAPI
from wechat_sdk.work.aio_api.open_hw.model import ModelAPI
from wechat_sdk.work.models.credentials import DeviceTokenResponse, ModelTokenResponse
from wechat_sdk.work.models.open_hw.open_hw import (
    GetDeviceSecretBody,
    GetDeviceSecretResponse,
)


class OpenHwAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.device = DeviceAPI(client)
        self.model = ModelAPI(client)

    async def get_device_secret(
        self, **fields: Unpack[GetDeviceSecretBody]
    ) -> GetDeviceSecretResponse:
        """接口英文名：get_device_secret

        该接口用于获取设备授权密钥。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetDeviceSecretBody]
        :returns: GetDeviceSecretResponse 对象，保留微信返回的业务字段。
        :rtype: GetDeviceSecretResponse

        https://developer.work.weixin.qq.com/document/path/95993
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/get_device_secret",
            json=self._checked_body(GetDeviceSecretBody, fields),
            credential="model",
            result_processor=response_parser(GetDeviceSecretResponse),
        )

    async def get_device_token(self) -> DeviceTokenResponse:
        """接口英文名：get_device_token

        该接口用于获取设备调用凭证。

        :returns: DeviceTokenResponse 对象，保留微信返回的业务字段。
        :rtype: DeviceTokenResponse

        https://developer.work.weixin.qq.com/document/path/96022
        """
        self.client._require_role("hardware")
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/get_device_token",
            json=self.client._device_credentials(),
            credential="model",
            result_processor=response_parser(DeviceTokenResponse),
        )

    async def get_model_token(self) -> ModelTokenResponse:
        """接口英文名：get_model_token

        该接口用于获取设备型号调用凭证。

        :returns: ModelTokenResponse 对象，保留微信返回的业务字段。
        :rtype: ModelTokenResponse

        https://developer.work.weixin.qq.com/document/path/95992
        """
        self.client._require_role("hardware")
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/get_model_token",
            json=self.client._model_credentials(),
            credential=None,
            result_processor=response_parser(ModelTokenResponse),
        )


OpenhwAPI = OpenHwAPI
