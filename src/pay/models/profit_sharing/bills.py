"""微信支付分账账单的数据模型."""

from typing import Literal, Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, ISODateString


class GetBillParams(BaseRequest):
    """申请分账账单的查询参数.

    Attributes:
        bill_date: 账单日期，格式为 YYYY-MM-DD。
        tar_type: 压缩类型。
    """

    bill_date: ISODateString = Field(description="账单日期，格式为 YYYY-MM-DD")
    tar_type: Optional[Literal["GZIP"]] = Field(None, description="压缩类型")


class GetBillResponse(BaseResponse):
    """申请分账账单的响应数据.

    Attributes:
        hash_type: 哈希类型。
        hash_value: 哈希值。
        download_url: 下载地址。
    """

    hash_type: str = Field(description="哈希类型")
    hash_value: str = Field(max_length=1024, description="哈希值")
    download_url: str = Field(min_length=1, max_length=2048, description="下载地址")
