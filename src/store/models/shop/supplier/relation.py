"""微信小店供货商合作关系的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse
from .....core.models import StatusResponse as StatusResponse


class GetSupplierListList(BaseResponse):
    """供货商条目.

    Attributes:
        name: 供货商名称。
        app_id: 供货商appid。
        status: 状态。
        bind_audit_status: 绑定审核状态。
        update_time: 更新时间。
    """

    name: Optional[str] = Field(None, description="供货商名称")
    app_id: Optional[str] = Field(None, alias="appid", description="供货商appid")
    status: Optional[int] = Field(None, description="状态")
    bind_audit_status: Optional[int] = Field(None, description="绑定审核状态")
    update_time: Optional[int] = Field(None, description="更新时间")


class GetSupplierListResponse(BaseResponse):
    """获取供货商列表的响应数据.

    Attributes:
        list: 供货商列表。
        total_count: 列表总数。
    """

    list: Optional[Union[List[GetSupplierListList], GetSupplierListList]] = Field(
        None, description="供货商列表"
    )
    total_count: Optional[int] = Field(None, description="列表总数")


class GetSupplierListRequest(BaseRequest):
    """获取供货商列表的请求参数.

    Attributes:
        offset: 偏移量。
        limit: 单页数量。
    """

    offset: Optional[int] = Field(None, description="偏移量。")
    limit: Optional[int] = Field(None, description="单页数量。")


class InviteSupplierRequest(BaseRequest):
    """申请关联供货商的请求参数.

    Attributes:
        supplier_app_id: 申请关联的供货商的appid。协议字段为 supplier_appid。
        service_id: 第三方服务商ServiceID。
        remark: 第三方服务商备注信息，应清晰说明具体的调用场景。
    """

    supplier_app_id: str = Field(
        alias="supplier_appid", description="申请关联的供货商的appid。"
    )
    service_id: Optional[int] = Field(None, description="第三方服务商ServiceID。")
    remark: Optional[str] = Field(
        None, description="第三方服务商备注信息，应清晰说明具体的调用场景。"
    )
