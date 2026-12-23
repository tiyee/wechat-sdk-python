"""小程序链接与二维码短链接的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse


class GenerateShortLinkResponse(BaseResponse):
    """获取ShortLink的响应数据.

    Attributes:
        link: 生成的小程序 Short Link。
    """

    link: Optional[str] = Field(None, description="生成的小程序 Short Link")


class GenerateShortLinkRequest(BaseRequest):
    """获取ShortLink的请求参数.

    Attributes:
        page_url: 通过 Short Link 进入的小程序页面路径，必须是已经发布的小程序存在的页面，可携带 query，最大1024个字符。
        page_title: 短链标题，可自定义，不能包含违法信息，超过20字符会用... 截断代替。
        is_permanent: 默认值false。
    """

    page_url: str = Field(
        max_length=1024,
        description="通过 Short Link 进入的小程序页面路径，必须是已经发布的小程序存在的页面，可携带 query，最大1024个字符。",
    )
    page_title: Optional[str] = Field(
        None,
        description="短链标题，可自定义，不能包含违法信息，超过20字符会用... 截断代替。",
    )
    is_permanent: Optional[bool] = Field(False, description="默认值false。")
