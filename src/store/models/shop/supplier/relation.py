from typing import List, Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetSupplierListList(BaseResponse):
    name: Optional[str] = Field(None, description="供货商名称")
    app_id: Optional[str] = Field(None, alias="appid", description="供货商appid")
    status: Optional[int] = Field(None, description="状态")
    bind_audit_status: Optional[int] = Field(None, description="绑定审核状态")
    update_time: Optional[int] = Field(None, description="更新时间")


class GetSupplierListResponse(BaseResponse):
    list: Optional[Union[List[GetSupplierListList], GetSupplierListList]] = Field(
        None, description="供货商列表"
    )
    total_count: Optional[int] = Field(None, description="列表总数")


class GetSupplierListRequest(BaseRequest):
    offset: Optional[int] = Field(None, description="偏移量。")
    limit: Optional[int] = Field(None, description="单页数量。")


class InviteSupplierRequest(BaseRequest):
    supplier_app_id: str = Field(
        alias="supplier_appid", description="申请关联的供货商的appid。"
    )
    service_id: Optional[int] = Field(None, description="第三方服务商ServiceID。")
    remark: Optional[str] = Field(
        None, description="第三方服务商备注信息，应清晰说明具体的调用场景。"
    )
