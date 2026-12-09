from typing import List, Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse
from ..._shared import ProductSkuFields
from ._shared import (
    GetGiftProductProductAttrs,
)


class DescInfoFields(RequestFields, total=False):
    desc: Optional[str]
    imgs: Optional[list[JSONValue]]


class CatsV2Fields(RequestFields, total=False):
    cat_id: Optional[str]


class ValueDetailListFields(RequestFields, total=False):
    attr_value_id: Optional[JSONNumber]
    attr_value_name: Optional[str]
    percent: Optional[str]


class AttrsFields(RequestFields, total=False):
    attr_key: Optional[str]
    attr_value: Optional[str]
    attr_id: Optional[JSONNumber]
    attr_value_id_list: Optional[list[JSONNumber]]
    value_detail_list: Optional[list[ValueDetailListFields]]
    input_form: Optional[JSONNumber]


class SkusFields(RequestFields, total=False):
    sku_id: Optional[str]
    stock_num: Optional[JSONNumber]


class AddGiftProductData(BaseResponse):
    product_id: Optional[str] = Field(None, description="商品标识")
    create_time: Optional[int] = Field(None, description="创建时间")


class AddGiftProductResponse(BaseResponse):
    product_id: Optional[str] = Field(None, description="非卖商品 id")
    create_time: Optional[str] = Field(None, description="创建时间")
    data: Optional[AddGiftProductData] = Field(None, description="接口返回的业务数据")


class UpdateGiftProductData(BaseResponse):
    product_id: Optional[str] = Field(None, description="商品标识")
    update_time: Optional[str] = Field(None, description="更新时间")


class UpdateGiftProductResponse(BaseResponse):
    product_id: Optional[JSONValue] = Field(None, description="小店内部非卖商品ID")
    update_time: Optional[str] = Field(None, description="更新时间")
    data: Optional[UpdateGiftProductData] = Field(
        None, description="接口返回的业务数据"
    )


class SetProductAsGiftDataSkuMappings(BaseResponse):
    src_sku_id: Optional[str] = Field(None, description="来源商品规格标识")
    gift_sku_id: Optional[str] = Field(None, description="赠品规格标识")


class SetProductAsGiftData(BaseResponse):
    src_product_id: Optional[str] = Field(None, description="来源商品标识")
    gift_product_id: Optional[str] = Field(None, description="赠品商品标识")
    sku_mappings: Optional[list[SetProductAsGiftDataSkuMappings]] = Field(
        None, description="商品规格映射"
    )


class SetProductAsGiftResponse(BaseResponse):
    product_ids: Optional[list[JSONValue]] = Field(None, description="赠品 id 列表")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    total_num: Optional[int] = Field(None, description="赠品总数")
    data: Optional[SetProductAsGiftData] = Field(None, description="接口返回的业务数据")


class GetGiftProductProductDescInfo(BaseResponse):
    imgs: Optional[list[JSONValue]] = Field(
        None, max_length=20, description="赠品详情图片(最多20张)"
    )
    desc: Optional[str] = Field(None, description="赠品详情文字")


class GetGiftProductProductCatsV2(BaseResponse):
    cat_id: Optional[str] = Field(
        None, description="新类目树--商家需要先申请可使用类目"
    )


class GetGiftProductProductSkus(BaseResponse):
    sku_id: Optional[str] = Field(None, description="skuID")
    out_sku_id: Optional[str] = Field(None, description="外部平台自定义skuID")
    sale_price: Optional[int] = Field(None, description="售卖价格，以分为单位")
    stock_num: Optional[int] = Field(None, description="sku库存")
    sku_code: Optional[str] = Field(None, description="商家自定义的sku编码")
    status: Optional[int] = Field(None, description="sku状态")


class GetGiftProductProduct(BaseResponse):
    product_id: Optional[str] = Field(None, description="小店内部赠品ID")
    out_product_id: Optional[str] = Field(None, description="外部平台自定义赠品ID")
    title: Optional[str] = Field(None, description="标题")
    head_imgs: Optional[list[JSONValue]] = Field(
        None, max_length=9, description="主图,多张,列表,最多9张,每张不超过2MB"
    )
    desc_info: Optional[GetGiftProductProductDescInfo] = Field(
        None, description="赠品详情"
    )
    status: Optional[int] = Field(
        None, description="赠品线上状态，edit_product和product都会返回该字段"
    )
    edit_status: Optional[int] = Field(
        None,
        description="赠品草稿状态，以edit_product字段返回的值为准，product不返回，枚举值状态可参考下文 ，在售赠品没有草稿",
    )
    cats_v2: Optional[GetGiftProductProductCatsV2] = Field(
        None, description="商品类目信息"
    )
    attrs: Optional[GetGiftProductProductAttrs] = Field(None, description="商品属性")
    spu_code: Optional[str] = Field(None, description="商家自定义的赠品编码")
    brand_id: Optional[str] = Field(None, description="品牌id，无品牌为“2100000000”")
    skus: Optional[GetGiftProductProductSkus] = Field(None, description="商品规格列表")
    product_type: Optional[int] = Field(
        None,
        description="赠品类型。4: 在售赠品，5: 非卖赠品。注意: 在售赠品为只读数据，不支持编辑、下架操作，不支持用data_type=2的参数获取",
    )
    edit_time: Optional[int] = Field(None, description="赠品草稿最近一次修改时间")
    src_product_id: Optional[int] = Field(
        None, description="在售赠品的来源商品id，非卖赠品没有该字段"
    )


