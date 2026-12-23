"""视频号本地生活团购商品的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse
from ....core.models.account import ProductQualification


class SkusFields(RequestFields, total=False):
    """商品规格和售价.

    Attributes:
        sku_id: SKU 标识。
        sale_price: 销售价格。
    """

    sku_id: Optional[str]
    sale_price: Optional[JSONNumber]


class AddLocalProductData(BaseResponse):
    """接口返回的业务数据.

    Attributes:
        product_id: 平台生成的商品id。
        sku_ids: 和请求参数中的 sku列表顺序保持一致。
    """

    product_id: Optional[str] = Field(None, description="平台生成的商品id")
    sku_ids: Optional[list[str]] = Field(
        None, description="和请求参数中的 sku列表顺序保持一致"
    )


class AddLocalProductResponse(BaseResponse):
    """添加团购优惠的响应数据.

    Attributes:
        data: 接口返回的业务数据。
    """

    data: Optional[AddLocalProductData] = Field(None, description="接口返回的业务数据")


class GetLocalProductListResponse(BaseResponse):
    """查询团购优惠列表的响应数据.

    Attributes:
        product_ids: 商品id列表。
        next_key: 本次翻页的上下文，用于请求下一页。
        total_num: 商品总数。
    """

    product_ids: Optional[list[JSONValue]] = Field(None, description="商品id列表")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    total_num: Optional[int] = Field(None, description="商品总数")


class GetLocalProductOnlineDataVerifyPage(BaseResponse):
    """核销跳转出口的字段.

    Attributes:
        app_id: 小程序appid。
        path: 小程序path。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid")
    path: Optional[str] = Field(None, description="小程序path")


class GetLocalProductOnlineDataAttrKvMap(BaseResponse):
    """商品属性KV的字段.

    Attributes:
        use_date_rule: 有效期规则。过期自动下架。
        total_price: 兑换券专属属性，单位为分。
        available_store_desc: 可用门店说明，最多支持100字。示例:全国门店除机场店外可用。
        use_time: 全天/仅指定时间可用;时间段。
        exclusive_date: 不可使用日期，指定周几不可用。协议字段为 exclusive date。
        voucher_amount: 代金券面额，向用户展示，不作为核销规则校验。
        bring_out_type: 当商品一级类目为“餐饮”时必填。一级类目非“餐饮”时，传入该参数无效。
        appointment: 是否需要预约;提前X天;提前X小时。
        limit_buy_rule: 单用户购买限制。
        order_limit_num: 单笔订单限购数量，取值范围0-25，传0表示不限制，默认限制为平台最大值25。
        additional_rule: 商家补充的文本规则，最多 1,000 字，可换行。
        need_phone_num: 是否需要用户手机号；1-是，则用户下单时候需填入手机号，才可发起支付0-否，则不需要填写手机号，后续订单信息中不会有用户手机号。默认值为0-否。
        settle_type: 结算对象。1. 支持核销后结算至总部（一期不支持门店）。
        refund_policy: 退款规则。
        detail_imgs: 优惠券详情图片，最多10张，图片尺寸推荐3:2。
        set_meals: 套餐内容，最多包含10个子套餐分组。
    """

    use_date_rule: Optional[str] = Field(None, description="有效期规则。过期自动下架")
    total_price: Optional[str] = Field(None, description="兑换券专属属性，单位为分")
    available_store_desc: Optional[str] = Field(
        None,
        max_length=100,
        description="可用门店说明，最多支持100字。示例:全国门店除机场店外可用",
    )
    use_time: Optional[int] = Field(None, description="全天/仅指定时间可用;时间段")
    exclusive_date: Optional[str] = Field(
        None, alias="exclusive date", description="不可使用日期，指定周几不可用"
    )
    voucher_amount: Optional[str] = Field(
        None, description="代金券面额，向用户展示，不作为核销规则校验"
    )
    bring_out_type: Optional[int] = Field(
        None,
        description="当商品一级类目为“餐饮”时必填。一级类目非“餐饮”时，传入该参数无效",
    )
    appointment: Optional[JSONNumber] = Field(
        None, description="是否需要预约;提前X天;提前X小时"
    )
    limit_buy_rule: Optional[str] = Field(None, description="单用户购买限制")
    order_limit_num: Optional[int] = Field(
        None,
        ge=0,
        le=25,
        description="单笔订单限购数量，取值范围0-25，传0表示不限制，默认限制为平台最大值25",
    )
    additional_rule: Optional[str] = Field(
        None,
        max_length=1000,
        description="支持本地商家录入其他文本规则，最多支持1,000字，\\\\\\n进行换行",
    )
    need_phone_num: Optional[int] = Field(
        None,
        description="是否需要用户手机号；1-是，则用户下单时候需填入手机号，才可发起支付0-否，则不需要填写手机号，后续订单信息中不会有用户手机号。默认值为0-否",
    )
    settle_type: Optional[int] = Field(
        None, description="结算对象。1. 支持核销后结算至总部（一期不支持门店）"
    )
    refund_policy: Optional[JSONNumber] = Field(None, description="退款规则")
    detail_imgs: Optional[str] = Field(
        None, description="优惠券详情图片，最多10张，图片尺寸推荐3:2"
    )
    set_meals: Optional[str] = Field(
        None, description="套餐内容，最多包含10个子套餐分组"
    )


