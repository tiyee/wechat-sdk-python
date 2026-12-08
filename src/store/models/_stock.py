from typing import List, Optional, Union

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ...core.models import StatusResponse as StatusResponse


class GetStockDataWarehouseStocks(BaseResponse):
    out_warehouse_id: Optional[str] = Field(None, description="区域库存外部 id")
    num: Optional[int] = Field(None, description="区域库存数量")
    lock_stock: Optional[int] = Field(
        None, description="区域库存的锁定库存（已下单未支付的库存）数量"
    )


class GetStockData(BaseResponse):
    limited_discount_stock_num: Optional[int] = Field(
        None, description="限时抢购库存数量（已废弃，默认返回 0 ）"
    )
    normal_stock_num: Optional[int] = Field(None, description="通用库存数量")
    total_stock_num: Optional[int] = Field(
        None, description="库存总量：通用库存数量 + 区域库存总量"
    )
    warehouse_stocks: Optional[list[GetStockDataWarehouseStocks]] = Field(
        None, description="区域库存"
    )


class GetStockResponse(BaseResponse):
    data: Optional[GetStockData] = Field(None, description="接口返回的业务数据")


class BatchGetStockDataSpuStockListSkuStock(BaseResponse):
    sku_id: Optional[Union[int, str]] = Field(None, description="skuID")
    normal_stock_num: Optional[int] = Field(None, description="普通/通用库存数量")
    limited_discount_stock_num: Optional[int] = Field(
        None, description="限时抢购库存数量（已废弃，默认返回 0 ）"
    )
    warehouse_stocks: Optional[list[GetStockDataWarehouseStocks]] = Field(
        None, description="区域库存"
    )
    finder_total_num: Optional[int] = Field(
        None, description="达人专属计划营销库存数量"
    )
    total_stock_num: Optional[int] = Field(
        None,
        description="库存总量：普通/通用库存数量 + 区域库存总量 + 直播预热/专享库存",
    )
    exclusive_num: Optional[int] = Field(None, description="直播预热专属库存")


class BatchGetStockDataSpuStockList(BaseResponse):
    product_id: Optional[Union[int, str]] = Field(None, description="商品 ID")
    sku_stock: Optional[list[BatchGetStockDataSpuStockListSkuStock]] = Field(
        None, description="sku 库存"
    )


class BatchGetStockData(BaseResponse):
    spu_stock_list: Optional[list[BatchGetStockDataSpuStockList]] = Field(
        None, description="spu 库存"
    )


class BatchGetStockResponse(BaseResponse):
    data: Optional[BatchGetStockData] = Field(None, description="接口返回的业务数据")


class GetStockFlowDataStockFlowInfoListExtInfo(BaseResponse):
    unmove_from_stock_sub_type: Optional[int] = Field(
        None,
        description="归还的源库存子类型，枚举值参考下文，该字段仅对仅对 op_type=7 生效",
    )
    move_to_stock_sub_type: Optional[int] = Field(
        None,
        description="分配的目标库存子类型，枚举值参考下文，该字段仅对仅对 op_type=6 生效",
    )
    upload_source: Optional[JSONNumber] = Field(
        None, description="操作来源，该字段仅对 op_type=1/2/3 生效"
    )
    order_id: Optional[Union[int, str]] = Field(
        None, description="订单 id ，该字段仅对 op_type=4/5 生效"
    )
    out_warehouse_id: Optional[str] = Field(
        None, description="区域仓库 id ，该字段仅对 stock_sub_type=3 生效"
    )
    limited_discount_id: Optional[Union[int, str]] = Field(
        None, description="限时抢购任务 id ，该字段仅对 stock_sub_type=2 生效"
    )
    finder_id: Optional[str] = Field(None, description="达人的视频号 finder_id")


class GetStockFlowDataStockFlowInfoList(BaseResponse):
    amount: Optional[int] = Field(None, description="操作数量")
    beginning_amount: Optional[int] = Field(None, description="开始数量")
    ending_amount: Optional[int] = Field(None, description="结束数量")
    stock_sub_type: Optional[int] = Field(
        None, description="本次开始结束数量的库存子类型"
    )
    op_type: Optional[int] = Field(None, description="库存事件类型")
    update_time: Optional[int] = Field(None, description="流水发生时间，秒级时间戳")
    ext_info: Optional[GetStockFlowDataStockFlowInfoListExtInfo] = Field(
        None, description="额外信息"
    )


class GetStockFlowData(BaseResponse):
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    stock_flow_info_list: Optional[list[GetStockFlowDataStockFlowInfoList]] = Field(
        None, description="库存流水"
    )


class GetStockFlowResponse(BaseResponse):
    data: Optional[GetStockFlowData] = Field(None, description="接口返回的业务数据")


class GetStockRequest(BaseRequest):
    product_id: str = Field(description="内部商品 ID。")
    sku_id: str = Field(description="内部 sku_id。")


class BatchGetStockRequest(BaseRequest):
    product_id: List[JSONValue] = Field(
        max_length=50, description="商品 ID 列表，上限为 50。"
    )
    stock_type: Optional[int] = Field(0, description="不填默认为 0。")
    finder_id: Optional[str] = Field(
        None, description="达人的视频号 finder_id ，若 StockType 为 1 则必填。"
    )
    stock_type_id: Optional[str] = Field(
        None, description="库存类型 id ，若 StockType 不为 0 且不为 1 则必填。"
    )


class GetStockFlowRequest(BaseRequest):
    product_id: int = Field(description="内部商品 ID。")
    sku_id: int = Field(description="内部 sku_id。")
    stock_type: int = Field(description="库存类型。")
    finder_id: Optional[str] = Field(
        None, description="达人的视频号 finder_id ，若 StockType 为 1 则必填。"
    )
    begin_time: int = Field(description="时间范围开始时间戳，秒级。")
    end_time: int = Field(description="时间范围结束时间戳，秒级。")
    op_type_list: Optional[List[int]] = Field(None, description="库存事件类型。")
    page_size: int = Field(description="每页数量。")
    next_key: Optional[str] = Field(
        None, description="由上次请求返回，记录翻页的上下文。"
    )
    stock_type_id: Optional[str] = Field(
        None, description="库存类型 id ，若 StockType 不为 0 且不为 1 则必填。"
    )


class UpdateStockRequest(BaseRequest):
    product_id: str = Field(description="内部商品 ID。")
    sku_id: str = Field(description="内部 sku_id。")
    diff_type: int = Field(
        description="修改类型。 1=增加，2=减少，3=设置。 建议使用 1 或 2 ，不建议使用 3 ，因为使用 3 在高并发场景可能会出现预期外表现。"
    )
    num: int = Field(description="增加、减少或者设置的库存值。")
