from typing import List, Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetEcListList(BaseResponse):
    app_id: Optional[str] = Field(None, alias="appid", description="小店商家appid")
    name: Optional[str] = Field(None, description="商家店铺名称")
    status: Optional[int] = Field(None, description="关联状态")
    bind_audit_status: Optional[int] = Field(None, description="关联状态详情")
    update_time: Optional[int] = Field(None, description="更新时间")
    head_img: Optional[str] = Field(None, description="商家店铺头图")


class GetEcListResponse(BaseResponse):
    list: Optional[Union[List[GetEcListList], GetEcListList]] = Field(
        None, description="商家列表"
    )
    total_count: Optional[int] = Field(None, description="总数")


class GetEcListRequest(BaseRequest):
    offset: int = Field(description="分页游标，起始位置。")
    limit: int = Field(description="分页数量。")
    is_filter_type: Optional[bool] = Field(None, description="是否开启状态筛选。")
    type: Optional[int] = Field(
        None,
        description="筛选类型，当 is_filter_type 为 true 时生效。枚举值： 1: 已关联 (FilterTypeBind) 2: 待审核 (FilterTypeAuditing) 3: 已取消/历史记录 (FilterTypeCancel)。",
    )


class AcceptInvitationRequest(BaseRequest):
    ec_app_id: str = Field(
        alias="ec_appid", description="发起关联申请的小店商家appid。"
    )
    service_id: Optional[int] = Field(None, description="第三方服务商ServiceID。")
    remark: Optional[str] = Field(
        None, description="第三方服务商备注信息，应清晰说明具体的调用场景。"
    )


class RejectInvitationRequest(BaseRequest):
    ec_app_id: str = Field(alias="ec_appid", description="发起邀请的小店商家appid。")
    service_id: Optional[int] = Field(None, description="第三方服务商ServiceID。")
    remark: Optional[str] = Field(
        None, description="第三方服务商备注信息，应清晰说明具体的调用场景。"
    )
