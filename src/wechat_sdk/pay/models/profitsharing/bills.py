from typing import Literal, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, ISODateString


class GetBillParams(BaseRequest):
    bill_date: ISODateString = Field(description="账单日期，格式为 YYYY-MM-DD")
    tar_type: Optional[Literal["GZIP"]] = Field(None, description="压缩类型")


class GetBillResponse(BaseResponse):
    hash_type: str = Field(description="哈希类型")
    hash_value: str = Field(max_length=1024, description="哈希值")
    download_url: str = Field(min_length=1, max_length=2048, description="下载地址")