class GetLocalProductOnlineDataAuditResult(BaseResponse):
    """商品审核结果的字段.

    Attributes:
        audit_status: 审核状态: 1. 等待审核中 2.审核失败 3.审核成功。
        audit_reason: 审核失败时表示失败原因。
    """

    audit_status: Optional[int] = Field(
        None, description="审核状态: 1. 等待审核中 2.审核失败 3.审核成功"
    )
    audit_reason: Optional[str] = Field(None, description="审核失败时表示失败原因")


class GetLocalProductOnlineDataProductQuaInfos(BaseResponse):
    """商品资质条目.

    Attributes:
        qua_id: 商品资质id，可参考获取类目信息。
        qua_url: 商品资质图片列表（单个商品资质id下，最多10张）。
    """

    qua_id: Optional[int] = Field(None, description="商品资质id，可参考获取类目信息")
    qua_url: Optional[list[JSONValue]] = Field(
        None,
        max_length=10,
        description="商品资质图片列表（单个商品资质id下，最多10张）",
    )


class GetLocalProductOnlineData(BaseResponse):
    """商品线上数据.

    Attributes:
        product_id: 平台生成的id。
        out_product_id: 外部系统id，只作为商品字段存储，不用做索引。
        product_type: 券类型。
        product_name: 名称。
        category_id: 三级类目id。
        brand_id: 品牌id。
        head_imgs: 主图。
        verify_page: 核销跳转出口。
        code_source_type: 1. 平台生成。
        attr_kv_map: 商品属性KV。
        draft_status: 商品草稿状态，具体枚举值参考下文。
        online_status: 商品线上状态，具体枚举值参考下文。
        audit_result: 商品审核结果。
        verify_at_store: 是否支持到店核销。
        product_qua_infos: 商品资质列表，所创建的商品需核验其他资质时填入（如酒店房间含早餐）。
    """

    product_id: Optional[int] = Field(None, description="平台生成的id")
    out_product_id: Optional[str] = Field(
        None, description="外部系统id，只作为商品字段存储，不用做索引"
    )
    product_type: Optional[int] = Field(None, description="券类型")
    product_name: Optional[str] = Field(None, description="名称")
    category_id: Optional[int] = Field(None, description="三级类目id")
    brand_id: Optional[int] = Field(None, description="品牌id")
    head_imgs: Optional[list[JSONValue]] = Field(None, description="主图")
    verify_page: Optional[GetLocalProductOnlineDataVerifyPage] = Field(
        None, description="核销跳转出口"
    )
    code_source_type: Optional[int] = Field(None, description="1. 平台生成")
    attr_kv_map: Optional[GetLocalProductOnlineDataAttrKvMap] = Field(
        None, description="商品属性KV"
    )
    draft_status: Optional[int] = Field(
        None, description="商品草稿状态，具体枚举值参考下文"
    )
    online_status: Optional[int] = Field(
        None, description="商品线上状态，具体枚举值参考下文"
    )
    audit_result: Optional[GetLocalProductOnlineDataAuditResult] = Field(
        None, description="商品审核结果"
    )
    verify_at_store: Optional[JSONNumber] = Field(None, description="是否支持到店核销")
    product_qua_infos: Optional[list[GetLocalProductOnlineDataProductQuaInfos]] = Field(
        None,
        description="商品资质列表，所创建的商品需核验其他资质时填入（如酒店房间含早餐）",
    )


