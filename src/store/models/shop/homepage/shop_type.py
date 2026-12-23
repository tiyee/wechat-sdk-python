"""微信小店首页店铺类型的数据模型."""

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
    """商品分类查询条件的字段.

    Attributes:
        level_1_id: 一级 ID。
        level_2_id: 二级 ID。
        page_context: 翻页上下文，由上次请求返回。
        page_size: 每页记录数。
    """

    level_1_id: Optional[JSONNumber]
    level_2_id: Optional[JSONNumber]
    page_context: Optional[str]
    page_size: Optional[JSONNumber]


class GetClassificationTreeTreeLevel1Level2(BaseResponse):
    """二级分类条目.

    Attributes:
        id: 二级分类 ID。
        name: 二级分类名称。
        img_url: 分类图标。
    """

    id: Optional[int] = Field(None, description="二级分类 ID")
    name: Optional[str] = Field(None, description="二级分类名称")
    img_url: Optional[str] = Field(None, description="分类图标")


class GetClassificationTreeTreeLevel1(BaseResponse):
    """一级分类条目.

    Attributes:
        id: 一级分类 ID。
        name: 一级分类名称。
        level_2: 二级分类列表。
        img_url: 分类图标。
    """

    id: Optional[int] = Field(None, description="一级分类 ID")
    name: Optional[str] = Field(None, description="一级分类名称")
    level_2: Optional[list[GetClassificationTreeTreeLevel1Level2]] = Field(
        None, description="二级分类列表"
    )
    img_url: Optional[str] = Field(None, description="分类图标")


class GetClassificationTreeTree(BaseResponse):
    """分类树的字段.

    Attributes:
        level_1: 一级分类列表。
        name: 分类树名称。
        create_time: 创建时间。
        update_time: 更新时间。
        tree_id: 分类树 ID。
    """

    level_1: Optional[list[GetClassificationTreeTreeLevel1]] = Field(
        None, description="一级分类列表"
    )
    name: Optional[str] = Field(None, description="分类树名称")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    tree_id: Optional[int] = Field(None, description="分类树 ID")


class GetClassificationTreeResponse(BaseResponse):
    """获取在店铺主页展示的商品分类的响应数据.

    Attributes:
        tree: 分类树。
        version: 分类树版本号。
    """

    tree: Optional[GetClassificationTreeTree] = Field(None, description="分类树")
    version: Optional[JSONNumber] = Field(None, description="分类树版本号")


class GetClassificationProductListResponse(BaseResponse):
    """获取分类关联的商品ID列表的响应数据.

    Attributes:
        product_ids: 分类关联的商品 ID 列表。
        page_context: 翻页上下文，用于请求下一页。
    """

    product_ids: Optional[list[JSONNumber]] = Field(
        None, description="分类关联的商品 ID 列表"
    )
    page_context: Optional[str] = Field(None, description="翻页上下文，用于请求下一页")


class GetClassificationProductListRequest(BaseRequest):
    """获取分类关联的商品ID列表的请求参数.

    Attributes:
        req: 商品分类查询条件。
    """

    req: RequestObject[ReqFields] = Field(description="商品分类查询条件。")
