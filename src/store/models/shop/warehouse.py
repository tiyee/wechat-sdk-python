from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class CoverLocationsFields(RequestFields, total=False):
    address_id1: Optional[JSONNumber]
    address_id2: Optional[JSONNumber]
    address_id3: Optional[JSONNumber]
    address_id4: Optional[JSONNumber]


class GetWarehouseListData(BaseResponse):
    out_warehouse_ids: Optional[list[str]] = Field(None, description="外部仓库ID")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页，如果是空，则当前是最后一页"
    )


class GetWarehouseListResponse(BaseResponse):
    data: Optional[GetWarehouseListData] = Field(None, description="接口返回的业务数据")


class GetWarehouseDataCoverLocations(BaseResponse):
    address_id1: Optional[JSONNumber] = Field(None, description="省份地址编码")
    address_id2: Optional[JSONNumber] = Field(None, description="市地址编码")
    address_id3: Optional[JSONNumber] = Field(None, description="区地址编码")
    address_id4: Optional[JSONNumber] = Field(None, description="街道地址编码")


class GetWarehouseData(BaseResponse):
    out_warehouse_id: Optional[str] = Field(None, description="外部仓库ID")
    name: Optional[str] = Field(None, description="仓库名称")
    intro: Optional[str] = Field(None, description="仓库介绍")
    cover_locations: Optional[list[GetWarehouseDataCoverLocations]] = Field(
        None, description="覆盖区域"
    )


class GetWarehouseResponse(BaseResponse):
    data: Optional[GetWarehouseData] = Field(None, description="接口返回的业务数据")


class GetAddressPrioritySortData(BaseResponse):
    priority_sort: Optional[list[str]] = Field(
        None, description="按照out_warehouse_id排序优先级从高到低"
    )


class GetAddressPrioritySortResponse(BaseResponse):
    data: Optional[GetAddressPrioritySortData] = Field(None, description="数据信息")


class GetWarehouseStockData(BaseResponse):
    num: Optional[int] = Field(None, description="库存数量")


class GetWarehouseStockResponse(BaseResponse):
    data: Optional[GetWarehouseStockData] = Field(None, description="库存信息")


class GetAddressCodeAddrsMsg(BaseResponse):
    name: Optional[str] = Field(None, description="地址名称")
    code: Optional[int] = Field(None, description="地址行政编码")
    level: Optional[JSONNumber] = Field(
        None, description="地址级别 1-省级 2-市级 3-区县级 4-街道"
    )


class GetAddressCodeNextLevelAddrs(BaseResponse):
    name: Optional[str] = Field(None, description="地址名称")
    code: Optional[int] = Field(None, description="地址行政编码")
    level: Optional[JSONNumber] = Field(
        None, description="地址级别 1-省级 2-市级 3-区县级 4-街道"
    )


class GetAddressCodeResponse(BaseResponse):
    addrs_msg: Optional[GetAddressCodeAddrsMsg] = Field(
        None, description="本行政编码地址信息"
    )
    next_level_addrs: Optional[list[GetAddressCodeNextLevelAddrs]] = Field(
        None, description="下一级所有地址信息"
    )


class CreateWarehouseRequest(BaseRequest):
    out_warehouse_id: str = Field(
        max_length=128,
        description="外部仓库ID，一个店铺下，同一个外部ID只能创建一个仓库，最大128字符。",
    )
    name: str = Field(description="仓库名称。")
    intro: str = Field(description="仓库介绍。")
    cover_locations: Optional[List[RequestObject[CoverLocationsFields]]] = Field(
        None, description="覆盖区域，可以在创建后添加。"
    )


class GetWarehouseListRequest(BaseRequest):
    page_size: int = Field(le=10, description="每页数量（最大不超过10）。")
    next_key: Optional[str] = Field(
        None, description="由上次请求返回，记录翻页的上下文。"
    )


class GetWarehouseRequest(BaseRequest):
    out_warehouse_id: str = Field(description="外部仓库ID，参考查询区域仓库列表接口。")


class UpdateWarehouseDetailRequest(BaseRequest):
    out_warehouse_id: str = Field(description="外部仓库ID，参考查询区域仓库列表接口。")
    name: str = Field(description="仓库名称。")
    intro: str = Field(description="仓库介绍。")


class AddCoverLocationsRequest(BaseRequest):
    out_warehouse_id: str = Field(description="外部仓库ID，参考查询区域仓库列表接口。")
    cover_locations: List[RequestObject[CoverLocationsFields]] = Field(
        description="覆盖区域，可从获取区域仓库接口获得。"
    )


class DelCoverLocationsRequest(BaseRequest):
    out_warehouse_id: str = Field(description="外部仓库ID，参考查询区域仓库列表接口。")
    cover_locations: List[RequestObject[CoverLocationsFields]] = Field(
        description="覆盖区域，可从获取区域仓库接口获得。"
    )


class GetAddressPrioritySortRequest(BaseRequest):
    address_id1: int = Field(description="省份地址编码。")
    address_id2: Optional[int] = Field(None, description="市地址编码。")
    address_id3: Optional[int] = Field(None, description="区地址编码。")
    address_id4: Optional[int] = Field(None, description="街道地址编码。")


class SetAddressPrioritySortRequest(BaseRequest):
    address_id1: int = Field(description="省份地址编码，可从获取区域仓库接口获得。")
    address_id2: Optional[int] = Field(
        None, description="市地址编码，可从获取区域仓库接口获得。"
    )
    address_id3: Optional[int] = Field(
        None, description="区地址编码，可从获取区域仓库接口获得。"
    )
    address_id4: Optional[int] = Field(
        None, description="街道地址编码，可从获取区域仓库接口获得。"
    )
    priority_sort: Optional[List[JSONValue]] = Field(
        None, description="按照out_warehouse_id排序优先级从高到低。"
    )


class UpdateWarehouseStockRequest(BaseRequest):
    product_id: str = Field(description="商品ID。")
    sku_id: str = Field(description="skuID。")
    out_warehouse_id: str = Field(description="外部仓库ID。")
    diff_type: int = Field(description="修改类型。1: 增加；2:减少；3:设置。")
    num: int = Field(description="增加、减少或者设置的库存值。")


class GetWarehouseStockRequest(BaseRequest):
    product_id: str = Field(description="商品ID。")
    sku_id: str = Field(description="skuID。")
    out_warehouse_id: str = Field(description="外部仓库ID。")


class GetAddressCodeRequest(BaseRequest):
    addr_code: Optional[int] = Field(
        0, description="地址行政编码，不填或者填0时，获取全国的省级行政编码。"
    )
