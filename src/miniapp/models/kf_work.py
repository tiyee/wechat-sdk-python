from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetKfWorkBoundResponse(BaseResponse):
    entity_name: Optional[str] = Field(
        None, alias="entityName", description="该小程序的主体名称，未绑定时不返回"
    )
    corp_id: Optional[str] = Field(
        None, alias="corpid", description="企业ID，未绑定时不返回"
    )
    bind_time: Optional[int] = Field(
        None, alias="bindTime", description="绑定时间戳（单位：秒），未绑定时不返回"
    )


class BindKfWorkRequest(BaseRequest):
    corp_id: str = Field(
        alias="corpid", description="企业ID，获取方式参考：术语说明-corpid。"
    )


class UnbindKfWorkRequest(BaseRequest):
    corp_id: str = Field(
        alias="corpid", description="企业ID，获取方式参考：术语说明-corpid。"
    )
