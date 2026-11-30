from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.channels_shop_product.shop import (
    AddProductRequest,
    AddProductResponse,
    AddProductThirdPartySourceRequest,
    AddProductThirdPartySourceResponse,
    BegintimingsaleRequest,
    CancelauditproductRequest,
    CanceltimingsaleRequest,
    CategoryprecheckRequest,
    CategoryprecheckResponse,
    DeleteproductRequest,
    DelistingproductRequest,
    ExternalProductMapPingNewRequest,
    ExternalProductMapPingNewResponse,
    ExternalProductMapPingRequest,
    ExternalProductMapPingResponse,
    GetProductAuditQuotaRequest,
    GetProductAuditQuotaResponse,
    GetProductAuditStrategyResponse,
    GetProducth5UrlRequest,
    GetProducth5UrlResponse,
    GetProductListRequest,
    GetProductListResponse,
    GetProductQrCodeRequest,
    GetProductQrCodeResponse,
    GetProductRequest,
    GetProductResponse,
    GetProductrestrictedinfoRequest,
    GetProductrestrictedinfoResponse,
    GetProductSchemeRequest,
    GetProductSchemeResponse,
    GetProductTagLinkRequest,
    GetProductTagLinkResponse,
    ListingproductRequest,
    ProductbrandrecommendRequest,
    ProductbrandrecommendResponse,
    ProductClassifyRequest,
    ProductClassifyResponse,
    SetproductauditstrategyRequest,
    StatusResponse,
    UpdateproductauditfreeRequest,
    UpdateProductRequest,
    UpdateProductResponse,
)


