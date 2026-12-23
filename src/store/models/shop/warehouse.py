"""微信小店仓库的数据模型."""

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
    """覆盖区域条目.

    Attributes:
        address_id1: 一级地址 ID。
        address_id2: 二级地址 ID。
        address_id3: 三级地址 ID。
        address_id4: 四级地址 ID。
    """

    address_id1: Optional[JSONNumber]
    address_id2: Optional[JSONNumber]
    address_id3: Optional[JSONNumber]
    address_id4: Optional[JSONNumber]


class GetWarehouseListData(BaseResponse):
    """接口返回的业务数据.

    Attributes:
        out_warehouse_ids: 外部仓库ID。
        next_key: 本次翻页的上下文，用于请求下一页，如果是空，则当前是最后一页。
    """

    out_warehouse_ids: Optional[list[str]] = Field(None, description="外部仓库ID")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页，如果是空，则当前是最后一页"
    )


class GetWarehouseListResponse(BaseResponse):
    """查询区域仓库列表的响应数据.

    Attributes:
        data: 接口返回的业务数据。
    """

    data: Optional[GetWarehouseListData] = Field(None, description="接口返回的业务数据")


class GetWarehouseDataCoverLocations(BaseResponse):
    """覆盖区域条目.

    Attributes:
        address_id1: 省份地址编码。
        address_id2: 市地址编码。
        address_id3: 区地址编码。
        address_id4: 街道地址编码。
    """

    address_id1: Optional[JSONNumber] = Field(None, description="省份地址编码")
    address_id2: Optional[JSONNumber] = Field(None, description="市地址编码")
    address_id3: Optional[JSONNumber] = Field(None, description="区地址编码")
    address_id4: Optional[JSONNumber] = Field(None, description="街道地址编码")


class GetWarehouseData(BaseResponse):
    """接口返回的业务数据.

    Attributes:
        out_warehouse_id: 外部仓库ID。
        name: 仓库名称。
        intro: 仓库介绍。
        cover_locations: 覆盖区域。
    """

    out_warehouse_id: Optional[str] = Field(None, description="外部仓库ID")
    name: Optional[str] = Field(None, description="仓库名称")
    intro: Optional[str] = Field(None, description="仓库介绍")
    cover_locations: Optional[list[GetWarehouseDataCoverLocations]] = Field(
        None, description="覆盖区域"
    )


class GetWarehouseResponse(BaseResponse):
    """获取区域仓库的响应数据.

    Attributes:
        data: 接口返回的业务数据。
    """

    data: Optional[GetWarehouseData] = Field(None, description="接口返回的业务数据")


class GetAddressPrioritySortData(BaseResponse):
    """数据信息.

    Attributes:
        priority_sort: 按照out_warehouse_id排序优先级从高到低。
    """

    priority_sort: Optional[list[str]] = Field(
        None, description="按照out_warehouse_id排序优先级从高到低"
    )


class GetAddressPrioritySortResponse(BaseResponse):
    """获取指定地址下区域仓库的优先级的响应数据.

    Attributes:
        data: 数据信息。
    """

    data: Optional[GetAddressPrioritySortData] = Field(None, description="数据信息")


class GetWarehouseStockData(BaseResponse):
    """库存信息.

    Attributes:
        num: 库存数量。
    """

    num: Optional[int] = Field(None, description="库存数量")


class GetWarehouseStockResponse(BaseResponse):
    """获取区域仓库存数量的响应数据.

    Attributes:
        data: 库存信息。
    """

    data: Optional[GetWarehouseStockData] = Field(None, description="库存信息")


class GetAddressCodeAddrsMsg(BaseResponse):
    """本行政编码地址信息.

    Attributes:
        name: 地址名称。
        code: 地址行政编码。
        level: 地址级别 1-省级 2-市级 3-区县级 4-街道。
    """

    name: Optional[str] = Field(None, description="地址名称")
    code: Optional[int] = Field(None, description="地址行政编码")
    level: Optional[JSONNumber] = Field(
        None, description="地址级别 1-省级 2-市级 3-区县级 4-街道"
    )


class GetAddressCodeNextLevelAddrs(BaseResponse):
    """下一级所有地址信息条目.

    Attributes:
        name: 地址名称。
        code: 地址行政编码。
        level: 地址级别 1-省级 2-市级 3-区县级 4-街道。
    """

    name: Optional[str] = Field(None, description="地址名称")
    code: Optional[int] = Field(None, description="地址行政编码")
    level: Optional[JSONNumber] = Field(
        None, description="地址级别 1-省级 2-市级 3-区县级 4-街道"
    )


class GetAddressCodeResponse(BaseResponse):
    """获取地址行政编码的响应数据.

    Attributes:
        addrs_msg: 本行政编码地址信息。
        next_level_addrs: 下一级所有地址信息。
    """

    addrs_msg: Optional[GetAddressCodeAddrsMsg] = Field(
        None, description="本行政编码地址信息"
    )
    next_level_addrs: Optional[list[GetAddressCodeNextLevelAddrs]] = Field(
        None, description="下一级所有地址信息"
    )


