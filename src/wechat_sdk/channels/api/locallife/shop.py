from typing import List, Optional, Union

from wechat_sdk.channels.api._api import ChannelsAPI
from wechat_sdk.channels.models.locallife.shop import (
    AddLocalProductRequest,
    AddLocalProductResponse,
    CancelauditproductRequest,
    DeleteproductRequest,
    DelistingproductRequest,
    GetLocalProductListRequest,
    GetLocalProductListResponse,
    GetLocalProductRequest,
    GetLocalProductResponse,
    ListingproductRequest,
    StatusResponse,
    UpdatelocalauditfreeRequest,
    UpdatelocalproductRequest,
)
from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)


class ShopAPI(ChannelsAPI):
    @validate_request
    def addlocalproduct(
        self,
        *,
        product_type: int,
        product_name: str,
        category_id: str,
        brand_id: str,
        head_imgs: List[str],
        code_source_type: int,
        attr_kv_map: JSON,
        skus: List[JSON],
        out_product_id: Optional[str] = None,
        product_qua_infos: Optional[Union[JSON, List[JSON]]] = None,
        verify_page: Optional[JSON] = None,
        verify_at_store: Optional[int] = 1,
    ) -> AccountResponse[AddLocalProductResponse]:
        """接口英文名：addlocalproduct

        该接口用于添加团购优惠。

        :param product_type: 券类型。1. 代金券；2. 兑换券；3. 次卡。创建后不支持修改。
        :type product_type: int
        :param product_name: 团购商品名称，3 至 60 个字符，不能仅由数字或英文字母组成。
        :type product_name: str
        :param category_id: 所选团购商品三级类目的 ID。
        :type category_id: str
        :param brand_id: 店铺已生效的品牌资质对应的品牌 ID。
        :type brand_id: str
        :param head_imgs: 主图。
        :type head_imgs: List[str]
        :param code_source_type: 1. 平台生成；2. 商家预存code，用户支付成功后平台发放。创建后不支持修改。
        :type code_source_type: int
        :param attr_kv_map: 商品属性kv，具体字段参照团购商品结构体定义【代金券属性KV】或者【兑换券属性KV】小节。
        :type attr_kv_map: JSON
        :param skus: 售卖单元，本接口不支持直接设置库存，请调用修改团购优惠库存的接口设置库存。
        :type skus: List[JSON]
        :param out_product_id: 外部系统id，只作为商品字段存储，不用做索引。
        :type out_product_id: Optional[str]
        :param product_qua_infos: 商品资质列表，所创建的商品需核验其他资质时填入（如酒店房间含早餐）。

            - qua_id（数值）
            - qua_url（列表，商品资质图片列表（单个商品资质id下，最多10张））

        :type product_qua_infos: Optional[Union[JSON, List[JSON]]]
        :param verify_page: 核销跳转出口。
        :type verify_page: Optional[JSON]
        :param verify_at_store: 是否支持到店核销。1. 支持；0. 不支持。不填则默认1.支持。当选择0.不支持时，订单页面将不展示核销二维码，且必须填写verify_page参数。
        :type verify_at_store: Optional[int]
        :returns: AddLocalProductResponse 对象，业务结果位于 data，其中的字段有 product_id、sku_ids。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddLocalProductResponse]

        https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_addlocalproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/locallife/add",
            json=AddLocalProductRequest(
                out_product_id=out_product_id,
                product_type=product_type,
                product_name=product_name,
                category_id=category_id,
                brand_id=brand_id,
                head_imgs=head_imgs,
                product_qua_infos=product_qua_infos,
                verify_page=verify_page,
                verify_at_store=verify_at_store,
                code_source_type=code_source_type,
                attr_kv_map=attr_kv_map,
                skus=skus,
            ).to_payload(),
            result_processor=account_response_parser(AddLocalProductResponse),
        )

    @validate_request
    def listingproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：listingproduct

        该接口用于上架团购商品。

        :param product_id: 平台生成的 id。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_listingproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/listing",
            json=ListingproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def cancelauditproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：cancelauditproduct

        该接口用于撤回商品审核。

        :param product_id: 平台生成的 id。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_cancelauditproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/audit/cancel",
            json=CancelauditproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getlocalproductlist(
        self,
        *,
        status: Optional[int] = None,
        page_size: Optional[int] = 10,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetLocalProductListResponse]:
        """接口英文名：getlocalproductlist

        该接口用于查询团购优惠列表。

        :param status: 商品状态，不填默认拉全部商品（不包含回收站）。
        :type status: Optional[int]
        :param page_size: 每页数量（默认10，不超过30）。
        :type page_size: Optional[int]
        :param next_key: 由上次请求返回，记录翻页的上下文。
        :type next_key: Optional[str]
        :returns: GetLocalProductListResponse 对象，包含 product_ids、next_key、total_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLocalProductListResponse]

        https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_getlocalproductlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/locallife/list/get",
            json=GetLocalProductListRequest(
                status=status, page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=account_response_parser(GetLocalProductListResponse),
        )

    @validate_request
    def getlocalproduct(
        self, *, product_id: str, data_type: Optional[int] = 1
    ) -> AccountResponse[GetLocalProductResponse]:
        """接口英文名：getlocalproduct

        该接口用于查询团购优惠详情。

        :param product_id: 平台生成的id。
        :type product_id: str
        :param data_type: 默认取1。1:获取线上数据, 2:获取草稿数据, 3:同时获取线上和草稿数据（注意：上架过的商品才有线上数据）。
        :type data_type: Optional[int]
        :returns: GetLocalProductResponse 对象，包含 online_data、draft_data。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLocalProductResponse]

        https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_getlocalproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/locallife/get",
            json=GetLocalProductRequest(
                product_id=product_id, data_type=data_type
            ).to_payload(),
            result_processor=account_response_parser(GetLocalProductResponse),
        )

    @validate_request
    def updatelocalauditfree(
        self, *, product_id: str, skus: List[JSON]
    ) -> StatusResponse:
        """接口英文名：updatelocalauditfree

        该接口用于免审更新团购优惠。

        :param product_id: 平台生成的id。
        :type product_id: str
        :param skus: 每项须传平台分配的 sku_id（str）；sale_price 为该 SKU 的实际售价，单位分。
        :type skus: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_updatelocalauditfree.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/locallife/auditfree",
            json=UpdatelocalauditfreeRequest(
                product_id=product_id, skus=skus
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def updatelocalproduct(
        self,
        *,
        product_id: str,
        product_type: int,
        product_name: str,
        category_id: str,
        brand_id: str,
        head_imgs: List[str],
        code_source_type: int,
        attr_kv_map: JSON,
        skus: List[JSON],
        product_qua_infos: Optional[Union[JSON, List[JSON]]] = None,
        verify_page: Optional[JSON] = None,
        verify_at_store: Optional[int] = 1,
        out_product_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：updatelocalproduct

        该接口用于更新团购优惠。

        :param product_id: 平台生成的id。
        :type product_id: str
        :param product_type: 券类型。1. 代金券；2. 兑换券；3. 次卡。创建后不支持修改。
        :type product_type: int
        :param product_name: 团购商品名称，3 至 60 个字符，不能仅由数字或英文字母组成。
        :type product_name: str
        :param category_id: 所选团购商品三级类目的 ID。
        :type category_id: str
        :param brand_id: 店铺已生效的品牌资质对应的品牌 ID。
        :type brand_id: str
        :param head_imgs: 主图。
        :type head_imgs: List[str]
        :param code_source_type: 1. 平台生成；2. 商家自定义；3. 发券实时传code （实时发券模式暂不开放） 。创建后不支持修改。
        :type code_source_type: int
        :param attr_kv_map: 商品属性kv，具体字段参照结构体定义【代金券属性KV】或者【兑换券属性KV】小节。
        :type attr_kv_map: JSON
        :param skus: 售卖单元，更新时sku_id为必填项。
        :type skus: List[JSON]
        :param product_qua_infos: 商品资质列表，所创建的商品需核验其他资质时填入（如酒店房间含早餐）。

            - qua_id（str）
            - qua_url（列表）

        :type product_qua_infos: Optional[Union[JSON, List[JSON]]]
        :param verify_page: 核销跳转出口，订单详情页可跳转至商家小程序核销。
        :type verify_page: Optional[JSON]
        :param verify_at_store: 是否支持到店核销。1. 支持，0. 不支持。默认1.支持。当选择0.不支持时，订单页面将不展示核销二维码，且必须填写verify_page参数。
        :type verify_at_store: Optional[int]
        :param out_product_id: 商户侧的商品标识。
        :type out_product_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_updatelocalproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/locallife/update",
            json=UpdatelocalproductRequest(
                product_id=product_id,
                product_type=product_type,
                product_name=product_name,
                category_id=category_id,
                brand_id=brand_id,
                head_imgs=head_imgs,
                product_qua_infos=product_qua_infos,
                verify_page=verify_page,
                verify_at_store=verify_at_store,
                code_source_type=code_source_type,
                attr_kv_map=attr_kv_map,
                skus=skus,
                out_product_id=out_product_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def delistingproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：delistingproduct

        该接口用于下架团购商品。

        :param product_id: 平台生成的 id。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_delistingproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/delisting",
            json=DelistingproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def deleteproduct(self, *, product_id: str) -> StatusResponse:
        """接口英文名：deleteproduct

        该接口用于删除团购商品。

        :param product_id: 平台生成的 id。
        :type product_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_deleteproduct.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/delete",
            json=DeleteproductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
