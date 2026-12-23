"""小程序微信客服绑定的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse
from ...core.models import StatusResponse as StatusResponse


class GetKfWorkBoundResponse(BaseResponse):
    """查询绑定情况的响应数据.

    Attributes:
        entity_name: 该小程序的主体名称，未绑定时不返回。协议字段为 entityName。
        corp_id: 企业ID，未绑定时不返回。协议字段为 corpid。
        bind_time: 绑定时间戳（单位：秒），未绑定时不返回。协议字段为 bindTime。
    """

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
    """绑定微信客服的请求参数.

    Attributes:
        corp_id: 企业ID，获取方式参考：术语说明-corpid。
    """

    corp_id: str = Field(
        alias="corpid", description="企业ID，获取方式参考：术语说明-corpid。"
    )


class UnbindKfWorkRequest(BaseRequest):
    """解除绑定微信客服的请求参数.

    Attributes:
        corp_id: 企业ID，获取方式参考：术语说明-corpid。
    """

    corp_id: str = Field(
        alias="corpid", description="企业ID，获取方式参考：术语说明-corpid。"
    )
