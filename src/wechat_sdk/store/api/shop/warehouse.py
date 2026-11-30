from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.warehouse import (
    AddcoverlocationsRequest,
    CreatewarehouseRequest,
    DelcoverlocationsRequest,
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
    SetaddressprioritysortRequest,
    StatusResponse,
    UpdatewarehousedetailRequest,
    UpdatewarehousestockRequest,
)


class WarehouseAPI(StoreAPI):
    @validate_request
    def createwarehouse(
        self,
        *,
        out_warehouse_id: str,
        name: str,
        intro: str,
        cover_locations: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：createwarehouse

        该接口用于创建区域仓库。

        :param out_warehouse_id: 外部仓库ID，一个店铺下，同一个外部ID只能创建一个仓库，最大128字符。
        :type out_warehouse_id: str
        :param name: 仓库名称。
        :type name: str
        :param intro: 仓库介绍。
        :type intro: str
        :param cover_locations: 覆盖区域，可以在创建后添加。
            每个元素使用以下字段。

            - address_id1（数值，省份地址编码）
            - address_id2（数值，市地址编码）
            - address_id3（数值，区地址编码）
            - address_id4（数值，街道地址编码）

        :type cover_locations: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_createwarehouse.md
        """
        return self._request(
            "POST",
            "/channels/ec/warehouse/create",
            json=CreatewarehouseRequest(
                out_warehouse_id=out_warehouse_id,
                name=name,
                intro=intro,
                cover_locations=cover_locations,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getwarehouselist(
        self, *, page_size: int, next_key: Optional[str] = None
    ) -> AccountResponse[GetWarehouseListResponse]:
        """接口英文名：getwarehouselist

        该接口用于查询区域仓库列表。

        :param page_size: 每页数量（最大不超过10）。
        :type page_size: int
        :param next_key: 由上次请求返回，记录翻页的上下文。
        :type next_key: Optional[str]
        :returns: GetWarehouseListResponse 对象，业务结果位于 data，其中的字段有 out_warehouse_ids、next_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWarehouseListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehouselist.md
        """
        return self._request(
            "POST",
            "/channels/ec/warehouse/list/get",
            json=GetWarehouseListRequest(
                page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=account_response_parser(GetWarehouseListResponse),
        )

    @validate_request
    def getwarehouse(
        self, *, out_warehouse_id: str
    ) -> AccountResponse[GetWarehouseResponse]:
        """接口英文名：getwarehouse

        该接口用于获取区域仓库。

        :param out_warehouse_id: 外部仓库ID，参考查询区域仓库列表接口。
        :type out_warehouse_id: str
        :returns: GetWarehouseResponse 对象，业务结果位于 data，其中的字段有 out_warehouse_id、name、intro。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWarehouseResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehouse.md
        """
        return self._request(
            "POST",
            "/channels/ec/warehouse/get",
            json=GetWarehouseRequest(out_warehouse_id=out_warehouse_id).to_payload(),
            result_processor=account_response_parser(GetWarehouseResponse),
        )

    @validate_request
    def updatewarehousedetail(
        self, *, out_warehouse_id: str, name: str, intro: str
    ) -> StatusResponse:
        """接口英文名：updatewarehousedetail

        该接口用于修改区域仓库详情。

        :param out_warehouse_id: 外部仓库ID，参考查询区域仓库列表接口。
        :type out_warehouse_id: str
        :param name: 仓库名称。
        :type name: str
        :param intro: 仓库介绍。
        :type intro: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_updatewarehousedetail.md
        """
        return self._request(
            "POST",
            "/channels/ec/warehouse/detail/update",
            json=UpdatewarehousedetailRequest(
                out_warehouse_id=out_warehouse_id, name=name, intro=intro
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def addcoverlocations(
        self, *, out_warehouse_id: str, cover_locations: List[JSON]
    ) -> StatusResponse:
        """接口英文名：addcoverlocations

        该接口用于批量增加覆盖区域。

        :param out_warehouse_id: 外部仓库ID，参考查询区域仓库列表接口。
        :type out_warehouse_id: str
        :param cover_locations: 覆盖区域，可从获取区域仓库接口获得。
            每个元素使用以下字段。

            - address_id1（数值）
            - address_id2（数值）
            - address_id3（数值）
            - address_id4（数值）

        :type cover_locations: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_addcoverlocations.md
        """
        return self._request(
            "POST",
            "/channels/ec/warehouse/coverlocations/add",
            json=AddcoverlocationsRequest(
                out_warehouse_id=out_warehouse_id, cover_locations=cover_locations
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def delcoverlocations(
        self, *, out_warehouse_id: str, cover_locations: List[JSON]
    ) -> StatusResponse:
        """接口英文名：delcoverlocations

        该接口用于批量删除覆盖区域。

        :param out_warehouse_id: 外部仓库ID，参考查询区域仓库列表接口。
        :type out_warehouse_id: str
        :param cover_locations: 覆盖区域，可从获取区域仓库接口获得。
            每个元素使用以下字段。

            - address_id1（数值）
            - address_id2（数值）
            - address_id3（数值）
            - address_id4（数值）

        :type cover_locations: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_delcoverlocations.md
        """
        return self._request(
            "POST",
            "/channels/ec/warehouse/coverlocations/del",
            json=DelcoverlocationsRequest(
                out_warehouse_id=out_warehouse_id, cover_locations=cover_locations
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getaddressprioritysort(
        self,
        *,
        address_id1: int,
        address_id2: Optional[int] = None,
        address_id3: Optional[int] = None,
        address_id4: Optional[int] = None,
    ) -> AccountResponse[GetAddressPrioritySortResponse]:
        """接口英文名：getaddressprioritysort

        该接口用于获取指定地址下区域仓库的优先级。

        :param address_id1: 省份地址编码。
        :type address_id1: int
        :param address_id2: 市地址编码。
        :type address_id2: Optional[int]
        :param address_id3: 区地址编码。
        :type address_id3: Optional[int]
        :param address_id4: 街道地址编码。
        :type address_id4: Optional[int]
        :returns: GetAddressPrioritySortResponse 对象，业务结果位于 data，其中的字段有 priority_sort。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAddressPrioritySortResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getaddressprioritysort.md
        """
        return self._request(
            "POST",
            "/channels/ec/warehouse/address/prioritysort/get",
            json=GetAddressPrioritySortRequest(
                address_id1=address_id1,
                address_id2=address_id2,
                address_id3=address_id3,
                address_id4=address_id4,
            ).to_payload(),
            result_processor=account_response_parser(GetAddressPrioritySortResponse),
        )

    @validate_request
    def setaddressprioritysort(
        self,
        *,
        address_id1: int,
        address_id2: Optional[int] = None,
        address_id3: Optional[int] = None,
        address_id4: Optional[int] = None,
        priority_sort: Optional[List[Any]] = None,
    ) -> StatusResponse:
        """接口英文名：setaddressprioritysort

        该接口用于设置指定地址下区域仓库的优先级。

        :param address_id1: 省份地址编码，可从获取区域仓库接口获得。
        :type address_id1: int
        :param address_id2: 市地址编码，可从获取区域仓库接口获得。
        :type address_id2: Optional[int]
        :param address_id3: 区地址编码，可从获取区域仓库接口获得。
        :type address_id3: Optional[int]
        :param address_id4: 街道地址编码，可从获取区域仓库接口获得。
        :type address_id4: Optional[int]
        :param priority_sort: 按照out_warehouse_id排序优先级从高到低。
        :type priority_sort: Optional[List[Any]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_setaddressprioritysort.md
        """
        return self._request(
            "POST",
            "/channels/ec/warehouse/address/prioritysort/set",
            json=SetaddressprioritysortRequest(
                address_id1=address_id1,
                address_id2=address_id2,
                address_id3=address_id3,
                address_id4=address_id4,
                priority_sort=priority_sort,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def updatewarehousestock(
        self,
        *,
        product_id: str,
        sku_id: str,
        out_warehouse_id: str,
        diff_type: int,
        num: int,
    ) -> StatusResponse:
        """接口英文名：updatewarehousestock

        该接口用于更新区域仓库存数量。

        :param product_id: 商品ID。
        :type product_id: str
        :param sku_id: skuID。
        :type sku_id: str
        :param out_warehouse_id: 外部仓库ID。
        :type out_warehouse_id: str
        :param diff_type: 修改类型。1: 增加；2:减少；3:设置。
        :type diff_type: int
        :param num: 增加、减少或者设置的库存值。
        :type num: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_updatewarehousestock.md
        """
        return self._request(
            "POST",
            "/channels/ec/warehouse/stock/update",
            json=UpdatewarehousestockRequest(
                product_id=product_id,
                sku_id=sku_id,
                out_warehouse_id=out_warehouse_id,
                diff_type=diff_type,
                num=num,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getwarehousestock(
        self, *, product_id: str, sku_id: str, out_warehouse_id: str
    ) -> AccountResponse[GetWarehouseStockResponse]:
        """接口英文名：getwarehousestock

        该接口用于获取区域仓库存数量。

        :param product_id: 商品ID。
        :type product_id: str
        :param sku_id: skuID。
        :type sku_id: str
        :param out_warehouse_id: 外部仓库ID。
        :type out_warehouse_id: str
        :returns: GetWarehouseStockResponse 对象，业务结果位于 data，其中的字段有 num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWarehouseStockResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehousestock.md
        """
        return self._request(
            "POST",
            "/channels/ec/warehouse/stock/get",
            json=GetWarehouseStockRequest(
                product_id=product_id, sku_id=sku_id, out_warehouse_id=out_warehouse_id
            ).to_payload(),
            result_processor=account_response_parser(GetWarehouseStockResponse),
        )

    @validate_request
    def getaddresscode(
        self, *, addr_code: Optional[int] = 0
    ) -> AccountResponse[GetAddressCodeResponse]:
        """接口英文名：getaddresscode

        该接口用于获取地址行政编码。

        :param addr_code: 地址行政编码，不填或者填0时，获取全国的省级行政编码。
        :type addr_code: Optional[int]
        :returns: GetAddressCodeResponse 对象，包含 addrs_msg、next_level_addrs。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAddressCodeResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getaddresscode.md
        """
        return self._request(
            "POST",
            "/channels/ec/basics/addresscode/get",
            json=GetAddressCodeRequest(addr_code=addr_code).to_payload(),
            result_processor=account_response_parser(GetAddressCodeResponse),
        )
