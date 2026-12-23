# Generated from src/miniapp/api/qr_code_link/qr_code.py by tools/generate_aio_api.py.
"""小程序链接与二维码接口."""

from typing import Optional

from pydantic import Field

from ....core.request import JSON, validate_request
from ...models.qr_code_link.qr_code import (
    CreateQRCodeRequest,
    GetQRCodeRequest,
    GetUnlimitedQRCodeRequest,
    default_line_color,
)
from .._base import MiniAppAPI


class QrCodeAPI(MiniAppAPI):
    """小程序链接与二维码接口."""

    @validate_request
    async def create_qr_code(
        self,
        path: str,
        *,
        width: Optional[int] = None,
    ) -> bytes:
        """接口英文名：createQRCode.

        该接口用于获取小程序二维码。

        Args:
            path (str): 扫码进入的小程序页面路径，最大长度 128 个字符，不能为空。
            width (Optional[int]): 二维码的宽度，单位 px。

        Returns:
            bytes: 返回下载文件的原始字节。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_createqrcode.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_createqrcode.md
        """
        return await self._encryptable_request(
            "POST",
            "/cgi-bin/wxaapp/createwxaqrcode",
            allow_binary=True,
            json=CreateQRCodeRequest(path=path, width=width).to_payload(),
            result_processor=self.client.result_processor.qr_image,
        )

    @validate_request
    async def get_qr_code(
        self,
        path: str,
        *,
        width: Optional[int] = None,
        auto_color: Optional[bool] = False,
        line_color: Optional[JSON] = Field(default_factory=default_line_color),
        is_hyaline: Optional[bool] = False,
        env_version: Optional[str] = None,
    ) -> bytes:
        """接口英文名：getQRCode.

        该接口用于获取小程序码。

        Args:
            path (str): 扫码进入的小程序页面路径，最大长度 1024 个字符，不能为空，scancode_time为系统保留参数，不允许配置。
            width (Optional[int]): 二维码的宽度，单位 px。
            auto_color (Optional[bool]): 是否自动配置小程序码的线条颜色，默认为 False。
            line_color (Optional[JSON]): 小程序码的线条颜色，用 r、g、b 指定三个颜色分量，默认均为 0（黑色）。
            is_hyaline (Optional[bool]): 是否生成透明底色的小程序码，默认为 False。
            env_version (Optional[str]): 要打开的小程序版本。

        Returns:
            bytes: 返回下载文件的原始字节。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_getqrcode.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_getqrcode.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxa/getwxacode",
            allow_binary=True,
            json=GetQRCodeRequest(
                path=path,
                width=width,
                auto_color=auto_color,
                line_color=line_color,
                is_hyaline=is_hyaline,
                env_version=env_version,
            ).to_payload(),
            result_processor=self.client.result_processor.qr_image,
        )

    @validate_request
    async def get_unlimited_qr_code(
        self,
        scene: str,
        *,
        page: Optional[str] = None,
        check_path: Optional[bool] = True,
        env_version: Optional[str] = None,
        width: Optional[int] = 430,
        auto_color: Optional[bool] = False,
        line_color: Optional[JSON] = Field(default_factory=default_line_color),
        is_hyaline: Optional[bool] = False,
    ) -> bytes:
        """接口英文名：getUnlimitedQRCode.

        该接口用于获取不限制的小程序码。

        Args:
            scene (str): 最大32个可见字符。
            page (Optional[str]): 扫码打开的小程序页面路径，省略时打开主页。
            check_path (Optional[bool]): 默认是true，检查page 是否存在，为 true 时 page 必须是已经发布的小程序存在的页面（否则报错）。
            env_version (Optional[str]): 要打开的小程序版本。
            width (Optional[int]): 默认430，二维码的宽度，单位 px，最小 280px，最大 1280px。
            auto_color (Optional[bool]): 自动配置线条颜色，如果颜色依然是黑色，则说明不建议配置主色调，默认 false。
            line_color (Optional[JSON]): 小程序码的线条颜色，用 r、g、b 指定三个颜色分量，默认均为 0（黑色）。
            is_hyaline (Optional[bool]): 默认是false，是否需要透明底色，为 true 时，生成透明底色的小程序。

        Returns:
            bytes: 返回下载文件的原始字节。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_getunlimitedqrcode.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_getunlimitedqrcode.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxa/getwxacodeunlimit",
            allow_binary=True,
            json=GetUnlimitedQRCodeRequest(
                scene=scene,
                page=page,
                check_path=check_path,
                env_version=env_version,
                width=width,
                auto_color=auto_color,
                line_color=line_color,
                is_hyaline=is_hyaline,
            ).to_payload(),
            result_processor=self.client.result_processor.qr_image,
        )
