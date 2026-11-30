from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.supplier.supply.supply_product import (
    AddSupplyProductRequest,
    AddSupplyProductResponse,
    CancelauditsupplyproductRequest,
    DeletesupplyproductRequest,
    DelistingsupplyproductRequest,
    ExternalProductMapPingNewRequest,
    ExternalProductMapPingNewResponse,
    GetCategoryProductRuleRequest,
    GetCategoryProductRuleResponse,
    GetSupplyProductListRequest,
    GetSupplyProductListResponse,
    GetSupplyProductRequest,
    GetSupplyProductResponse,
    ListingsupplyproductRequest,
    ProductClassifyRequest,
    ProductClassifyResponse,
    StatusResponse,
    UpdatesupplyproductauditfreeRequest,
    UpdateSupplyProductRequest,
    UpdateSupplyProductResponse,
)


class SupplyProductAPI(StoreAPI):
    @validate_request
    def getcategoryproductrule(
        self, *, cat_id: int, release_mode: int, brand_id: Optional[int] = None
    ) -> AccountResponse[GetCategoryProductRuleResponse]:
        """接口英文名：getcategoryproductrule

        该接口用于获取类目下商品发布规则。

        :param cat_id: 类目ID。
        :type cat_id: int
        :param release_mode: 发布模式。0: 普通模式；1: 极简模式。
        :type release_mode: int
        :param brand_id: 品牌ID。
        :type brand_id: Optional[int]
        :returns: GetCategoryProductRuleResponse 对象，包含 info、product_attr_list、sale_attr_list、product_qua_list 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCategoryProductRuleResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_getcategoryproductrule.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/getcategoryproductrule",
            json=GetCategoryProductRuleRequest(
                cat_id=cat_id, release_mode=release_mode, brand_id=brand_id
            ).to_payload(),
            result_processor=account_response_parser(GetCategoryProductRuleResponse),
        )

    @validate_request
    def addsupplyproduct(
        self,
        *,
        title: str,
        head_imgs: List[Any],
        cats: List[JSON],
        skus: List[JSON],
        short_title: Optional[str] = None,
        out_product_id: Optional[str] = None,
        aftersale_desc: Optional[str] = None,
        head_videos: Optional[List[JSON]] = None,
        desc_info: Optional[JSON] = None,
        attrs: Optional[List[JSON]] = None,
        spu_code: Optional[str] = None,
        brand_id: Optional[int] = None,
        product_qua_infos: Optional[List[JSON]] = None,
        deliver_method: Optional[int] = 0,
        express_info: Optional[JSON] = None,
        extra_service: Optional[JSON] = None,
        after_sale_info: Optional[JSON] = None,
        size_chart: Optional[JSON] = None,
        listing: Optional[int] = 0,
    ) -> AccountResponse[AddSupplyProductResponse]:
        """接口英文名：addsupplyproduct

        该接口用于添加货品。

        :param title: 货品标题，至少3个字符，最长120个字符。
        :type title: str
        :param head_imgs: 货品头图，至少3张，最多9张（部分类目至少4张）。
        :type head_imgs: List[Any]
        :param cats: 三级类目信息，必须选到第三级类目。
            每个元素使用以下字段。

            - cat_id（数值）

        :type cats: List[JSON]
        :param skus: SKU列表，长度最少为1，最大为500。
            每个元素使用以下字段。

            - out_sku_id（str，商家自定义sku ID）
            - thumb_img（str，sku缩略图）
            - price_info（对象，价格信息）
            - stock_num（数值，库存数量）
            - sku_code（str，sku编码）
            - bar_code（str，条形码）
            - sku_attrs（对象列表，sku规格属性列表）

        :type skus: List[JSON]
        :param short_title: 货品短标题。
        :type short_title: Optional[str]
        :param out_product_id: 商家自定义货品ID。
        :type out_product_id: Optional[str]
        :param aftersale_desc: 售后描述。
        :type aftersale_desc: Optional[str]
        :param head_videos: 视频头图，目前仅支持一个。
            每个元素使用以下字段。

            - video_url（str，原始视频url）

        :type head_videos: Optional[List[JSON]]
        :param desc_info: 货品详情。

            - imgs（列表，详情图片（至少1张，最多20张），url需以mmecimage.cn/p/开头）
            - desc（str，详情文本描述）

        :type desc_info: Optional[JSON]
        :param attrs: 货品参数属性。
            每个元素使用以下字段。

            - attr_key（str，属性键名（同一个货品不能重复））
            - attr_value（str，属性值）

        :type attrs: Optional[List[JSON]]
        :param spu_code: 货品编码。
        :type spu_code: Optional[str]
        :param brand_id: 品牌ID，无品牌则不填。
        :type brand_id: Optional[int]
        :param product_qua_infos: 货品资质信息。
            每个元素使用以下字段。

            - qua_id（数值，资质ID）
            - qua_url（列表，资质图片url列表）

        :type product_qua_infos: Optional[List[JSON]]
        :param deliver_method: 发货方式。0=快递发货（默认），1=无需快递。
        :type deliver_method: Optional[int]
        :param express_info: 运费信息。

            - template_id（数值，运费模板ID（deliver_method=1时不用填写））
            - weight（数值）

        :type express_info: Optional[JSON]
        :param extra_service: 额外的售后服务。

            - seven_day_return（数值，是否支持七天无理由退货）

        :type extra_service: Optional[JSON]
        :param after_sale_info: 售后/退货地址。

            - after_sale_address_id（数值）

        :type after_sale_info: Optional[JSON]
        :param size_chart: 尺码表信息。

            - enable（bool，是否启用尺码表）
            - specification_list（对象列表，具体的尺码规格列表）

        :type size_chart: Optional[JSON]
        :param listing: 添加完成后是否立即上架。0=否（默认），1=是。
        :type listing: Optional[int]
        :returns: AddSupplyProductResponse 对象，业务结果位于 data，其中的字段有 product_id、create_time。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddSupplyProductResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_addsupplyproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/product/add",
            json=AddSupplyProductRequest(
                title=title,
                short_title=short_title,
                out_product_id=out_product_id,
                aftersale_desc=aftersale_desc,
                head_imgs=head_imgs,
                head_videos=head_videos,
                desc_info=desc_info,
                cats=cats,
                attrs=attrs,
                spu_code=spu_code,
                brand_id=brand_id,
                product_qua_infos=product_qua_infos,
                skus=skus,
                deliver_method=deliver_method,
                express_info=express_info,
                extra_service=extra_service,
                after_sale_info=after_sale_info,
                size_chart=size_chart,
                listing=listing,
            ).to_payload(),
            result_processor=account_response_parser(AddSupplyProductResponse),
        )

    @validate_request
    def updatesupplyproduct(
        self,
        *,
        product_id: str,
        title: str,
        head_imgs: List[Any],
        cats: List[JSON],
        skus: List[JSON],
        short_title: Optional[str] = None,
        aftersale_desc: Optional[str] = None,
        head_videos: Optional[List[JSON]] = None,
        desc_info: Optional[JSON] = None,
        attrs: Optional[List[JSON]] = None,
        spu_code: Optional[str] = None,
        brand_id: Optional[int] = None,
        product_qua_infos: Optional[List[JSON]] = None,
        deliver_method: Optional[int] = 0,
        express_info: Optional[JSON] = None,
        extra_service: Optional[JSON] = None,
        after_sale_info: Optional[JSON] = None,
        size_chart: Optional[JSON] = None,
        listing: Optional[int] = 0,
    ) -> AccountResponse[UpdateSupplyProductResponse]:
        """接口英文名：updatesupplyproduct

        该接口用于更新货品。

        :param product_id: 货品ID。
        :type product_id: str
        :param title: 货品标题，至少3个字符，最长120个字符。
        :type title: str
        :param head_imgs: 货品头图，至少3张，最多9张（部分类目至少4张）。
        :type head_imgs: List[Any]
        :param cats: 三级类目信息，必须选到第三级类目。
            每个元素使用以下字段。

            - cat_id（数值）

        :type cats: List[JSON]
        :param skus: SKU列表，长度最少为1，最大为500。
            每个元素使用以下字段。

            - sku_id（数值，若填了已存在sku_id，则进行更新sku操作，否则新增sku）
            - thumb_img（str，sku缩略图）
            - price_info（对象，价格信息）
            - stock_num（数值，库存数量）
            - stock_diff（对象，库存增减信息）
            - sku_code（str，sku编码）
            - bar_code（str，条形码）
            - sku_attrs（对象列表，sku规格属性列表）

        :type skus: List[JSON]
        :param short_title: 货品短标题。
        :type short_title: Optional[str]
        :param aftersale_desc: 售后描述。
        :type aftersale_desc: Optional[str]
        :param head_videos: 视频头图，目前仅支持一个。
            每个元素使用以下字段。

            - video_url（str，原始视频url）

        :type head_videos: Optional[List[JSON]]
        :param desc_info: 货品详情。

            - imgs（列表，详情图片（至少1张，最多20张），url需以mmecimage.cn/p/开头）
            - desc（str，详情文本描述）

        :type desc_info: Optional[JSON]
        :param attrs: 货品参数属性。
            每个元素使用以下字段。

            - attr_key（str，属性键名（同一个货品不能重复））
            - attr_value（str，属性值）

        :type attrs: Optional[List[JSON]]
        :param spu_code: 货品编码。
        :type spu_code: Optional[str]
        :param brand_id: 品牌ID，无品牌则不填。
        :type brand_id: Optional[int]
        :param product_qua_infos: 货品资质信息。
            每个元素使用以下字段。

            - qua_id（数值，资质ID）
            - qua_url（列表，资质图片url列表）

        :type product_qua_infos: Optional[List[JSON]]
        :param deliver_method: 发货方式。0=快递发货（默认），1=无需快递。
        :type deliver_method: Optional[int]
        :param express_info: 运费信息。

            - template_id（数值，运费模板ID（deliver_method=1时不用填写））
            - weight（数值）

        :type express_info: Optional[JSON]
        :param extra_service: 额外的售后服务。

            - seven_day_return（数值，是否支持七天无理由退货）

        :type extra_service: Optional[JSON]
        :param after_sale_info: 售后/退货地址。

            - after_sale_address_id（数值）

        :type after_sale_info: Optional[JSON]
        :param size_chart: 尺码表信息。

            - enable（bool，是否启用尺码表）
            - specification_list（对象列表，具体的尺码规格列表）

        :type size_chart: Optional[JSON]
        :param listing: 更新完成后是否立即上架。0=否（默认），1=是。
        :type listing: Optional[int]
        :returns: UpdateSupplyProductResponse 对象，业务结果位于 data，其中的字段有 product_id、update_time。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UpdateSupplyProductResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_updatesupplyproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/product/update",
            json=UpdateSupplyProductRequest(
                product_id=product_id,
                title=title,
                short_title=short_title,
                aftersale_desc=aftersale_desc,
                head_imgs=head_imgs,
                head_videos=head_videos,
                desc_info=desc_info,
                cats=cats,
                attrs=attrs,
                spu_code=spu_code,
                brand_id=brand_id,
                product_qua_infos=product_qua_infos,
                skus=skus,
                deliver_method=deliver_method,
                express_info=express_info,
                extra_service=extra_service,
                after_sale_info=after_sale_info,
                size_chart=size_chart,
                listing=listing,
            ).to_payload(),
            result_processor=account_response_parser(UpdateSupplyProductResponse),
        )

    @validate_request
    def getsupplyproduct(
        self, *, product_id: str, data_type: Optional[int] = 1
    ) -> AccountResponse[GetSupplyProductResponse]:
        """接口英文名：getsupplyproduct

        该接口用于获取货品详情。

        :param product_id: 货品ID。
        :type product_id: str
        :param data_type: 默认取1 1:获取线上数据 2:获取草稿数据 3:同时获取线上和草稿数据（注意：上架过的货品才有线上数据）。
        :type data_type: Optional[int]
        :returns: GetSupplyProductResponse 对象，包含 product、edit_product。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetSupplyProductResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_getsupplyproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/product/get",
            json=GetSupplyProductRequest(
                product_id=product_id, data_type=data_type
            ).to_payload(),
            result_processor=account_response_parser(GetSupplyProductResponse),
        )

    @validate_request
    def getsupplyproductlist(
        self,
        *,
        page_size: int = 10,
        status: Optional[int] = None,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetSupplyProductListResponse]:
        """接口英文名：getsupplyproductlist

        该接口用于获取货品列表。

        :param page_size: 每页数量（默认10，不超过30）。
        :type page_size: int
        :param status: 货品状态，不填默认拉全部货品。
        :type status: Optional[int]
        :param next_key: 由上次请求返回，记录翻页的上下文。
        :type next_key: Optional[str]
        :returns: GetSupplyProductListResponse 对象，包含 product_ids、next_key、total_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetSupplyProductListResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_getsupplyproductlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/product/list/get",
            json=GetSupplyProductListRequest(
                status=status, page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=account_response_parser(GetSupplyProductListResponse),
        )

    @validate_request
    def deletesupplyproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：deletesupplyproduct

        该接口用于删除货品。

        :param product_id: 货品ID。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_deletesupplyproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/product/delete",
            json=DeletesupplyproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def listingsupplyproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：listingsupplyproduct

        该接口用于上架货品。

        :param product_id: 货品ID。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_listingsupplyproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/product/listing",
            json=ListingsupplyproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def delistingsupplyproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：delistingsupplyproduct

        该接口用于下架货品。

        :param product_id: 货品ID。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_delistingsupplyproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/product/delisting",
            json=DelistingsupplyproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def cancelauditsupplyproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：cancelauditsupplyproduct

        该接口用于撤回货品审核。

        :param product_id: 货品ID。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_cancelauditsupplyproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/product/audit/cancel",
            json=CancelauditsupplyproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def updatesupplyproductauditfree(
        self,
        *,
        product_id: int,
        skus: List[JSON],
        spu_code: Optional[str] = None,
        express_info: Optional[JSON] = None,
        extra_service: Optional[JSON] = None,
        deliver_method: Optional[int] = 0,
        after_sale_info: Optional[JSON] = None,
    ) -> StatusResponse:
        """接口英文名：updatesupplyproductauditfree

        该接口用于免审更新货品。

        :param product_id: 货品ID。
        :type product_id: int
        :param skus: 需要进行更新的sku。
            每个元素使用以下字段。

            - sku_id（数值，更新时必填sku_id）
            - sku_code（str，sku编码）
            - stock_diff（对象，库存增减信息）
            - price_info（对象，价格信息）
            - is_delete（数值，是否要删除当前sku）
            - status（数值，更新sku状态）

        :type skus: List[JSON]
        :param spu_code: 货品编码。
        :type spu_code: Optional[str]
        :param express_info: 运费信息。

            - template_id（数值，运费模板ID）
            - weight（数值，货品重量，单位克）

        :type express_info: Optional[JSON]
        :param extra_service: 额外服务。

            - seven_day_return（数值，是否支持七天无理由退货）

        :type extra_service: Optional[JSON]
        :param deliver_method: 发货方式：0-快递发货（默认），1-无需快递。
        :type deliver_method: Optional[int]
        :param after_sale_info: 售后/退货地址。

            - after_sale_address_id（数值，售后/退货地址id）

        :type after_sale_info: Optional[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_updatesupplyproductauditfree.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/product/auditfree",
            json=UpdatesupplyproductauditfreeRequest(
                product_id=product_id,
                spu_code=spu_code,
                skus=skus,
                express_info=express_info,
                extra_service=extra_service,
                deliver_method=deliver_method,
                after_sale_info=after_sale_info,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def product_classify(
        self,
        *,
        req_type: int,
        head_imgs: List[Any],
        title: Optional[str] = None,
        cat_id: Optional[str] = None,
    ) -> AccountResponse[ProductClassifyResponse]:
        """接口英文名：product_classify

        该接口用于根据商品信息推荐类目。

        :param req_type: 请求类型。1=基于标题和主图推断商品类目，2=基于商品内容判断是否类目错放。
        :type req_type: int
        :param head_imgs: 货品主图, 至少传入一个有效的头图 url。
        :type head_imgs: List[Any]
        :param title: 货品标题。
        :type title: Optional[str]
        :param cat_id: 类目 id, 请求类型为 2 时必填。
        :type cat_id: Optional[str]
        :returns: ProductClassifyResponse 对象，包含 categories、wrong_cat。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ProductClassifyResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_product_classify.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/category/classify",
            json=ProductClassifyRequest(
                req_type=req_type, title=title, head_imgs=head_imgs, cat_id=cat_id
            ).to_payload(),
            result_processor=account_response_parser(ProductClassifyResponse),
        )

    @validate_request
    def externalproductmappingnew(
        self,
        *,
        cat_id: int,
        head_imgs: List[Any],
        title: str,
        external_category_name: Optional[str] = None,
        detail_imgs: Optional[List[Any]] = None,
        external_attributes: Optional[List[JSON]] = None,
    ) -> AccountResponse[ExternalProductMapPingNewResponse]:
        """接口英文名：externalproductmappingnew

        该接口用于映射并推荐商品属性。

        :param cat_id: 叶子类目 id。
        :type cat_id: int
        :param head_imgs: 主图，至少传一张。
        :type head_imgs: List[Any]
        :param title: 货品标题。
        :type title: str
        :param external_category_name: 外部货品类目名称。
        :type external_category_name: Optional[str]
        :param detail_imgs: 详情图。
        :type detail_imgs: Optional[List[Any]]
        :param external_attributes: 属性列表。
            每个元素使用以下字段。

            - key（str，外部属性 key）
            - value（str，外部属性值）

        :type external_attributes: Optional[List[JSON]]
        :returns: ExternalProductMapPingNewResponse 对象中的 attributes 表示映射属性结果。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ExternalProductMapPingNewResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_externalproductmappingnew.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/externalproductmappingnew",
            json=ExternalProductMapPingNewRequest(
                cat_id=cat_id,
                external_category_name=external_category_name,
                head_imgs=head_imgs,
                detail_imgs=detail_imgs,
                title=title,
                external_attributes=external_attributes,
            ).to_payload(),
            result_processor=account_response_parser(ExternalProductMapPingNewResponse),
        )
