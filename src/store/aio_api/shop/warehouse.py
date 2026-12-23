# Generated from src/store/api/shop/warehouse.py by tools/generate_aio_api.py.
"""微信小店仓库接口."""

from typing import Any, List, Optional

from ....core.request import JSON, validate_request
from ....core.responses import response_parser
from ...models.shop.warehouse import (
    AddCoverLocationsRequest,
    CreateWarehouseRequest,
    DelCoverLocationsRequest,
    GetAddressCodeRequest,
    GetAddressCodeResponse,
    GetAddressPrioritySortRequest,
    GetAddressPrioritySortResponse,
    GetWarehouseListRequest,
    GetWarehouseListResponse,
    GetWarehouseRequest,
    GetWarehouseResponse,
    GetWarehouseStockRequest,
    GetWarehouseStockResponse,
    SetAddressPrioritySortRequest,
    StatusResponse,
    UpdateWarehouseDetailRequest,
    UpdateWarehouseStockRequest,
)
from .._api import StoreAPI


class WarehouseAPI(StoreAPI):
    """微信小店仓库接口."""

    @validate_request
    async def create_warehouse(
        self,
        *,
        out_warehouse_id: str,
        name: str,
        intro: str,
        cover_locations: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：createwarehouse.

        该接口用于创建区域仓库。

        Args:
            out_warehouse_id (str): 外部仓库ID，一个店铺下，同一个外部ID只能创建一个仓库，最大128字符。
            name (str): 仓库名称。
            intro (str): 仓库介绍。
            cover_locations (Optional[List[JSON]]): 覆盖区域，可以在创建后添加。
                每个元素使用以下字段。

                - address_id1（数值，省份地址编码）
                - address_id2（数值，市地址编码）
                - address_id3（数值，区地址编码）
                - address_id4（数值，街道地址编码）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_createwarehouse.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/warehouse/create",
            json=CreateWarehouseRequest(
                out_warehouse_id=out_warehouse_id,
                name=name,
                intro=intro,
                cover_locations=cover_locations,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_warehouse_list(
        self, *, page_size: int, next_key: Optional[str] = None
    ) -> GetWarehouseListResponse:
        """接口英文名：getwarehouselist.

        该接口用于查询区域仓库列表。

        Args:
            page_size (int): 每页数量（最大不超过10）。
            next_key (Optional[str]): 由上次请求返回，记录翻页的上下文。

        Returns:
            GetWarehouseListResponse: 业务结果位于 data，其中的字段有 out_warehouse_ids、next_key。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehouselist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/warehouse/list/get",
            json=GetWarehouseListRequest(
                page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=response_parser(GetWarehouseListResponse),
        )

    @validate_request
    async def get_warehouse(self, *, out_warehouse_id: str) -> GetWarehouseResponse:
        """接口英文名：getwarehouse.

        该接口用于获取区域仓库。

        Args:
            out_warehouse_id (str): 外部仓库ID，参考查询区域仓库列表接口。

        Returns:
            GetWarehouseResponse: 业务结果位于 data，其中的字段有 out_warehouse_id、name、intro。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehouse.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/warehouse/get",
            json=GetWarehouseRequest(out_warehouse_id=out_warehouse_id).to_payload(),
            result_processor=response_parser(GetWarehouseResponse),
        )

    @validate_request
    async def update_warehouse_detail(
        self, *, out_warehouse_id: str, name: str, intro: str
    ) -> StatusResponse:
        """接口英文名：updatewarehousedetail.

        该接口用于修改区域仓库详情。

        Args:
            out_warehouse_id (str): 外部仓库ID，参考查询区域仓库列表接口。
            name (str): 仓库名称。
            intro (str): 仓库介绍。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_updatewarehousedetail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/warehouse/detail/update",
            json=UpdateWarehouseDetailRequest(
                out_warehouse_id=out_warehouse_id, name=name, intro=intro
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def add_cover_locations(
        self, *, out_warehouse_id: str, cover_locations: List[JSON]
    ) -> StatusResponse:
        """接口英文名：addcoverlocations.

        该接口用于批量增加覆盖区域。

        Args:
            out_warehouse_id (str): 外部仓库ID，参考查询区域仓库列表接口。
            cover_locations (List[JSON]): 覆盖区域，可从获取区域仓库接口获得。
                每个元素使用以下字段。

                - address_id1（数值）
                - address_id2（数值）
                - address_id3（数值）
                - address_id4（数值）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_addcoverlocations.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/warehouse/coverlocations/add",
            json=AddCoverLocationsRequest(
                out_warehouse_id=out_warehouse_id, cover_locations=cover_locations
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def del_cover_locations(
        self, *, out_warehouse_id: str, cover_locations: List[JSON]
    ) -> StatusResponse:
        """接口英文名：delcoverlocations.

        该接口用于批量删除覆盖区域。

        Args:
            out_warehouse_id (str): 外部仓库ID，参考查询区域仓库列表接口。
            cover_locations (List[JSON]): 覆盖区域，可从获取区域仓库接口获得。
                每个元素使用以下字段。

                - address_id1（数值）
                - address_id2（数值）
                - address_id3（数值）
                - address_id4（数值）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_delcoverlocations.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/warehouse/coverlocations/del",
            json=DelCoverLocationsRequest(
                out_warehouse_id=out_warehouse_id, cover_locations=cover_locations
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_address_priority_sort(
        self,
        *,
        address_id1: int,
        address_id2: Optional[int] = None,
        address_id3: Optional[int] = None,
        address_id4: Optional[int] = None,
    ) -> GetAddressPrioritySortResponse:
        """接口英文名：getaddressprioritysort.

        该接口用于获取指定地址下区域仓库的优先级。

        Args:
            address_id1 (int): 省份地址编码。
            address_id2 (Optional[int]): 市地址编码。
            address_id3 (Optional[int]): 区地址编码。
            address_id4 (Optional[int]): 街道地址编码。

        Returns:
            GetAddressPrioritySortResponse: 业务结果位于 data，其中的字段有 priority_sort。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getaddressprioritysort.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/warehouse/address/prioritysort/get",
            json=GetAddressPrioritySortRequest(
                address_id1=address_id1,
                address_id2=address_id2,
                address_id3=address_id3,
                address_id4=address_id4,
            ).to_payload(),
            result_processor=response_parser(GetAddressPrioritySortResponse),
        )

    @validate_request
    async def set_address_priority_sort(
        self,
        *,
        address_id1: int,
        address_id2: Optional[int] = None,
        address_id3: Optional[int] = None,
        address_id4: Optional[int] = None,
        priority_sort: Optional[List[Any]] = None,
    ) -> StatusResponse:
        """接口英文名：setaddressprioritysort.

        该接口用于设置指定地址下区域仓库的优先级。

        Args:
            address_id1 (int): 省份地址编码，可从获取区域仓库接口获得。
            address_id2 (Optional[int]): 市地址编码，可从获取区域仓库接口获得。
            address_id3 (Optional[int]): 区地址编码，可从获取区域仓库接口获得。
            address_id4 (Optional[int]): 街道地址编码，可从获取区域仓库接口获得。
            priority_sort (Optional[List[Any]]): 按照out_warehouse_id排序优先级从高到低。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_setaddressprioritysort.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/warehouse/address/prioritysort/set",
            json=SetAddressPrioritySortRequest(
                address_id1=address_id1,
                address_id2=address_id2,
                address_id3=address_id3,
                address_id4=address_id4,
                priority_sort=priority_sort,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def update_warehouse_stock(
        self,
        *,
        product_id: str,
        sku_id: str,
        out_warehouse_id: str,
        diff_type: int,
        num: int,
    ) -> StatusResponse:
        """接口英文名：updatewarehousestock.

        该接口用于更新区域仓库存数量。

        Args:
            product_id (str): 商品ID。
            sku_id (str): skuID。
            out_warehouse_id (str): 外部仓库ID。
            diff_type (int): 修改类型。1: 增加；2:减少；3:设置。
            num (int): 增加、减少或者设置的库存值。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_updatewarehousestock.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/warehouse/stock/update",
            json=UpdateWarehouseStockRequest(
                product_id=product_id,
                sku_id=sku_id,
                out_warehouse_id=out_warehouse_id,
                diff_type=diff_type,
                num=num,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_warehouse_stock(
        self, *, product_id: str, sku_id: str, out_warehouse_id: str
    ) -> GetWarehouseStockResponse:
        """接口英文名：getwarehousestock.

        该接口用于获取区域仓库存数量。

        Args:
            product_id (str): 商品ID。
            sku_id (str): skuID。
            out_warehouse_id (str): 外部仓库ID。

        Returns:
            GetWarehouseStockResponse: 业务结果位于 data，其中的字段有 num。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehousestock.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/warehouse/stock/get",
            json=GetWarehouseStockRequest(
                product_id=product_id, sku_id=sku_id, out_warehouse_id=out_warehouse_id
            ).to_payload(),
            result_processor=response_parser(GetWarehouseStockResponse),
        )

    @validate_request
    async def get_address_code(
        self, *, addr_code: Optional[int] = 0
    ) -> GetAddressCodeResponse:
        """接口英文名：getaddresscode.

        该接口用于获取地址行政编码。

        Args:
            addr_code (Optional[int]): 地址行政编码，不填或者填0时，获取全国的省级行政编码。

        Returns:
            GetAddressCodeResponse: 包含 addrs_msg、next_level_addrs。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getaddresscode.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/basics/addresscode/get",
            json=GetAddressCodeRequest(addr_code=addr_code).to_payload(),
            result_processor=response_parser(GetAddressCodeResponse),
        )