class GetLocalProductDraftDataAttrKvMap(BaseResponse):
    """属性键值表的字段.

    Attributes:
        voucher_amount: 券金额。
        use_date_rule: 使用日期规则。
        exclusive_date: 不可使用的日期。
        settle_type: 结算类型。
        need_phone_num: 是否需要电话号码。
        bring_out_type: 提取方式。
        refund_policy: 退款规则。
        use_time: 优惠券可使用的时段。
    """

    voucher_amount: Optional[str] = Field(None, description="券金额")
    use_date_rule: Optional[str] = Field(None, description="使用日期规则")
    exclusive_date: Optional[str] = Field(None, description="不可使用的日期")
    settle_type: Optional[str] = Field(None, description="结算类型")
    need_phone_num: Optional[str] = Field(None, description="是否需要电话号码")
    bring_out_type: Optional[str] = Field(None, description="提取方式")
    refund_policy: Optional[str] = Field(None, description="退款规则")
    use_time: Optional[str] = Field(None, description="优惠券可使用的时段")


class GetLocalProductDraftDataSkus(BaseResponse):
    """商品规格条目.

    Attributes:
        sku_id: 商品规格标识。
        sale_price: 销售价。
        stock_num: 库存数量。
    """

    sku_id: Optional[str] = Field(None, description="商品规格标识")
    sale_price: Optional[int] = Field(None, description="销售价")
    stock_num: Optional[int] = Field(None, description="库存数量")


class GetLocalProductDraftDataAuditResult(BaseResponse):
    """审核结果的字段.

    Attributes:
        audit_status: 审核状态。
    """

    audit_status: Optional[int] = Field(None, description="审核状态")


class GetLocalProductDraftData(BaseResponse):
    """商品草稿数据.

    Attributes:
        product_id: 商品标识。
        out_product_id: 商户侧商品标识。
        product_type: 商品类型。
        product_name: 商品名称。
        category_id: 类目标识。
        brand_id: 品牌标识。
        head_imgs: 商品主图列表。
        verify_page: 核验页面。
        code_source_type: 码的来源类型。
        attr_kv_map: 属性键值表。
        skus: 商品规格列表。
        draft_status: 草稿状态。
        audit_result: 审核结果。
    """

    product_id: Optional[str] = Field(None, description="商品标识")
    out_product_id: Optional[str] = Field(None, description="商户侧商品标识")
    product_type: Optional[int] = Field(None, description="商品类型")
    product_name: Optional[str] = Field(None, description="商品名称")
    category_id: Optional[str] = Field(None, description="类目标识")
    brand_id: Optional[str] = Field(None, description="品牌标识")
    head_imgs: Optional[list[str]] = Field(None, description="商品主图列表")
    verify_page: Optional[GetLocalProductOnlineDataVerifyPage] = Field(
        None, description="核验页面"
    )
    code_source_type: Optional[int] = Field(None, description="码的来源类型")
    attr_kv_map: Optional[GetLocalProductDraftDataAttrKvMap] = Field(
        None, description="属性键值表"
    )
    skus: Optional[list[GetLocalProductDraftDataSkus]] = Field(
        None, description="商品规格列表"
    )
    draft_status: Optional[int] = Field(None, description="草稿状态")
    audit_result: Optional[GetLocalProductDraftDataAuditResult] = Field(
        None, description="审核结果"
    )


class GetLocalProductResponse(BaseResponse):
    """查询团购优惠详情的响应数据.

    Attributes:
        online_data: 商品线上数据，入参data_type==2时不返回该字段。
        draft_data: 商品草稿数据，入参data_type==1时不返回该字段。
    """

    online_data: Optional[GetLocalProductOnlineData] = Field(
        None, description="商品线上数据，入参data_type==2时不返回该字段"
    )
    draft_data: Optional[GetLocalProductDraftData] = Field(
        None, description="商品草稿数据，入参data_type==1时不返回该字段"
    )


