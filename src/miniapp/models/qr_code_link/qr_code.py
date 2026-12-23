"""小程序链接与二维码的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, JSONObject
from ....core.models import StatusResponse as StatusResponse


def default_line_color() -> JSONObject:
    """创建二维码的默认线条颜色.

    Returns:
        JSONObject: 默认颜色的 RGB 分量。
    """
    return {"r": 0, "g": 0, "b": 0}


class CreateQRCodeRequest(BaseRequest):
    """获取小程序二维码的请求参数.

    Attributes:
        path: 扫码进入的小程序页面路径，最大长度 128 个字符，不能为空。
        width: 二维码的宽度，单位 px。
    """

    path: str = Field(
        min_length=1,
        max_length=128,
        description="扫码进入的小程序页面路径，最大长度 128 个字符，不能为空。",
    )
    width: Optional[int] = Field(None, description="二维码的宽度，单位 px。")


class GetQRCodeRequest(BaseRequest):
    """获取小程序码的请求参数.

    Attributes:
        path: 扫码进入的小程序页面路径，最大长度 1024 个字符，不能为空，scancode_time为系统保留参数，不允许配置。
        width: 二维码的宽度，单位 px。
        auto_color: 默认值false。
        line_color: 默认值{"r":0,"g":0,"b":0}。
        is_hyaline: 默认值false。
        env_version: 要打开的小程序版本。
    """

    path: str = Field(
        min_length=1,
        max_length=1024,
        description="扫码进入的小程序页面路径，最大长度 1024 个字符，不能为空，scancode_time为系统保留参数，不允许配置。",
    )
    width: Optional[int] = Field(None, description="二维码的宽度，单位 px。")
    auto_color: Optional[bool] = Field(False, description="默认值false。")
    line_color: Optional[JSONObject] = Field(
        default_factory=default_line_color,
        description='默认值{"r":0,"g":0,"b":0}。',
    )
    is_hyaline: Optional[bool] = Field(False, description="默认值false。")
    env_version: Optional[str] = Field(None, description="要打开的小程序版本。")


class GetUnlimitedQRCodeRequest(BaseRequest):
    """获取不限制的小程序码的请求参数.

    Attributes:
        scene: 最大32个可见字符。
        page: 默认是主页。
        check_path: 默认是true，检查page 是否存在，为 true 时 page 必须是已经发布的小程序存在的页面（否则报错）。
        env_version: 要打开的小程序版本。
        width: 默认430，二维码的宽度，单位 px，最小 280px，最大 1280px。
        auto_color: 自动配置线条颜色，如果颜色依然是黑色，则说明不建议配置主色调，默认 false。
        line_color: 默认是{"r":0,"g":0,"b":0}。
        is_hyaline: 默认是false，是否需要透明底色，为 true 时，生成透明底色的小程序。
    """

    scene: str = Field(max_length=32, description="最大32个可见字符。")
    page: Optional[str] = Field(None, description="默认是主页。")
    check_path: Optional[bool] = Field(
        True,
        description="默认是true，检查page 是否存在，为 true 时 page 必须是已经发布的小程序存在的页面（否则报错）。",
    )
    env_version: Optional[str] = Field(None, description="要打开的小程序版本。")
    width: Optional[int] = Field(
        430,
        ge=280,
        le=1280,
        description="默认430，二维码的宽度，单位 px，最小 280px，最大 1280px。",
    )
    auto_color: Optional[bool] = Field(
        False,
        description="自动配置线条颜色，如果颜色依然是黑色，则说明不建议配置主色调，默认 false。",
    )
    line_color: Optional[JSONObject] = Field(
        default_factory=default_line_color,
        description='默认是{"r":0,"g":0,"b":0}。',
    )
    is_hyaline: Optional[bool] = Field(
        False,
        description="默认是false，是否需要透明底色，为 true 时，生成透明底色的小程序。",
    )
