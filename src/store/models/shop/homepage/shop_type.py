from typing import Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class ReqFields(RequestFields, total=False):
    level_1_id: Optional[JSONNumber]
    level_2_id: Optional[JSONNumber]
    page_context: Optional[str]
    page_size: Optional[JSONNumber]


class GetClassificationTreeTreeLevel1Level2(BaseResponse):
    id: Optional[int] = Field(None, description="二级分类 ID")
    name: Optional[str] = Field(None, description="二级分类名称")
    img_url: Optional[str] = Field(None, description="分类图标")


class GetClassificationTreeTreeLevel1(BaseResponse):
    id: Optional[int] = Field(None, description="一级分类 ID")
    name: Optional[str] = Field(None, description="一级分类名称")
    level_2: Optional[list[GetClassificationTreeTreeLevel1Level2]] = Field(
        None, description="二级分类列表"
    )
    img_url: Optional[str] = Field(None, description="分类图标")


class GetClassificationTreeTree(BaseResponse):
    level_1: Optional[list[GetClassificationTreeTreeLevel1]] = Field(
        None, description="一级分类列表"
    )
    name: Optional[str] = Field(None, description="分类树名称")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    tree_id: Optional[int] = Field(None, description="分类树 ID")


class GetClassificationTreeResponse(BaseResponse):
    tree: Optional[GetClassificationTreeTree] = Field(None, description="分类树")
    version: Optional[JSONNumber] = Field(None, description="分类树版本号")


class GetClassificationProductListResponse(BaseResponse):
    product_ids: Optional[list[JSONNumber]] = Field(
        None, description="分类关联的商品 ID 列表"
    )
    page_context: Optional[str] = Field(None, description="翻页上下文，用于请求下一页")


class GetClassificationProductListRequest(BaseRequest):
    req: RequestObject[ReqFields] = Field(description="商品分类查询条件。")
