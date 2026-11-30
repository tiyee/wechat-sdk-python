from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetKfWorkBoundResponse(BaseResponse):
    entityName: Optional[str] = Field(
        None, description="该小程序的主体名称，未绑定时不返回"
    )
    corpid: Optional[str] = Field(None, description="企业ID，未绑定时不返回")
    bindTime: Optional[int] = Field(
        None, description="绑定时间戳（单位：秒），未绑定时不返回"
    )


class BindKfWorkRequest(BaseRequest):
    corpid: str = Field(description="企业ID，获取方式参考：术语说明-corpid。")


class UnbindKfWorkRequest(BaseRequest):
    corpid: str = Field(description="企业ID，获取方式参考：术语说明-corpid。")