class CreateWarehouseRequest(BaseRequest):
    """创建区域仓库的请求参数.

    Attributes:
        out_warehouse_id: 外部仓库ID，一个店铺下，同一个外部ID只能创建一个仓库，最大128字符。
        name: 仓库名称。
        intro: 仓库介绍。
        cover_locations: 覆盖区域，可以在创建后添加。
    """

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
    """查询区域仓库列表的请求参数.

    Attributes:
        page_size: 每页数量（最大不超过10）。
        next_key: 由上次请求返回，记录翻页的上下文。
    """

    page_size: int = Field(le=10, description="每页数量（最大不超过10）。")
    next_key: Optional[str] = Field(
        None, description="由上次请求返回，记录翻页的上下文。"
    )


class GetWarehouseRequest(BaseRequest):
    """获取区域仓库的请求参数.

    Attributes:
        out_warehouse_id: 外部仓库ID，参考查询区域仓库列表接口。
    """

    out_warehouse_id: str = Field(description="外部仓库ID，参考查询区域仓库列表接口。")


class UpdateWarehouseDetailRequest(BaseRequest):
    """修改区域仓库详情的请求参数.

    Attributes:
        out_warehouse_id: 外部仓库ID，参考查询区域仓库列表接口。
        name: 仓库名称。
        intro: 仓库介绍。
    """

    out_warehouse_id: str = Field(description="外部仓库ID，参考查询区域仓库列表接口。")
    name: str = Field(description="仓库名称。")
    intro: str = Field(description="仓库介绍。")


class AddCoverLocationsRequest(BaseRequest):
    """批量增加覆盖区域的请求参数.

    Attributes:
        out_warehouse_id: 外部仓库ID，参考查询区域仓库列表接口。
        cover_locations: 覆盖区域，可从获取区域仓库接口获得。
    """

    out_warehouse_id: str = Field(description="外部仓库ID，参考查询区域仓库列表接口。")
    cover_locations: List[RequestObject[CoverLocationsFields]] = Field(
        description="覆盖区域，可从获取区域仓库接口获得。"
    )


class DelCoverLocationsRequest(BaseRequest):
    """批量删除覆盖区域的请求参数.

    Attributes:
        out_warehouse_id: 外部仓库ID，参考查询区域仓库列表接口。
        cover_locations: 覆盖区域，可从获取区域仓库接口获得。
    """

    out_warehouse_id: str = Field(description="外部仓库ID，参考查询区域仓库列表接口。")
    cover_locations: List[RequestObject[CoverLocationsFields]] = Field(
        description="覆盖区域，可从获取区域仓库接口获得。"
    )


class GetAddressPrioritySortRequest(BaseRequest):
    """获取指定地址下区域仓库的优先级的请求参数.

    Attributes:
        address_id1: 省份地址编码。
        address_id2: 市地址编码。
        address_id3: 区地址编码。
        address_id4: 街道地址编码。
    """

    address_id1: int = Field(description="省份地址编码。")
    address_id2: Optional[int] = Field(None, description="市地址编码。")
    address_id3: Optional[int] = Field(None, description="区地址编码。")
    address_id4: Optional[int] = Field(None, description="街道地址编码。")


class SetAddressPrioritySortRequest(BaseRequest):
    """设置指定地址下区域仓库的优先级的请求参数.

    Attributes:
        address_id1: 省份地址编码，可从获取区域仓库接口获得。
        address_id2: 市地址编码，可从获取区域仓库接口获得。
        address_id3: 区地址编码，可从获取区域仓库接口获得。
        address_id4: 街道地址编码，可从获取区域仓库接口获得。
        priority_sort: 按照out_warehouse_id排序优先级从高到低。
    """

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
    """更新区域仓库存数量的请求参数.

    Attributes:
        product_id: 商品ID。
        sku_id: SKU 标识。
        out_warehouse_id: 外部仓库ID。
        diff_type: 修改类型。1: 增加；2:减少；3:设置。
        num: 增加、减少或者设置的库存值。
    """

    product_id: str = Field(description="商品ID。")
    sku_id: str = Field(description="skuID。")
    out_warehouse_id: str = Field(description="外部仓库ID。")
    diff_type: int = Field(description="修改类型。1: 增加；2:减少；3:设置。")
    num: int = Field(description="增加、减少或者设置的库存值。")


class GetWarehouseStockRequest(BaseRequest):
    """获取区域仓库存数量的请求参数.

    Attributes:
        product_id: 商品ID。
        sku_id: SKU 标识。
        out_warehouse_id: 外部仓库ID。
    """

    product_id: str = Field(description="商品ID。")
    sku_id: str = Field(description="skuID。")
    out_warehouse_id: str = Field(description="外部仓库ID。")


class GetAddressCodeRequest(BaseRequest):
    """获取地址行政编码的请求参数.

    Attributes:
        addr_code: 地址行政编码，不填或者填0时，获取全国的省级行政编码。
    """

    addr_code: Optional[int] = Field(
        0, description="地址行政编码，不填或者填0时，获取全国的省级行政编码。"
    )