class AddLocalProductRequest(BaseRequest):
    """添加团购优惠的请求参数.

    Attributes:
        out_product_id: 外部系统id，只作为商品字段存储，不用做索引。
        product_type: 券类型。1. 代金券；2. 兑换券；3. 次卡。创建后不支持修改。
        product_name: 团购商品名称，3 至 60 个字符，不能仅由数字或英文字母组成。
        category_id: 所选团购商品三级类目的 ID。
        brand_id: 店铺已生效的品牌资质对应的品牌 ID。
        head_imgs: 主图。
        product_qua_infos: 商品资质列表，所创建的商品需核验其他资质时填入（如酒店房间含早餐）。
        verify_page: 核销跳转出口。
        verify_at_store: 是否支持到店核销。1. 支持；0. 不支持。不填则默认1.支持。当选择0.不支持时，订单页面将不展示核销二维码，且必须填写verify_page参数。
        code_source_type: 1. 平台生成；2. 商家预存code，用户支付成功后平台发放。创建后不支持修改。
        attr_kv_map: 商品属性kv，具体字段参照团购商品结构体定义【代金券属性KV】或者【兑换券属性KV】小节。
        skus: 售卖单元，本接口不支持直接设置库存，请调用修改团购优惠库存的接口设置库存。
    """

    out_product_id: Optional[str] = Field(
        None, description="外部系统id，只作为商品字段存储，不用做索引。"
    )
    product_type: int = Field(
        description="券类型。1. 代金券；2. 兑换券；3. 次卡。创建后不支持修改。"
    )
    product_name: str = Field(
        min_length=3,
        max_length=60,
        description="团购商品名称，3 至 60 个字符，不能仅由数字或英文字母组成。",
    )
    category_id: str = Field(description="所选团购商品三级类目的 ID。")
    brand_id: str = Field(description="店铺已生效的品牌资质对应的品牌 ID。")
    head_imgs: List[str] = Field(description="主图。")
    product_qua_infos: Optional[
        Union[
            RequestObject[ProductQualification],
            List[RequestObject[ProductQualification]],
        ]
    ] = Field(
        None,
        description="商品资质列表，所创建的商品需核验其他资质时填入（如酒店房间含早餐）。",
    )
    verify_page: Optional[JSONObject] = Field(None, description="核销跳转出口。")
    verify_at_store: Optional[int] = Field(
        1,
        description="是否支持到店核销。1. 支持；0. 不支持。不填则默认1.支持。当选择0.不支持时，订单页面将不展示核销二维码，且必须填写verify_page参数。",
    )
    code_source_type: int = Field(
        description="1. 平台生成；2. 商家预存code，用户支付成功后平台发放。创建后不支持修改。"
    )
    attr_kv_map: JSONObject = Field(
        description="商品属性kv，具体字段参照团购商品结构体定义【代金券属性KV】或者【兑换券属性KV】小节。"
    )
    skus: List[JSONObject] = Field(
        description="售卖单元，本接口不支持直接设置库存，请调用修改团购优惠库存的接口设置库存。"
    )


class ListingProductRequest(BaseRequest):
    """上架团购商品的请求参数.

    Attributes:
        product_id: 平台生成的 id。
    """

    product_id: str = Field(description="平台生成的 id。")


class CancelAuditProductRequest(BaseRequest):
    """撤回商品审核的请求参数.

    Attributes:
        product_id: 平台生成的 id。
    """

    product_id: str = Field(description="平台生成的 id。")


class GetLocalProductListRequest(BaseRequest):
    """查询团购优惠列表的请求参数.

    Attributes:
        status: 商品状态，不填默认拉全部商品（不包含回收站）。
        page_size: 每页数量（默认10，不超过30）。
        next_key: 由上次请求返回，记录翻页的上下文。
    """

    status: Optional[int] = Field(
        None, description="商品状态，不填默认拉全部商品（不包含回收站）。"
    )
    page_size: Optional[int] = Field(
        10, le=30, description="每页数量（默认10，不超过30）。"
    )
    next_key: Optional[str] = Field(
        None, description="由上次请求返回，记录翻页的上下文。"
    )


class GetLocalProductRequest(BaseRequest):
    """查询团购优惠详情的请求参数.

    Attributes:
        product_id: 平台生成的id。
        data_type: 默认取1。1:获取线上数据, 2:获取草稿数据, 3:同时获取线上和草稿数据（注意：上架过的商品才有线上数据）。
    """

    product_id: str = Field(description="平台生成的id。")
    data_type: Optional[int] = Field(
        1,
        description="默认取1。1:获取线上数据, 2:获取草稿数据, 3:同时获取线上和草稿数据（注意：上架过的商品才有线上数据）。",
    )


