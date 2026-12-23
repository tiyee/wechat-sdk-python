# Generated from src/channels/api/local_life/shop.py by tools/generate_aio_api.py.
"""视频号本地生活团购商品接口."""

from typing import List, Optional, Union

from ....core.request import JSON, validate_request
from ....core.responses import response_parser
from ...models.local_life.shop import (
    AddLocalProductRequest,
    AddLocalProductResponse,
    CancelAuditProductRequest,
    DeleteProductRequest,
    DelistingProductRequest,
    GetLocalProductListRequest,
    GetLocalProductListResponse,
    GetLocalProductRequest,
    GetLocalProductResponse,
    ListingProductRequest,
    StatusResponse,
    UpdateLocalAuditFreeRequest,
    UpdateLocalProductRequest,
)
from .._api import ChannelsAPI


class ShopAPI(ChannelsAPI):
    """视频号本地生活团购商品接口."""

    @validate_request
    async def add_local_product(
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
    ) -> AddLocalProductResponse:
        """接口英文名：addlocalproduct.

        该接口用于添加团购优惠。

        Args:
            product_type (int): 券类型。1. 代金券；2. 兑换券；3. 次卡。创建后不支持修改。
            product_name (str): 团购商品名称，3 至 60 个字符，不能仅由数字或英文字母组成。
            category_id (str): 所选团购商品三级类目的 ID。
            brand_id (str): 店铺已生效的品牌资质对应的品牌 ID。
            head_imgs (List[str]): 主图。
            code_source_type (int): 1. 平台生成；2. 商家预存code，用户支付成功后平台发放。创建后不支持修改。
            attr_kv_map (JSON): 商品属性kv，具体字段参照团购商品结构体定义【代金券属性KV】或者【兑换券属性KV】小节。
            skus (List[JSON]): 售卖单元，本接口不支持直接设置库存，请调用修改团购优惠库存的接口设置库存。
            out_product_id (Optional[str]): 外部系统id，只作为商品字段存储，不用做索引。
            product_qua_infos (Optional[Union[JSON, List[JSON]]]): 商品资质列表，所创建的商品需核验其他资质时填入（如酒店房间含早餐）。

                - qua_id（数值）
                - qua_url（列表，商品资质图片列表（单个商品资质id下，最多10张））
            verify_page (Optional[JSON]): 核销跳转出口。
            verify_at_store (Optional[int]): 是否支持到店核销。1. 支持；0. 不支持。不填则默认1.支持。当选择0.不支持时，订单页面将不展示核销二维码，且必须填写verify_page参数。

        Returns:
            AddLocalProductResponse: 业务结果位于 data，其中的字段有 product_id、sku_ids。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_addlocalproduct.md
        """
        return await self._arequest(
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
            result_processor=response_parser(AddLocalProductResponse),
        )

    @validate_request
    async def listing_product(self, *, product_id: str) -> StatusResponse:
        """接口英文名：listingproduct.

        该接口用于上架团购商品。

        Args:
            product_id (str): 平台生成的 id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_listingproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/listing",
            json=ListingProductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def cancel_audit_product(self, *, product_id: str) -> StatusResponse:
        """接口英文名：cancelauditproduct.

        该接口用于撤回商品审核。

        Args:
            product_id (str): 平台生成的 id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_cancelauditproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/audit/cancel",
            json=CancelAuditProductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_local_product_list(
        self,
        *,
        status: Optional[int] = None,
        page_size: Optional[int] = 10,
        next_key: Optional[str] = None,
    ) -> GetLocalProductListResponse:
        """接口英文名：getlocalproductlist.

        该接口用于查询团购优惠列表。

        Args:
            status (Optional[int]): 商品状态，不填默认拉全部商品（不包含回收站）。
            page_size (Optional[int]): 每页数量（默认10，不超过30）。
            next_key (Optional[str]): 由上次请求返回，记录翻页的上下文。

        Returns:
            GetLocalProductListResponse: 包含 product_ids、next_key、total_num。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_getlocalproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/locallife/list/get",
            json=GetLocalProductListRequest(
                status=status, page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=response_parser(GetLocalProductListResponse),
        )

    @validate_request
    async def get_local_product(
        self, *, product_id: str, data_type: Optional[int] = 1
    ) -> GetLocalProductResponse:
        """接口英文名：getlocalproduct.

        该接口用于查询团购优惠详情。

        Args:
            product_id (str): 平台生成的id。
            data_type (Optional[int]): 默认取1。1:获取线上数据, 2:获取草稿数据, 3:同时获取线上和草稿数据（注意：上架过的商品才有线上数据）。

        Returns:
            GetLocalProductResponse: 包含 online_data、draft_data。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_getlocalproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/locallife/get",
            json=GetLocalProductRequest(
                product_id=product_id, data_type=data_type
            ).to_payload(),
            result_processor=response_parser(GetLocalProductResponse),
        )

    @validate_request
    async def update_local_audit_free(
        self, *, product_id: str, skus: List[JSON]
    ) -> StatusResponse:
        """接口英文名：updatelocalauditfree.

        该接口用于免审更新团购优惠。

        Args:
            product_id (str): 平台生成的id。
            skus (List[JSON]): 每项须传平台分配的 sku_id（str）；sale_price 为该 SKU 的实际售价，单位分。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_updatelocalauditfree.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/locallife/auditfree",
            json=UpdateLocalAuditFreeRequest(
                product_id=product_id, skus=skus
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def update_local_product(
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
        """接口英文名：updatelocalproduct.

        该接口用于更新团购优惠。

        Args:
            product_id (str): 平台生成的id。
            product_type (int): 券类型。1. 代金券；2. 兑换券；3. 次卡。创建后不支持修改。
            product_name (str): 团购商品名称，3 至 60 个字符，不能仅由数字或英文字母组成。
            category_id (str): 所选团购商品三级类目的 ID。
            brand_id (str): 店铺已生效的品牌资质对应的品牌 ID。
            head_imgs (List[str]): 主图。
            code_source_type (int): 1. 平台生成；2. 商家自定义；3. 发券实时传code （实时发券模式暂不开放） 。创建后不支持修改。
            attr_kv_map (JSON): 商品属性kv，具体字段参照结构体定义【代金券属性KV】或者【兑换券属性KV】小节。
            skus (List[JSON]): 售卖单元，更新时sku_id为必填项。
            product_qua_infos (Optional[Union[JSON, List[JSON]]]): 商品资质列表，所创建的商品需核验其他资质时填入（如酒店房间含早餐）。

                - qua_id（str）
                - qua_url（列表）
            verify_page (Optional[JSON]): 核销跳转出口，订单详情页可跳转至商家小程序核销。
            verify_at_store (Optional[int]): 是否支持到店核销。1. 支持，0. 不支持。默认1.支持。当选择0.不支持时，订单页面将不展示核销二维码，且必须填写verify_page参数。
            out_product_id (Optional[str]): 商户侧的商品标识。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_updatelocalproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/locallife/update",
            json=UpdateLocalProductRequest(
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
    async def delisting_product(self, *, product_id: str) -> StatusResponse:
        """接口英文名：delistingproduct.

        该接口用于下架团购商品。

        Args:
            product_id (str): 平台生成的 id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_delistingproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/delisting",
            json=DelistingProductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def delete_product(self, *, product_id: str) -> StatusResponse:
        """接口英文名：deleteproduct.

        该接口用于删除团购商品。

        Args:
            product_id (str): 平台生成的 id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_deleteproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/delete",
            json=DeleteProductRequest(product_id=product_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