class GetGiftProductResponse(BaseResponse):
    product: Optional[GetGiftProductProduct] = Field(
        None, description="赠品线上数据，入参data_type==2时返回该字段"
    )
    edit_product: Optional[dict[str, JSONValue]] = Field(
        None,
        description="赠品草稿数据，入参data_type==1时不返回该字段（参考product返回字段）",
    )


class GetGiftProductListResponse(BaseResponse):
    product_ids: Optional[list[str]] = Field(None, description="赠品 id 列表")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    total_num: Optional[int] = Field(None, description="赠品总数")


class AddGiftProductRequest(BaseRequest):
    out_product_id: Optional[str] = Field(
        None,
        max_length=128,
        description="外部平台自定义非卖商品 ID ，小店后台不作任何唯一性约束，开发者自行保证，一旦添加成功后该字段无法修改，最多 128 字符。",
    )
    title: str = Field(
        min_length=5,
        max_length=60,
        description="商品标题须含 5 至 60 个有效字符。每个汉字、字母或数字计一个字符，标题不能仅由数字或英文字母组成。",
    )
    head_imgs: List[JSONValue] = Field(
        min_length=3,
        max_length=9,
        description="主图，多张，列表，最少 3 张（食品饮料和生鲜类目非卖商品最少 4 张），最多 9 张。",
    )
    desc_info: Optional[RequestObject[DescInfoFields]] = Field(
        None, description="商品详情描述。"
    )
    cats_v2: List[RequestObject[CatsV2Fields]] = Field(
        description="非卖商品类目，新类目树结构。"
    )
    attrs: Optional[List[RequestObject[AttrsFields]]] = Field(
        None,
        description="非卖商品参数，部分类目有必填的参数，具体参考文档获取类目信息中的字段 attr.product_attr_list[].is_required。",
    )
    spu_code: Optional[str] = Field(None, description="商家自定义的非卖商品编码。")
    brand_id: Optional[str] = Field(
        None, description="品牌 id ，无品牌为“2100000000”。"
    )
    skus: List[RequestObject[ProductSkuFields]] = Field(
        min_length=1, max_length=1, description="仅支持单 sku ，长度固定为 1。"
    )
    listing: Optional[int] = Field(
        0, description="添加完成后是否立即上架。 1=是，0=否；默认 0。"
    )


class UpdateGiftProductRequest(BaseRequest):
    product_id: str = Field(description="商品ID。")
    out_product_id: Optional[str] = Field(
        None,
        max_length=128,
        description="外部平台自定义非卖商品ID，小店后台不作任何唯一性约束，开发者自行保证，一旦添加成功后该字段无法修改，最多128字符。",
    )
    title: str = Field(
        min_length=5,
        max_length=60,
        description="商品标题须含 5 至 60 个有效字符。每个汉字、字母或数字计一个字符，标题不能仅由数字或英文字母组成。",
    )
    head_imgs: List[JSONValue] = Field(
        min_length=3,
        max_length=9,
        description="主图，多张，列表，最少3张（食品饮料和生鲜类目非卖商品最少4张），最多9张。",
    )
    attrs: Optional[List[RequestObject[AttrsFields]]] = Field(
        None,
        description="非卖商品参数，部分类目有必填的参数，具体参考文档获取类目信息中的字段attr.product_attr_list[].is_required。",
    )
    skus: List[RequestObject[ProductSkuFields]] = Field(
        min_length=1, max_length=1, description="仅支持单sku，长度固定为1。"
    )
    listing: Optional[int] = Field(
        0, description="添加完成后是否立即上架。1:是；0:否；默认0。"
    )
    cats_v2: List[RequestObject[CatsV2Fields]] = Field(
        description="非卖商品类目，新类目树结构。"
    )
    spu_code: Optional[str] = Field(None, description="商家自定义的非卖商品编码。")
    brand_id: Optional[str] = Field(None, description="品牌id，无品牌为“2100000000”。")
    desc_info: Optional[JSONObject] = Field(None, description="商品详情描述。")


class SetProductAsGiftRequest(BaseRequest):
    product_id: str = Field(description="设置为原始商品 ID。")
    skus: List[RequestObject[SkusFields]] = Field(description="赠品 SKU 列表。")


class GetGiftProductRequest(BaseRequest):
    product_id: str = Field(description="商品ID。")
    data_type: Optional[int] = Field(
        1,
        description="默认取1 1:获取线上数据 2:获取草稿数据 3:同时获取线上和草稿数据（注意：上架过的商品才有线上数据）。",
    )


class GetGiftProductListRequest(BaseRequest):
    status: Optional[int] = Field(
        None,
        description="商品状态，不填默认拉全部商品（不包含回收站）。0=初始值，5=获取上架商品，6=回收站（只有当传入status==6才会返回回收站中的商品，其他情况不返回），11=获取所有下架商品（包含自主下架和违规下架），对应枚举值为11、13、14、15、20 ，请参考下文。",
    )
    page_size: int = Field(10, le=30, description="每页数量（默认 10 ，不超过 30 ）。")
    next_key: Optional[str] = Field(
        None, description="由上次请求返回，记录翻页的上下文。"
    )


class UpdateGiftStockRequest(BaseRequest):
    product_id: str = Field(description="内部赠品ID。")
    sku_id: str = Field(description="内部 skuID。")
    diff_type: int = Field(
        description="修改类型。1=增加，2=减少，3=设置。建议使用 1 或 2 ，不建议使用 3 ，因为使用 3 在高并发场景可能会出现预期外表现。"
    )
    num: int = Field(description="增加、减少或者设置的库存值。")
