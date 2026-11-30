from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GenerateShortLinkResponse(BaseResponse):
    link: Optional[str] = Field(None, description="生成的小程序 Short Link")


class GenerateShortLinkRequest(BaseRequest):
    page_url: str = Field(
        max_length=1024,
        description="通过 Short Link 进入的小程序页面路径，必须是已经发布的小程序存在的页面，可携带 query，最大1024个字符。",
    )
    page_title: Optional[str] = Field(
        None,
        description="短链标题，可自定义，不能包含违法信息，超过20字符会用... 截断代替。",
    )
    is_permanent: Optional[bool] = Field(False, description="默认值false。")