class UpdateLocalAuditFreeRequest(BaseRequest):
    """免审更新团购优惠的请求参数.

    Attributes:
        product_id: 平台生成的id。
        skus: 每项须传平台分配的 sku_id（str）；sale_price 为该 SKU 的实际售价，单位分。
    """

    product_id: str = Field(description="平台生成的id。")
    skus: List[RequestObject[SkusFields]] = Field(
        description="每项须传平台分配的 sku_id（str）；sale_price 为该 SKU 的实际售价，单位分。"
    )


class UpdateLocalProductRequest(BaseRequest):
    """更新团购优惠的请求参数.

    Attributes:
        product_id: 平台生成的id。
        product_type: 券类型。1. 代金券；2. 兑换券；3. 次卡。创建后不支持修改。
        product_name: 团购商品名称，3 至 60 个字符，不能仅由数字或英文字母组成。
        category_id: 所选团购商品三级类目的 ID。
        brand_id: 店铺已生效的品牌资质对应的品牌 ID。
        head_imgs: 主图。
        product_qua_infos: 商品资质列表，所创建的商品需核验其他资质时填入（如酒店房间含早餐）。
        verify_page: 核销跳转出口，订单详情页可跳转至商家小程序核销。
        verify_at_store: 是否支持到店核销。1. 支持，0. 不支持。默认1.支持。当选择0.不支持时，订单页面将不展示核销二维码，且必须填写verify_page参数。
        code_source_type: 1. 平台生成；2. 商家自定义；3. 发券实时传code （实时发券模式暂不开放） 。创建后不支持修改。
        attr_kv_map: 商品属性kv，具体字段参照结构体定义【代金券属性KV】或者【兑换券属性KV】小节。
        skus: 售卖单元，更新时sku_id为必填项。
        out_product_id: 商户侧的商品标识。
    """

    product_id: str = Field(description="平台生成的id。")
    product_type: int = Field(
        description="券类型。1. 代金券；2. 兑换券；3. 次卡。创建后不支持修改。"
    )
    product_name: str = Field(
        min_length=3,
        max_length=60,
        description="团购商品名称，3 至 60 个字符，不能仅由数字或英文字母组成。",
    )
    category_id: str = Field(description="所选团购商品三级类目的 ID。")
    brand_id: str = Field(description="店铺已生效的品牌资质对应的品牌 ID。")
    head_imgs: List[str] = Field(description="主图。")
    product_qua_infos: Optional[
        Union[
            RequestObject[ProductQualification],
            List[RequestObject[ProductQualification]],
        ]
    ] = Field(
        None,
        description="商品资质列表，所创建的商品需核验其他资质时填入（如酒店房间含早餐）。",
    )
    verify_page: Optional[JSONObject] = Field(
        None, description="核销跳转出口，订单详情页可跳转至商家小程序核销。"
    )
    verify_at_store: Optional[int] = Field(
        1,
        description="是否支持到店核销。1. 支持，0. 不支持。默认1.支持。当选择0.不支持时，订单页面将不展示核销二维码，且必须填写verify_page参数。",
    )
    code_source_type: int = Field(
        description="1. 平台生成；2. 商家自定义；3. 发券实时传code （实时发券模式暂不开放） 。创建后不支持修改。"
    )
    attr_kv_map: JSONObject = Field(
        description="商品属性kv，具体字段参照结构体定义【代金券属性KV】或者【兑换券属性KV】小节。"
    )
    skus: List[JSONObject] = Field(description="售卖单元，更新时sku_id为必填项。")
    out_product_id: Optional[str] = Field(None, description="商户侧的商品标识。")


class DelistingProductRequest(BaseRequest):
    """下架团购商品的请求参数.

    Attributes:
        product_id: 平台生成的 id。
    """

    product_id: str = Field(description="平台生成的 id。")


class DeleteProductRequest(BaseRequest):
    """删除团购商品的请求参数.

    Attributes:
        product_id: 平台生成的 id。
    """

    product_id: str = Field(description="平台生成的 id。")
