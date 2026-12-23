# Generated from src/work/api/open_hw/open_hw.py by tools/generate_aio_api.py.
"""企业微信硬件开放平台接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.credentials import (
    DeviceTokenResponse,
    ModelTokenResponse,
)
from ...models.open_hw.open_hw import (
    GetDeviceSecretBody,
    GetDeviceSecretResponse,
)
from .. import WorkAPI


class OpenHwAPI(WorkAPI):
    """企业微信硬件开放平台接口."""

    async def get_device_secret(
        self, **fields: Unpack[GetDeviceSecretBody]
    ) -> GetDeviceSecretResponse:
        """接口英文名：get_device_secret.

        该接口用于获取设备授权密钥。

        Args:
            **fields (Unpack[GetDeviceSecretBody]): 必填参数为 auth_code。按 GetDeviceSecretBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetDeviceSecretResponse: 包含 device_secret、device_access_token、expires_in。

        Notes:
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
        """接口英文名：get_device_token.

        该接口用于获取设备调用凭证。

        Returns:
            DeviceTokenResponse: 保留微信返回的业务字段。

        Notes:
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
        """接口英文名：get_model_token.

        该接口用于获取设备型号调用凭证。

        Returns:
            ModelTokenResponse: 保留微信返回的业务字段。

        Notes:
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
