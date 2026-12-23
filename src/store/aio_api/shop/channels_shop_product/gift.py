# Generated from src/store/api/shop/channels_shop_product/gift.py by tools/generate_aio_api.py.
"""微信小店商品礼物接口."""

from typing import Any, List, Optional

from .....core.request import JSON, validate_request
from .....core.responses import response_parser
from ....models.shop.channels_shop_product.gift import (
    AddGiftProductRequest,
    AddGiftProductResponse,
    GetGiftProductListRequest,
    GetGiftProductListResponse,
    GetGiftProductRequest,
    GetGiftProductResponse,
    SetProductAsGiftRequest,
    SetProductAsGiftResponse,
    StatusResponse,
    UpdateGiftProductRequest,
    UpdateGiftProductResponse,
    UpdateGiftStockRequest,
)
from ..._api import StoreAPI


class GiftAPI(StoreAPI):
    """微信小店商品礼物接口."""

    @validate_request
    async def add_gift_product(
        self,
        *,
        title: str,
        head_imgs: List[Any],
        cats_v2: List[JSON],
        skus: List[JSON],
        out_product_id: Optional[str] = None,
        desc_info: Optional[JSON] = None,
        attrs: Optional[List[JSON]] = None,
        spu_code: Optional[str] = None,
        brand_id: Optional[str] = None,
        listing: Optional[int] = 0,
    ) -> AddGiftProductResponse:
        """接口英文名：addgiftproduct.

        该接口用于添加非卖商品。

        Args:
            title (str): 商品标题须含 5 至 60 个有效字符。每个汉字、字母或数字计一个字符，标题不能仅由数字或英文字母组成。
            head_imgs (List[Any]): 主图，多张，列表，最少 3 张（食品饮料和生鲜类目非卖商品最少 4 张），最多 9 张。
            cats_v2 (List[JSON]): 非卖商品类目，新类目树结构。
                每个元素使用以下字段。

                - cat_id（str）
            skus (List[JSON]): 仅支持单 sku ，长度固定为 1。
                每个元素使用以下字段。

                - out_sku_id（str）
                - sale_price（数值，售卖价格，以分为单位，不超过 1000000000 （ 1000 万元））
                - sku_code（str，商家自定义的 sku 编码，最多 100 字符）
                - stock_num（数值，创建非卖商品初始化设置的库存）
            out_product_id (Optional[str]): 外部平台自定义非卖商品 ID ，小店后台不作任何唯一性约束，开发者自行保证，一旦添加成功后该字段无法修改，最多 128 字符。
            desc_info (Optional[JSON]): 商品详情描述。

                - desc（str，非卖商品详情文本）
                - imgs（列表）
            attrs (Optional[List[JSON]]): 非卖商品参数，部分类目有必填的参数，具体参考文档获取类目信息中的字段 attr.product_attr_list[].is_required。
                每个元素使用以下字段。

                - attr_key（str，属性键 key （属性自定义用））
                - attr_value（str，属性值（属性自定义用））
            spu_code (Optional[str]): 商家自定义的非卖商品编码。
            brand_id (Optional[str]): 品牌 id ，无品牌为“2100000000”。
            listing (Optional[int]): 添加完成后是否立即上架。 1=是，0=否；默认 0。

        Returns:
            AddGiftProductResponse: 包含 product_id、create_time。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_addgiftproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/gift/add",
            json=AddGiftProductRequest(
                out_product_id=out_product_id,
                title=title,
                head_imgs=head_imgs,
                desc_info=desc_info,
                cats_v2=cats_v2,
                attrs=attrs,
                spu_code=spu_code,
                brand_id=brand_id,
                skus=skus,
                listing=listing,
            ).to_payload(),
            result_processor=response_parser(AddGiftProductResponse),
        )

    @validate_request
    async def update_gift_product(
        self,
        *,
        product_id: str,
        title: str,
        head_imgs: List[Any],
        skus: List[JSON],
        cats_v2: List[JSON],
        out_product_id: Optional[str] = None,
        attrs: Optional[List[JSON]] = None,
        listing: Optional[int] = 0,
        spu_code: Optional[str] = None,
        brand_id: Optional[str] = None,
        desc_info: Optional[JSON] = None,
    ) -> UpdateGiftProductResponse:
        """接口英文名：updategiftproduct.

        该接口用于更新非卖商品。

        Args:
            product_id (str): 商品ID。
            title (str): 商品标题须含 5 至 60 个有效字符。每个汉字、字母或数字计一个字符，标题不能仅由数字或英文字母组成。
            head_imgs (List[Any]): 主图，多张，列表，最少3张（食品饮料和生鲜类目非卖商品最少4张），最多9张。
            skus (List[JSON]): 仅支持单sku，长度固定为1。
                每个元素使用以下字段。

                - sku_id（str，若填了已存在sku_id，则进行更新sku操作，否则新增sku）
                - out_sku_id（str）
                - sale_price（数值，售卖价格，以分为单位，不超过1000000000（1000万元））
                - stock_num（数值）
                - stock_diff（对象，库存信息）
                - sku_code（str，商家自定义的sku编码，最多100字符）
            cats_v2 (List[JSON]): 非卖商品类目，新类目树结构。
                每个元素使用以下字段。

                - cat_id（str）
            out_product_id (Optional[str]): 外部平台自定义非卖商品ID，小店后台不作任何唯一性约束，开发者自行保证，一旦添加成功后该字段无法修改，最多128字符。
            attrs (Optional[List[JSON]]): 非卖商品参数，部分类目有必填的参数，具体参考文档获取类目信息中的字段attr.product_attr_list[].is_required。
                每个元素使用以下字段。

                - attr_key（str，属性键key（属性自定义用））
                - attr_value（str，属性值（属性自定义用））
            listing (Optional[int]): 添加完成后是否立即上架。1:是；0:否；默认0。
            spu_code (Optional[str]): 商家自定义的非卖商品编码。
            brand_id (Optional[str]): 品牌id，无品牌为“2100000000”。
            desc_info (Optional[JSON]): 商品详情描述。

                - imgs（列表）
                - desc（str，非卖商品详情文本）

        Returns:
            UpdateGiftProductResponse: 包含 product_id、update_time。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_updategiftproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/gift/update",
            json=UpdateGiftProductRequest(
                product_id=product_id,
                out_product_id=out_product_id,
                title=title,
                head_imgs=head_imgs,
                attrs=attrs,
                skus=skus,
                listing=listing,
                cats_v2=cats_v2,
                spu_code=spu_code,
                brand_id=brand_id,
                desc_info=desc_info,
            ).to_payload(),
            result_processor=response_parser(UpdateGiftProductResponse),
        )

    @validate_request
    async def set_product_as_gift(
        self, *, product_id: str, skus: List[JSON]
    ) -> SetProductAsGiftResponse:
        """接口英文名：setproductasgift.

        该接口用于将在售商品转为赠品。

        Args:
            product_id (str): 设置为原始商品 ID。
            skus (List[JSON]): 赠品 SKU 列表。
                每个元素使用以下字段。

                - sku_id（str，设置为原始商品 skuID，目前仅支持将单品商品设置为赠品）
                - stock_num（数值，划拨给赠品的库存数量，将直接从原始商品的库存中扣除，且这部分库存不参与售卖）

        Returns:
            SetProductAsGiftResponse: 包含 product_ids、next_key、total_num。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_setproductasgift.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/gift/onsale/set",
            json=SetProductAsGiftRequest(product_id=product_id, skus=skus).to_payload(),
            result_processor=response_parser(SetProductAsGiftResponse),
        )

    @validate_request
    async def get_gift_product(
        self, *, product_id: str, data_type: Optional[int] = 1
    ) -> GetGiftProductResponse:
        """接口英文名：getgiftproduct.

        该接口用于获取赠品。

        Args:
            product_id (str): 商品ID。
            data_type (Optional[int]): 默认取1 1:获取线上数据 2:获取草稿数据 3:同时获取线上和草稿数据（注意：上架过的商品才有线上数据）。

        Returns:
            GetGiftProductResponse: 包含 product、edit_product。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_getgiftproduct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/gift/get",
            json=GetGiftProductRequest(
                product_id=product_id, data_type=data_type
            ).to_payload(),
            result_processor=response_parser(GetGiftProductResponse),
        )

    @validate_request
    async def get_gift_product_list(
        self,
        *,
        page_size: int = 10,
        status: Optional[int] = None,
        next_key: Optional[str] = None,
    ) -> GetGiftProductListResponse:
        """接口英文名：getgiftproductlist.

        该接口用于获取赠品列表。

        Args:
            page_size (int): 每页数量（默认 10 ，不超过 30 ）。
            status (Optional[int]): 商品状态，不填默认拉全部商品（不包含回收站）。0=初始值，5=获取上架商品，6=回收站（只有当传入status==6才会返回回收站中的商品，其他情况不返回），11=获取所有下架商品（包含自主下架和违规下架），对应枚举值为11、13、14、15、20。
            next_key (Optional[str]): 由上次请求返回，记录翻页的上下文。

        Returns:
            GetGiftProductListResponse: 包含 product_ids、next_key、total_num。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_getgiftproductlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/gift/list/get",
            json=GetGiftProductListRequest(
                status=status, page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=response_parser(GetGiftProductListResponse),
        )

    @validate_request
    async def update_gift_stock(
        self, *, product_id: str, sku_id: str, diff_type: int, num: int
    ) -> StatusResponse:
        """接口英文名：updategiftstock.

        该接口用于更新赠品库存。

        Args:
            product_id (str): 内部赠品ID。
            sku_id (str): 内部 skuID。
            diff_type (int): 修改类型。1=增加，2=减少，3=设置。建议使用 1 或 2 ，不建议使用 3 ，因为使用 3 在高并发场景可能会出现预期外表现。
            num (int): 增加、减少或者设置的库存值。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_updategiftstock.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/gift/stock/update",
            json=UpdateGiftStockRequest(
                product_id=product_id, sku_id=sku_id, diff_type=diff_type, num=num
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
