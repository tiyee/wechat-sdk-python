from typing import List

from pydantic import Field

from ...core.models import BaseRequest, JSONObject
from ...core.models import StatusResponse as StatusResponse


class SubmitPagesRequest(BaseRequest):
    pages: List[JSONObject] = Field(
        description="请求提交的小程序页面信息数组，一次可提交多个页面的信息。"
    )