class ShopAPI(StoreAPI):
    @validate_request
    def addproduct(
        self,
        *,
        title: str,
        head_imgs: List[Any],
        skus: List[JSON],
        out_product_id: Optional[str] = None,
        sub_title: Optional[str] = None,
        short_title: Optional[str] = None,
        deliver_method: Optional[int] = 0,
        deliver_acct_type: Optional[List[int]] = None,
        desc_info: Optional[JSON] = None,
        cats: Optional[List[JSON]] = None,
        cats_v2: Optional[List[JSON]] = None,
        attrs: Optional[List[JSON]] = None,
        spu_code: Optional[str] = None,
        brand_id: Optional[str] = None,
        qualifications: Optional[List[Any]] = None,
        product_qua_infos: Optional[List[JSON]] = None,
        express_info: Optional[JSON] = None,
        aftersale_desc: Optional[str] = None,
        limited_info: Optional[JSON] = None,
        extra_service: Optional[JSON] = None,
        listing: Optional[int] = 0,
        after_sale_info: Optional[JSON] = None,
        size_chart: Optional[JSON] = None,
        hide_in_window: Optional[int] = None,
        release_mode: Optional[int] = None,
        timing_onsale_info: Optional[JSON] = None,
        head_videos: Optional[JSON] = None,
        spu_deliver_info: Optional[JSON] = None,
        supply_source: Optional[JSON] = None,
        vertical_head_imgs: Optional[List[Any]] = None,
        white_bg_imgs: Optional[List[Any]] = None,
        channel_info: Optional[JSON] = None,
        face_activation: Optional[JSON] = None,
    ) -> AccountResponse[AddProductResponse]:
        """接口英文名：addproduct

        该接口用于添加商品。

        :param title: 商品标题须含 1 至 60 个有效字符。每个汉字、字母或数字计一个字符，标题不能仅由数字或英文字母组成。
        :type title: str
        :param head_imgs: 主图，多张，列表，最少 3 张（食品饮料和生鲜类目商品最少 4 张），最多 9 张。
        :type head_imgs: List[Any]
        :param skus: 商品 SKU ，长度最少为 1 ，最大为 500。
            每个元素使用以下字段。

            - out_sku_id（str）
            - thumb_img（str，sku 小图）
            - sale_price（数值，售卖价格，以分为单位，不超过 1000000000 （ 1000 万元））
            - stock_num（数值，库存）
            - sku_code（str，sku 编码（商家自定义编码），最多 100 字符）
            - bar_code（str，sku 条形码）
            - sku_attrs（对象列表，规格）
            - sku_deliver_info（对象，sku预售信息）

        :type skus: List[JSON]
        :param out_product_id: 商家自定义商品 ID ，小店后台不作任何唯一性约束，开发者自行保证，一旦添加成功后该字段无法修改，最多 128 字符。
        :type out_product_id: Optional[str]
        :param sub_title: 副标题，最多 18 字符。
        :type sub_title: Optional[str]
        :param short_title: 商品短标题，最多 20 字符，用在礼物单等场景的对外展示上，如果没有填写该字段，默认展示商品标题 title 字段的内容。
        :type short_title: Optional[str]
        :param deliver_method: 发货方式： 0-快递发货，1-无需快递，手机号发货，3-无需快递，可选发货账号类型，默认为 0 ，若为无需快递，则无需填写运费模版 id。
        :type deliver_method: Optional[int]
        :param deliver_acct_type: 发货账号： 1-微信 openid ，2-QQ 号，3-手机号，4-邮箱。
        :type deliver_acct_type: Optional[List[int]]
        :param desc_info: 商品详情。

            - imgs（列表）
            - desc（str，商品详情文本）

        :type desc_info: Optional[JSON]
        :param cats: 商品类目，大小恒等于 3 （一二三级类目），商品上架后不可修改一级类目。
            每个元素使用以下字段。

            - cat_id（数值）

        :type cats: Optional[List[JSON]]
        :param cats_v2: 商品类目，新类目树结构，商品上架后不可修改一级类目。
            每个元素使用以下字段。

            - cat_id（数值）

        :type cats_v2: Optional[List[JSON]]
        :param attrs: 商品参数，部分类目有必填的参数，具体参考获取类目信息中的字段 attr.product_attr_list[].is_required。
            每个元素使用以下字段。

            - attr_key（str，属性键 key （属性自定义用））
            - attr_value（str）

        :type attrs: Optional[List[JSON]]
        :param spu_code: 商家编码。
        :type spu_code: Optional[str]
        :param brand_id: 品牌 id ，无品牌为“2100000000”。
        :type brand_id: Optional[str]
        :param qualifications: 已废弃，该字段被 product_qua_infos 代替。
        :type qualifications: Optional[List[Any]]
        :param product_qua_infos: 商品资质列表，取代 qualifications 字段。
            每个元素使用以下字段。

            - qua_id（数值）
            - qua_url（列表，商品资质图片列表（单个商品资质 id 下，最多 10 张））

        :type product_qua_infos: Optional[List[JSON]]
        :param express_info: 运费信息。

            - template_id（str）
            - weight（数值）
            - express_type（数值，是否开启“偏远地区中转集运”）

        :type express_info: Optional[JSON]
        :param aftersale_desc: 售后说明。
        :type aftersale_desc: Optional[str]
        :param limited_info: 限购信息。

            - period_type（数值）
            - limited_buy_num（数值，限购数量）

        :type limited_info: Optional[JSON]
        :param extra_service: 额外服务配置。平台可按商品类目修正不符合规则的服务选项，如关闭该类目不支持的运费险。

            - seven_day_return（数值）
            - freight_insurance（数值，是否支持运费险， 0-不支持运费险， 1-支持运费险）
            - damage_guarantee（数值，是否支持坏损包退）
            - fake_one_pay_three（数值，是否支持假一赔三）
            - exchange_support（数值，是否支持换货）
            - onsite_installation（数值，是否支持上门安装）

        :type extra_service: Optional[JSON]
        :param listing: 添加完成后是否立即上架。 1=是，0=否；默认 0。
        :type listing: Optional[int]
        :param after_sale_info: 售后/退货地址。

            - after_sale_address_id（数值）

        :type after_sale_info: Optional[JSON]
        :param size_chart: 尺码表。

            - enable（bool，是否启用尺码表）
            - specification_list（对象列表，尺码表，启用尺码表时必填）

        :type size_chart: Optional[JSON]
        :param hide_in_window: 是否在店铺首页隐藏。 0=不隐藏，1=隐藏。
        :type hide_in_window: Optional[int]
        :param release_mode: 发布模式。 0=普通模式，1=极简模式。
        :type release_mode: Optional[int]
        :param timing_onsale_info: 商品待开售信息。

            - status（数值，状态枚举）
            - onsale_time（时间戳，开售时间，秒级时间戳， 0 为未配置时间）
            - is_hide_price（数值，是否隐藏价格）

        :type timing_onsale_info: Optional[JSON]
        :param head_videos: 商品头图视频，最多上传 1 个。

            - video_url（str，视频链接 url ，请先通过上传接口上传视频获取 url）

        :type head_videos: Optional[JSON]
        :param spu_deliver_info: spu 维度配置全部 sku 预售规则。

            - sku_deliver_info（对象，sku 的预售配置）
            - is_spu_range（数值，是否生效(生效情况下 sku 数组中对单 sku 的预售配置将无效,以这里为准)）

        :type spu_deliver_info: Optional[JSON]
        :param supply_source: 供货货品（商品来源）信息。

            - supply_source（数值，供货来源， 0=小店自营商品，2=第三方商品）
            - third_party_source_id（数值）

        :type supply_source: Optional[JSON]
        :param vertical_head_imgs: 3:4主图，最多1张，尺寸比例要求3:4。
        :type vertical_head_imgs: Optional[List[Any]]
        :param white_bg_imgs: 纯色底图，最多1张，尺寸比例要求1:1。
        :type white_bg_imgs: Optional[List[Any]]
        :param channel_info: 商品渠道角色信息，仅灰度内商家传入有效，其他商家传入时该字段被忽略。

            - channel_role（数值）
            - master_product_id（str，主品商品 id ，仅 channel_role=2 时必填，且主品须为本店铺在架商品）

        :type channel_info: Optional[JSON]
        :param face_activation: 当面激活服务设置。

            - is_open（数值）
            - collect_standard_id（数值）

        :type face_activation: Optional[JSON]
        :returns: AddProductResponse 对象，业务结果位于 data，其中的字段有 product_id、create_time。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddProductResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_addproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/add",
            json=AddProductRequest(
                out_product_id=out_product_id,
                title=title,
                sub_title=sub_title,
                short_title=short_title,
                head_imgs=head_imgs,
                deliver_method=deliver_method,
                deliver_acct_type=deliver_acct_type,
                desc_info=desc_info,
                cats=cats,
                cats_v2=cats_v2,
                attrs=attrs,
                spu_code=spu_code,
                brand_id=brand_id,
                qualifications=qualifications,
                product_qua_infos=product_qua_infos,
                express_info=express_info,
                aftersale_desc=aftersale_desc,
                limited_info=limited_info,
                extra_service=extra_service,
                skus=skus,
                listing=listing,
                after_sale_info=after_sale_info,
                size_chart=size_chart,
                hide_in_window=hide_in_window,
                release_mode=release_mode,
                timing_onsale_info=timing_onsale_info,
                head_videos=head_videos,
                spu_deliver_info=spu_deliver_info,
                supply_source=supply_source,
                vertical_head_imgs=vertical_head_imgs,
                white_bg_imgs=white_bg_imgs,
                channel_info=channel_info,
                face_activation=face_activation,
            ).to_payload(),
            result_processor=account_response_parser(AddProductResponse),
        )

    @validate_request
    def deleteproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：deleteproduct

        该接口用于删除商品。

        :param product_id: 商品 ID （赠品 ID ）。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_deleteproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/delete",
            json=DeleteproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getproduct(
        self, *, product_id: str, data_type: Optional[int] = 1
    ) -> AccountResponse[GetProductResponse]:
        """接口英文名：getproduct

        该接口用于获取商品。

        :param product_id: 商品ID。
        :type product_id: str
        :param data_type: 默认取1 1:获取线上数据 2:获取草稿数据 3:同时获取线上和草稿数据（注意：上架过的商品才有线上数据）。
        :type data_type: Optional[int]
        :returns: GetProductResponse 对象，包含 product、edit_product、sale_limit_info、info_score 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProductResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/get",
            json=GetProductRequest(
                product_id=product_id, data_type=data_type
            ).to_payload(),
            result_processor=account_response_parser(GetProductResponse),
        )

    @validate_request
    def getproductlist(
        self,
        *,
        page_size: int = 10,
        status: Optional[int] = None,
        next_key: Optional[str] = None,
        master_product_id: Optional[str] = None,
    ) -> AccountResponse[GetProductListResponse]:
        """接口英文名：getproductlist

        该接口用于获取商品列表。

        :param page_size: 每页数量（默认 10 ，不超过 30 ）。
        :type page_size: int
        :param status: 商品状态，不填默认拉全部商品（不包含从未上架的草稿和回收站商品）。
        :type status: Optional[int]
        :param next_key: 由上次请求返回，记录翻页的上下文。
        :type next_key: Optional[str]
        :param master_product_id: 主品商品 id。
        :type master_product_id: Optional[str]
        :returns: GetProductListResponse 对象，包含 product_ids、next_key、total_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProductListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/list/get",
            json=GetProductListRequest(
                status=status,
                page_size=page_size,
                next_key=next_key,
                master_product_id=master_product_id,
            ).to_payload(),
            result_processor=account_response_parser(GetProductListResponse),
        )

    @validate_request
    def updateproduct(
        self,
        *,
        title: str,
        head_imgs: List[Any],
        skus: List[JSON],
        product_id: Optional[str] = None,
        sub_title: Optional[str] = None,
        short_title: Optional[str] = None,
        deliver_method: Optional[int] = 0,
        deliver_acct_type: Optional[List[int]] = None,
        desc_info: Optional[JSON] = None,
        cats: Optional[List[JSON]] = None,
        cats_v2: Optional[List[JSON]] = None,
        attrs: Optional[List[JSON]] = None,
        spu_code: Optional[str] = None,
        brand_id: Optional[str] = None,
        qualifications: Optional[List[Any]] = None,
        product_qua_infos: Optional[List[JSON]] = None,
        express_info: Optional[JSON] = None,
        aftersale_desc: Optional[str] = None,
        limited_info: Optional[JSON] = None,
        extra_service: Optional[JSON] = None,
        listing: Optional[int] = 0,
        after_sale_info: Optional[JSON] = None,
        size_chart: Optional[JSON] = None,
        hide_in_window: Optional[int] = None,
        timing_onsale_info: Optional[JSON] = None,
        release_mode: Optional[int] = None,
        head_videos: Optional[JSON] = None,
        spu_deliver_info: Optional[JSON] = None,
        supply_source: Optional[JSON] = None,
        vertical_head_imgs: Optional[List[Any]] = None,
        white_bg_imgs: Optional[List[Any]] = None,
        channel_info: Optional[JSON] = None,
        face_activation: Optional[JSON] = None,
    ) -> AccountResponse[UpdateProductResponse]:
        """接口英文名：updateproduct

        该接口用于更新商品。

        :param title: 商品标题须含 1 至 60 个有效字符。每个汉字、字母或数字计一个字符，标题不能仅由数字或英文字母组成。
        :type title: str
        :param head_imgs: 主图，多张，列表，最少 3 张（食品饮料和生鲜类目商品最少 4 张），最多 9 张。
        :type head_imgs: List[Any]
        :param skus: 商品 SKU ，长度最少为 1 ，最大为 500。
            每个元素使用以下字段。

            - sku_id（数值，若填了已存在 sku_id ，则进行更新 sku 操作，否则新增 sku）
            - out_sku_id（str）
            - thumb_img（str，sku 小图）
            - sale_price（数值，售卖价格，以分为单位，不超过 1000000000 （ 1000 万元））
            - stock_num（数值，库存）
            - sku_code（str，sku 编码（商家自定义编码），最多 100 字符）
            - bar_code（str，商品条形码/69 码）
            - sku_attrs（对象列表，规格）
            - status（数值，sku 上下架状态）
            - sku_deliver_info（对象，sku 预售信息）

        :type skus: List[JSON]
        :param product_id: 小店内部商品 ID。
        :type product_id: Optional[str]
        :param sub_title: 副标题，最多 18 字符。
        :type sub_title: Optional[str]
        :param short_title: 商品短标题，最多 20 字符，用在礼物单等场景的对外展示上，如果没有填写该字段，默认展示商品标题 title 字段的内容。
        :type short_title: Optional[str]
        :param deliver_method: 发货方式： 0-快递发货，1-无需快递，手机号发货，3-无需快递，可选发货账号类型，默认为 0 ，若为无需快递，则无需填写运费模版 id。
        :type deliver_method: Optional[int]
        :param deliver_acct_type: 发货账号： 1-微信 openid ，2-QQ 号，3-手机号，4-邮箱。
        :type deliver_acct_type: Optional[List[int]]
        :param desc_info: 商品详情。

            - imgs（列表）
            - desc（str，商品详情文本）

        :type desc_info: Optional[JSON]
        :param cats: 商品类目，大小恒等于 3 （一二三级类目），商品上架后不可修改一级类目。
            每个元素使用以下字段。

            - cat_id（数值）

        :type cats: Optional[List[JSON]]
        :param cats_v2: 商品类目，新类目树结构，商品上架后不可修改一级类目。
            每个元素使用以下字段。

            - cat_id（str）

        :type cats_v2: Optional[List[JSON]]
        :param attrs: 商品参数，部分类目有必填的参数，具体参考获取类目信息中的字段 attr.product_attr_list[].is_required。
            每个元素使用以下字段。

            - attr_key（str，属性键 key （属性自定义用））
            - attr_value（str）

        :type attrs: Optional[List[JSON]]
        :param spu_code: 商家编码。
        :type spu_code: Optional[str]
        :param brand_id: 品牌 id ，无品牌为“2100000000”。
        :type brand_id: Optional[str]
        :param qualifications: 已废弃，该字段被 product_qua_infos 代替。
        :type qualifications: Optional[List[Any]]
        :param product_qua_infos: 商品资质列表，取代 qualifications 字段。
            每个元素使用以下字段。

            - qua_id（数值）
            - qua_url（列表，商品资质图片列表（单个商品资质 id 下，最多 10 张））

        :type product_qua_infos: Optional[List[JSON]]
        :param express_info: 运费信息。

            - template_id（str）
            - weight（数值）
            - express_type（数值，是否开启“偏远地区中转集运”）

        :type express_info: Optional[JSON]
        :param aftersale_desc: 售后说明。
        :type aftersale_desc: Optional[str]
        :param limited_info: 限购信息。

            - period_type（数值）
            - limited_buy_num（数值，限购数量）

        :type limited_info: Optional[JSON]
        :param extra_service: 额外服务。

            - seven_day_return（数值）
            - freight_insurance（数值，是否支持运费险， 0-不支持运费险， 1-支持运费险）
            - damage_guarantee（数值，是否支持坏损包退， 0-不支持坏损包退， 1-支持坏损包退）
            - fake_one_pay_three（数值，是否支持假一赔三， 0-不支持假一赔三， 1-支持假一赔三）
            - exchange_support（数值，是否支持换货）
            - onsite_installation（数值，是否支持上门安装）

        :type extra_service: Optional[JSON]
        :param listing: 添加完成后是否立即上架。 1=是，0=否；默认 0。
        :type listing: Optional[int]
        :param after_sale_info: 售后/退货地址。

            - after_sale_address_id（数值）

        :type after_sale_info: Optional[JSON]
        :param size_chart: 尺码表。

            - enable（bool，是否启用尺码表）
            - specification_list（对象列表，尺码表，启用尺码表时必填）

        :type size_chart: Optional[JSON]
        :param hide_in_window: 是否在店铺首页隐藏。 0=不隐藏，1=隐藏。
        :type hide_in_window: Optional[int]
        :param timing_onsale_info: 商品待开售信息。

            - status（数值，状态枚举）
            - onsale_time（时间戳，开售时间，秒级时间戳， 0 为未配置时间）
            - is_hide_price（数值，是否隐藏价格）

        :type timing_onsale_info: Optional[JSON]
        :param release_mode: 发布模式。 0=普通模式，1=极简模式。
        :type release_mode: Optional[int]
        :param head_videos: 商品头图视频，最多上传 1 个。

            - video_url（str，视频链接 url ，请先通过上传接口上传视频获取 url）

        :type head_videos: Optional[JSON]
        :param spu_deliver_info: spu 维度配置全部 sku 预售规则。

            - sku_deliver_info（对象，sku 预售配置）
            - is_spu_range（数值，是否生效）

        :type spu_deliver_info: Optional[JSON]
        :param supply_source: 供货货品（商品来源）信息。

            - supply_source（数值，供货来源， 0=小店自营商品，2=第三方商品）
            - third_party_source_id（数值）

        :type supply_source: Optional[JSON]
        :param vertical_head_imgs: 3:4主图，最多1张，尺寸比例要求3:4。
        :type vertical_head_imgs: Optional[List[Any]]
        :param white_bg_imgs: 纯色底图，最多1张，尺寸比例要求1:1。
        :type white_bg_imgs: Optional[List[Any]]
        :param channel_info: 商品渠道角色信息，仅灰度内商家传入有效，其他商家传入时该字段被忽略。

            - channel_role（数值）
            - master_product_id（str，主品商品 id ，仅 channel_role=2 时必填，且主品须为本店铺在架商品）

        :type channel_info: Optional[JSON]
        :param face_activation: 当面激活服务设置。

            - is_open（数值）
            - collect_standard_id（数值）

        :type face_activation: Optional[JSON]
        :returns: UpdateProductResponse 对象，业务结果位于 data，其中的字段有 product_id、update_time。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UpdateProductResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_updateproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/update",
            json=UpdateProductRequest(
                product_id=product_id,
                title=title,
                sub_title=sub_title,
                short_title=short_title,
                head_imgs=head_imgs,
                deliver_method=deliver_method,
                deliver_acct_type=deliver_acct_type,
                desc_info=desc_info,
                cats=cats,
                cats_v2=cats_v2,
                attrs=attrs,
                spu_code=spu_code,
                brand_id=brand_id,
                qualifications=qualifications,
                product_qua_infos=product_qua_infos,
                express_info=express_info,
                aftersale_desc=aftersale_desc,
                limited_info=limited_info,
                extra_service=extra_service,
                skus=skus,
                listing=listing,
                after_sale_info=after_sale_info,
                size_chart=size_chart,
                hide_in_window=hide_in_window,
                timing_onsale_info=timing_onsale_info,
                release_mode=release_mode,
                head_videos=head_videos,
                spu_deliver_info=spu_deliver_info,
                supply_source=supply_source,
                vertical_head_imgs=vertical_head_imgs,
                white_bg_imgs=white_bg_imgs,
                channel_info=channel_info,
                face_activation=face_activation,
            ).to_payload(),
            result_processor=account_response_parser(UpdateProductResponse),
        )

    @validate_request
    def updateproductauditfree(
        self,
        *,
        product_id: int,
        skus: List[JSON],
        spu_code: Optional[str] = None,
        limited_info: Optional[JSON] = None,
        express_info: Optional[JSON] = None,
        extra_service: Optional[JSON] = None,
        deliver_method: Optional[int] = 0,
        hide_in_window: Optional[int] = None,
        timing_onsale_info: Optional[JSON] = None,
        spu_deliver_info: Optional[JSON] = None,
        after_sale_info: Optional[JSON] = None,
        face_activation: Optional[JSON] = None,
    ) -> StatusResponse:
        """接口英文名：updateproductauditfree

        该接口用于免审更新商品。

        :param product_id: 平台生成的 id。
        :type product_id: int
        :param skus: 需要进行更新的 sku。
            每个元素使用以下字段。

            - sku_id（数值，更新时必填 sku_id）
            - sku_code（str，商品 sku 编码）
            - stock_info（对象，库存信息，供货商铺货商品（supply_source == 1）不支持修改库存）
            - sale_price（数值，售卖价格，以分为单位，不超过 1000000000 （ 1000 万元））
            - sku_deliver_info（对象，sku_deliver_info）
            - is_delete（数值，是否要删除当前 sku）
            - status（数值，更新 sku 状态）

        :type skus: List[JSON]
        :param spu_code: 商品编码。
        :type spu_code: Optional[str]
        :param limited_info: 限购信息。

            - period_type（数值）
            - limited_buy_num（数值，限购数量）

        :type limited_info: Optional[JSON]
        :param express_info: 运费信息。

            - template_id（数值）
            - weight（数值）
            - express_type（数值，是否开启“偏远地区中转集运”）

        :type express_info: Optional[JSON]
        :param extra_service: 附加服务信息。

            - seven_day_return（数值）
            - freight_insurance（数值，是否支持运费险， 0=不支持运费险， 1=支持运费险）
            - damage_guarantee（数值，是否支持坏损包退， 0=不支持坏损包退， 1=支持坏损包退）
            - fake_one_pay_three（数值，是否支持假一赔三， 0=不支持假一赔三， 1=支持假一赔三）
            - exchange_support（数值，是否支持换货， 0=支持换货关， 1=支持换货开）
            - onsite_installation（数值，是否支持上门安装，0=不支持，1=商家上门安装）

        :type extra_service: Optional[JSON]
        :param deliver_method: 发货方式，若为无需快递（仅对部分类目开放），则无需填写运费模版 id 。 0=快递发货（默认）， 1=无需快递。
        :type deliver_method: Optional[int]
        :param hide_in_window: 是否在店铺首页隐藏。 0=不隐藏，1=隐藏。
        :type hide_in_window: Optional[int]
        :param timing_onsale_info: 商品待开售信息。

            - status（数值，状态枚举）
            - onsale_time（时间戳，开售时间，秒级时间戳， 0 为未配置时间）
            - is_hide_price（数值，是否隐藏价格）

        :type timing_onsale_info: Optional[JSON]
        :param spu_deliver_info: spu 维度配置全部 sku 预售规则。

            - sku_deliver_info（对象，sku 的预售配置）
            - is_spu_range（数值，是否生效）

        :type spu_deliver_info: Optional[JSON]
        :param after_sale_info: 售后/退货地址。

            - after_sale_address_id（数值）

        :type after_sale_info: Optional[JSON]
        :param face_activation: 当面激活服务设置。

            - is_open（数值）
            - collect_standard_id（数值）

        :type face_activation: Optional[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_updateproductauditfree.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/auditfree",
            json=UpdateproductauditfreeRequest(
                product_id=product_id,
                spu_code=spu_code,
                skus=skus,
                limited_info=limited_info,
                express_info=express_info,
                extra_service=extra_service,
                deliver_method=deliver_method,
                hide_in_window=hide_in_window,
                timing_onsale_info=timing_onsale_info,
                spu_deliver_info=spu_deliver_info,
                after_sale_info=after_sale_info,
                face_activation=face_activation,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def listingproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：listingproduct

        该接口用于上架商品。

        :param product_id: 商品 ID （赠品 ID ）。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_listingproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/listing",
            json=ListingproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def delistingproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：delistingproduct

        该接口用于下架商品。

        :param product_id: 商品 ID （赠品 ID ）。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_delistingproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/delisting",
            json=DelistingproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def cancelauditproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：cancelauditproduct

        该接口用于撤回商品审核。

        :param product_id: 商品 ID （赠品 ID ）。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_cancelauditproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/audit/cancel",
            json=CancelauditproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getproducth5url(
        self,
        *,
        product_id: str,
        wecom_corp_id: Optional[str] = None,
        wecom_user_id: Optional[str] = None,
    ) -> AccountResponse[GetProducth5UrlResponse]:
        """接口英文名：getproducth5url

        该接口用于获取商品H5短链。

        :param product_id: 商品 ID。
        :type product_id: str
        :param wecom_corp_id: 小店通过关联账号绑定的企业微信 id ，获取方式见获取关联账号企微 id。
        :type wecom_corp_id: Optional[str]
        :param wecom_user_id: 小店通过关联账号绑定的企业微信下的成员 id ，获取方式见获取关联账号企微 id。
        :type wecom_user_id: Optional[str]
        :returns: GetProducth5UrlResponse 对象中的 product_h5url 表示商品 H5 短链。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProducth5UrlResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproducth5url.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/h5url/get",
            json=GetProducth5UrlRequest(
                product_id=product_id,
                wecom_corp_id=wecom_corp_id,
                wecom_user_id=wecom_user_id,
            ).to_payload(),
            result_processor=account_response_parser(GetProducth5UrlResponse),
        )

    @validate_request
    def getproducttaglink(
        self,
        *,
        product_id: str,
        wecom_corp_id: Optional[str] = None,
        wecom_user_id: Optional[str] = None,
    ) -> AccountResponse[GetProductTagLinkResponse]:
        """接口英文名：getproducttaglink

        该接口用于获取商品口令。

        :param product_id: 商品 ID。
        :type product_id: str
        :param wecom_corp_id: 小店通过关联账号绑定的企业微信 id ，获取方式见获取关联账号企微 id。
        :type wecom_corp_id: Optional[str]
        :param wecom_user_id: 小店通过关联账号绑定的企业微信下的成员 id ，获取方式见获取关联账号企微 id。
        :type wecom_user_id: Optional[str]
        :returns: GetProductTagLinkResponse 对象中的 product_taglink 表示商品微信口令（只支持微信内打开）。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProductTagLinkResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproducttaglink.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/taglink/get",
            json=GetProductTagLinkRequest(
                product_id=product_id,
                wecom_corp_id=wecom_corp_id,
                wecom_user_id=wecom_user_id,
            ).to_payload(),
            result_processor=account_response_parser(GetProductTagLinkResponse),
        )

    @validate_request
    def getproductqrcode(
        self,
        *,
        product_id: str,
        qrcode_type: Optional[int] = 1,
        wecom_corp_id: Optional[str] = None,
        wecom_user_id: Optional[str] = None,
    ) -> AccountResponse[GetProductQrCodeResponse]:
        """接口英文名：getproductqrcode

        该接口用于获取商品二维码。

        :param product_id: 商品 ID。
        :type product_id: str
        :param qrcode_type: 二维码类型，缺省值为 1。1=二维码，2=标准物料，3=送礼物物料。
        :type qrcode_type: Optional[int]
        :param wecom_corp_id: 小店通过关联账号绑定的企业微信 id ，获取方式见获取关联账号企微 id。
        :type wecom_corp_id: Optional[str]
        :param wecom_user_id: 小店通过关联账号绑定的企业微信下的成员 id ，获取方式见获取关联账号企微 id。
        :type wecom_user_id: Optional[str]
        :returns: GetProductQrCodeResponse 对象中的 product_qrcode 表示商品二维码链接。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProductQrCodeResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductqrcode.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/qrcode/get",
            json=GetProductQrCodeRequest(
                product_id=product_id,
                qrcode_type=qrcode_type,
                wecom_corp_id=wecom_corp_id,
                wecom_user_id=wecom_user_id,
            ).to_payload(),
            result_processor=account_response_parser(GetProductQrCodeResponse),
        )

    @validate_request
    def getproductscheme(
        self,
        *,
        product_id: str,
        from_appid: str,
        expire: int,
        ext_info: Optional[str] = None,
    ) -> AccountResponse[GetProductSchemeResponse]:
        """接口英文名：getproductscheme

        该接口用于获取商品Scheme码。

        :param product_id: 商品 ID。
        :type product_id: str
        :param from_appid: 来源 appid。
        :type from_appid: str
        :param expire: 过期时间，单位秒。
        :type expire: int
        :param ext_info: 附加信息。
        :type ext_info: Optional[str]
        :returns: GetProductSchemeResponse 对象中的 openlink 表示商品跳转 scheme 码。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProductSchemeResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductscheme.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/scheme/get",
            json=GetProductSchemeRequest(
                product_id=product_id,
                from_appid=from_appid,
                expire=expire,
                ext_info=ext_info,
            ).to_payload(),
            result_processor=account_response_parser(GetProductSchemeResponse),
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
        :param head_imgs: 商品主图, 至少传入一个有效的头图 url。
        :type head_imgs: List[Any]
        :param title: 商品标题。
        :type title: Optional[str]
        :param cat_id: 类目 id, 请求类型为 2 时必填。
        :type cat_id: Optional[str]
        :returns: ProductClassifyResponse 对象，包含 categories、wrong_cat。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ProductClassifyResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_product_classify.md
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
    def begintimingsale(self, *, product_id: int, task_id: int) -> StatusResponse:
        """接口英文名：begintimingsale

        该接口用于使定时开售的商品立即开售。

        :param product_id: 商品 ID。
        :type product_id: int
        :param task_id: 定时开售任务 ID, 商品里的字段。
        :type task_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_begintimingsale.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/begintimingsale",
            json=BegintimingsaleRequest(
                product_id=product_id, task_id=task_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def canceltimingsale(self, *, product_id: int) -> StatusResponse:
        """接口英文名：canceltimingsale

        该接口用于取消商品开售。

        :param product_id: 商品 ID。
        :type product_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_canceltimingsale.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/canceltimingsale",
            json=CanceltimingsaleRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def externalproductmapping(
        self,
        *,
        cat_id: int,
        external_attribute_name: str,
        external_attribute_value: Optional[str] = None,
        external_category_name: Optional[str] = None,
    ) -> AccountResponse[ExternalProductMapPingResponse]:
        """接口英文名：externalproductmapping

        该接口用于将站外商品属性映射为小店商品属性。

        :param cat_id: 叶子类目 id。
        :type cat_id: int
        :param external_attribute_name: 外部商品属性 key。
        :type external_attribute_name: str
        :param external_attribute_value: 外部商品属性值。
        :type external_attribute_value: Optional[str]
        :param external_category_name: 外部商品类目名称。
        :type external_category_name: Optional[str]
        :returns: ExternalProductMapPingResponse 对象，包含 external_attribute_name、external_attribute_value、internal_attribute_name、internal_attribute_value。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ExternalProductMapPingResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_externalproductmapping.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/externalproductmapping",
            json=ExternalProductMapPingRequest(
                cat_id=cat_id,
                external_attribute_name=external_attribute_name,
                external_attribute_value=external_attribute_value,
                external_category_name=external_category_name,
            ).to_payload(),
            result_processor=account_response_parser(ExternalProductMapPingResponse),
        )

    @validate_request
    def categoryprecheck(
        self, *, cat_id: Optional[int] = None
    ) -> AccountResponse[CategoryprecheckResponse]:
        """接口英文名：categoryprecheck

        该接口用于在发布商品前校验类目准入条件。

        :param cat_id: 叶子类目 id。
        :type cat_id: Optional[int]
        :returns: CategoryprecheckResponse 对象，包含 all_pass、fail_reasons。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CategoryprecheckResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_categoryprecheck.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/categoryprecheck",
            json=CategoryprecheckRequest(cat_id=cat_id).to_payload(),
            result_processor=account_response_parser(CategoryprecheckResponse),
        )

    @validate_request
    def getproductauditstrategy(
        self,
    ) -> AccountResponse[GetProductAuditStrategyResponse]:
        """接口英文名：getproductauditstrategy

        该接口用于获取商品上架策略。

        :returns: GetProductAuditStrategyResponse 对象中的 audit_strategy 表示上架策略。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProductAuditStrategyResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductauditstrategy.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/auditstrategy/get",
            result_processor=account_response_parser(GetProductAuditStrategyResponse),
        )

    @validate_request
    def setproductauditstrategy(self, *, audit_strategy: JSON) -> StatusResponse:
        """接口英文名：setproductauditstrategy

        该接口用于设置商品上架策略。

        :param audit_strategy: 上架策略。

            - hide_err_field_flag（数值，隐藏商品信息上架， 0=不修改， 1=打开， 2=关闭）
            - hit_duplicated_flag（数值，可上架相似品， 0=不修改， 1=打开， 2=关闭）
            - hit_low_risk_rule_flag（数值，命中低风险规则可上架， 0=不修改， 1=打开， 2=关闭）

        :type audit_strategy: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_setproductauditstrategy.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/auditstrategy/set",
            json=SetproductauditstrategyRequest(
                audit_strategy=audit_strategy
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getproductauditquota(
        self, *, cat_id: Optional[int] = None
    ) -> AccountResponse[GetProductAuditQuotaResponse]:
        """接口英文名：getproductauditquota

        该接口用于获取商品提审限额。

        :param cat_id: 商品类目 id，须为叶子类目。
        :type cat_id: Optional[int]
        :returns: 包含 audit_quota 的 GetProductAuditQuotaResponse 对象。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProductAuditQuotaResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductauditquota.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/getauditquota",
            json=GetProductAuditQuotaRequest(cat_id=cat_id).to_payload(),
            result_processor=account_response_parser(GetProductAuditQuotaResponse),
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
        :param title: 商品标题。
        :type title: str
        :param external_category_name: 外部商品类目名称。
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

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_externalproductmappingnew.md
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

    @validate_request
    def productbrandrecommend(
        self,
        *,
        cat_id: int,
        head_imgs: List[Any],
        title: str,
        detail_imgs: Optional[List[Any]] = None,
    ) -> AccountResponse[ProductbrandrecommendResponse]:
        """接口英文名：productbrandrecommend

        该接口用于根据商品信息推荐品牌。

        :param cat_id: 叶子类目 id。
        :type cat_id: int
        :param head_imgs: 主图，至少传一张。
        :type head_imgs: List[Any]
        :param title: 商品标题。
        :type title: str
        :param detail_imgs: 详情图。
        :type detail_imgs: Optional[List[Any]]
        :returns: ProductbrandrecommendResponse 对象，包含 brand_id、brand_name_chinese、brand_name_english。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ProductbrandrecommendResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_productbrandrecommend.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/productbrandrecommend",
            json=ProductbrandrecommendRequest(
                cat_id=cat_id, head_imgs=head_imgs, detail_imgs=detail_imgs, title=title
            ).to_payload(),
            result_processor=account_response_parser(ProductbrandrecommendResponse),
        )

    @validate_request
    def addproductthirdpartysource(
        self,
        *,
        scene_value: int,
        supplier: JSON,
        product_source_info: JSON,
        publish_method: Optional[int] = None,
        supplier_shop_performance: Optional[JSON] = None,
    ) -> AccountResponse[AddProductThirdPartySourceResponse]:
        """接口英文名：addproductthirdpartysource

        该接口用于新增第三方货源信息。

        :param scene_value: 场景值。
        :type scene_value: int
        :param supplier: 货主。

            - supplier_name（str，货主主体名称）
            - source_platform_type（数值）
            - source_platform_name（str）

        :type supplier: JSON
        :param product_source_info: 商品在货源平台的信息。

            - visit_url（str，可访问链接）
            - product_id（str，商品ID）
            - title（str，标题）
            - head_img_urls（list[str]，主图URL（含视频URL））
            - detail_img_urls（list[str]，详情图URL）
            - qualification_list（list[str]，商品资质列表）
            - brand（str，品牌）
            - attr_list（对象列表，属性列表）
            - sku_list（对象列表，规格列表）
            - detail_description（str，详情描述）
            - logistics_info（对象，物流信息）
            - service_guarantee（str，支持的服务保障功能）
            - delivery_time（str，发货时效/承诺发货时间）

        :type product_source_info: JSON
        :param publish_method: 商品发布方式，scene_value == 3(其他场景) 时 必填。
        :type publish_method: Optional[int]
        :param supplier_shop_performance: 货主店铺经营表现。

            - accept_rate_24h（数值，24h揽收率）
            - accept_rate_48h（数值，48h揽收率）
            - ship_count_30d（数值，近30天代发数量）
            - ship_count_7d（数值，近7天代发数量）
            - distribute_product_count（数值，铺货分销商数量）
            - on_time_ship_rate（数值，店铺准时发货率）
            - merchant_identity（str，商家身份）

        :type supplier_shop_performance: Optional[JSON]
        :returns: AddProductThirdPartySourceResponse 对象中的 third_party_source_id 表示货源id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddProductThirdPartySourceResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/mmecapi_addproductthirdpartysource.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/addproductthirdpartysource",
            json=AddProductThirdPartySourceRequest(
                scene_value=scene_value,
                publish_method=publish_method,
                supplier=supplier,
                supplier_shop_performance=supplier_shop_performance,
                product_source_info=product_source_info,
            ).to_payload(),
            result_processor=account_response_parser(
                AddProductThirdPartySourceResponse
            ),
        )

    @validate_request
    def getproductrestrictedinfo(
        self, *, product_ids: List[int]
    ) -> AccountResponse[GetProductrestrictedinfoResponse]:
        """接口英文名：getproductrestrictedinfo

        该接口用于获取商品受限场景信息。

        :param product_ids: 商品 ID 列表。
        :type product_ids: List[int]
        :returns: GetProductrestrictedinfoResponse 对象，业务结果位于 data，其中的字段有 restricted_info_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetProductrestrictedinfoResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductrestrictedinfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/getproductrestrictedinfo",
            json=GetProductrestrictedinfoRequest(product_ids=product_ids).to_payload(),
            result_processor=account_response_parser(GetProductrestrictedinfoResponse),
        )
