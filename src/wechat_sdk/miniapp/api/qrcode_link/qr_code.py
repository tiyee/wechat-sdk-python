from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import media_response_parser
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.qrcode_link.qr_code import (
    CreateQRCodeRequest,
    GetQRCodeRequest,
    GetUnlimitedQRCodeRequest,
    StatusResponse,
    default_line_color,
)


class QrCodeAPI(MiniAppAPI):
    @validate_request
    def createqrcode(
        self,
        path: str,
        *,
        width: Optional[int] = None,
    ) -> Union[bytes, StatusResponse]:
        """接口英文名：createQRCode

        该接口用于获取小程序二维码。

        :param path: 扫码进入的小程序页面路径，最大长度 128 个字符，不能为空。
        :type path: str
        :param width: 二维码的宽度，单位 px。
        :type width: Optional[int]
        :returns: 成功下载时返回文件字节。若微信返回 JSON，则返回通过错误码校验的 StatusResponse 对象。
        :rtype: Union[bytes, StatusResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_createqrcode.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_createqrcode.md
        """
        return self._encryptable_request(
            "POST",
            "/cgi-bin/wxaapp/createwxaqrcode",
            response_decoder=self.client.response_decoder.media,
            json=CreateQRCodeRequest(path=path, width=width).to_payload(),
            result_processor=media_response_parser(StatusResponse),
        )

    @validate_request
    def getqrcode(
        self,
        path: str,
        *,
        width: Optional[int] = None,
        auto_color: Optional[bool] = False,
        line_color: Optional[JSON] = Field(default_factory=default_line_color),
        is_hyaline: Optional[bool] = False,
        env_version: Optional[str] = None,
    ) -> Union[bytes, StatusResponse]:
        """接口英文名：getQRCode

        该接口用于获取小程序码。

        :param path: 扫码进入的小程序页面路径，最大长度 1024 个字符，不能为空，scancode_time为系统保留参数，不允许配置。
        :type path: str
        :param width: 二维码的宽度，单位 px。
        :type width: Optional[int]
        :param auto_color: 默认值false。
        :type auto_color: Optional[bool]
        :param line_color: 默认值{"r":0,"g":0,"b":0}。
        :type line_color: Optional[JSON]
        :param is_hyaline: 默认值false。
        :type is_hyaline: Optional[bool]
        :param env_version: 要打开的小程序版本。
        :type env_version: Optional[str]
        :returns: 成功下载时返回文件字节。若微信返回 JSON，则返回通过错误码校验的 StatusResponse 对象。
        :rtype: Union[bytes, StatusResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_getqrcode.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_getqrcode.md
        """
        return self._encryptable_request(
            "POST",
            "/wxa/getwxacode",
            response_decoder=self.client.response_decoder.media,
            json=GetQRCodeRequest(
                path=path,
                width=width,
                auto_color=auto_color,
                line_color=line_color,
                is_hyaline=is_hyaline,
                env_version=env_version,
            ).to_payload(),
            result_processor=media_response_parser(StatusResponse),
        )

    @validate_request
    def getunlimitedqrcode(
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
    ) -> Union[bytes, StatusResponse]:
        """接口英文名：getUnlimitedQRCode

        该接口用于获取不限制的小程序码。

        :param scene: 最大32个可见字符。
        :type scene: str
        :param page: 默认是主页。
        :type page: Optional[str]
        :param check_path: 默认是true，检查page 是否存在，为 true 时 page 必须是已经发布的小程序存在的页面（否则报错）。
        :type check_path: Optional[bool]
        :param env_version: 要打开的小程序版本。
        :type env_version: Optional[str]
        :param width: 默认430，二维码的宽度，单位 px，最小 280px，最大 1280px。
        :type width: Optional[int]
        :param auto_color: 自动配置线条颜色，如果颜色依然是黑色，则说明不建议配置主色调，默认 false。
        :type auto_color: Optional[bool]
        :param line_color: 默认是{"r":0,"g":0,"b":0}。
        :type line_color: Optional[JSON]
        :param is_hyaline: 默认是false，是否需要透明底色，为 true 时，生成透明底色的小程序。
        :type is_hyaline: Optional[bool]
        :returns: 成功下载时返回文件字节。若微信返回 JSON，则返回通过错误码校验的 StatusResponse 对象。
        :rtype: Union[bytes, StatusResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_getunlimitedqrcode.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/qrcode-link/qr-code/api_getunlimitedqrcode.md
        """
        return self._encryptable_request(
            "POST",
            "/wxa/getwxacodeunlimit",
            response_decoder=self.client.response_decoder.media,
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
            result_processor=media_response_parser(StatusResponse),
        )
