from typing import Annotated, Literal, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse

SpuId = Annotated[str, Field(pattern=r"\S")]
UsageQuantity = Annotated[str, Field(pattern=r"^[0-9]+$")]


class GetRecentAverageUsageParams(BaseRequest):
    spu_id: SpuId = Field(alias="spuId", description="商品SPU ID")


class GetUsageDetailParams(BaseRequest):
    spu_id: SpuId = Field(alias="spuId", description="商品SPU ID")
    offset: int = Field(ge=0, description="分页偏移量，从0开始")
    limit: int = Field(ge=0, le=20, description="每页个数，最大20")


class GetRecentAverageUsageResponse(BaseResponse):
    average_data: Optional[JSONNumber] = Field(
        None,
        alias="averageData",
        ge=0,
        description="模糊化后的最近月平均用量，50 表示每月不超过 50 次",
    )


class GetUsageDetailDetailList(BaseResponse):
    pkg_id: Optional[str] = Field(None, alias="pkgId", description="资源包ID")
    status: Optional[Literal[1, 2, 3]] = Field(
        None, description="资源包状态，1 表示生效中，2 表示未生效，3 表示已失效"
    )
    start_time: Optional[int] = Field(
        None, alias="startTime", description="额度有效期开始时间戳（单位：秒）"
    )
    end_time: Optional[int] = Field(
        None, alias="endTime", description="额度有效期至结束时间戳（单位：秒）"
    )
    all: Optional[UsageQuantity] = Field(
        None, description="资源包的额度容量，以十进制字符串表示"
    )
    used: Optional[UsageQuantity] = Field(
        None, description="资源包的已用额度，以十进制字符串表示"
    )
    spu_id: Optional[str] = Field(
        None, alias="spuId", description="额度来源的商品SPU ID（64位数字）"
    )
    sku_id: Optional[str] = Field(
        None, alias="skuId", description="额度来源的商品SKU ID（64位数字）"
    )
    source: Optional[Literal[1, 2, 3, 4, 5]] = Field(
        None,
        description="额度来源，1 表示体验额度，2 表示购买，3 表示服务商分配，4 和 5 表示其他",
    )


class GetUsageDetailResponse(BaseResponse):
    effective_use: Optional[UsageQuantity] = Field(
        None, alias="effectiveUse", description="累计用量（64位数字），用于资源包类商品"
    )
    effective_all: Optional[UsageQuantity] = Field(
        None,
        alias="effectiveAll",
        description="资源总量（64位数字），用于资源包类商品（已废弃）",
    )
    all: Optional[UsageQuantity] = Field(
        None, description="资源可用总量（64位数字），用于资源包类商品"
    )
    start_service_time: Optional[int] = Field(
        None,
        alias="startServiceTime",
        description="订阅开始时间戳（单位：秒），用于订阅类商品",
    )
    end_service_time: Optional[int] = Field(
        None,
        alias="endServiceTime",
        description="订阅结束时间戳（单位：秒），用于订阅类商品",
    )
    total: Optional[int] = Field(None, ge=0, description="用量详情列表总数")
    detail_list: Optional[list[GetUsageDetailDetailList]] = Field(
        None, alias="detailList", description="资源包用量明细列表"
    )
