"""微信支付账单的数据模型."""

from typing import Literal, Optional

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse, ISODateString


class GetTradeBillParams(BaseRequest):
    """申请交易账单的查询参数.

    Attributes:
        bill_date: 账单日期，格式为 YYYY-MM-DD。
        bill_type: 账单类型。
        tar_type: 压缩类型。
    """

    bill_date: ISODateString = Field(description="账单日期，格式为 YYYY-MM-DD")
    bill_type: Optional[Literal["ALL", "SUCCESS", "REFUND"]] = Field(
        None, description="账单类型"
    )
    tar_type: Optional[Literal["GZIP"]] = Field(None, description="压缩类型")


class GetFundFlowBillParams(BaseRequest):
    """申请资金账单的查询参数.

    Attributes:
        bill_date: 账单日期，格式为 YYYY-MM-DD。
        account_type: 资金账户类型。
        tar_type: 压缩类型。
    """

    bill_date: ISODateString = Field(description="账单日期，格式为 YYYY-MM-DD")
    account_type: Optional[Literal["BASIC", "OPERATION", "FEES"]] = Field(
        None, description="资金账户类型"
    )
    tar_type: Optional[Literal["GZIP"]] = Field(None, description="压缩类型")


class GetTradeBillResponse(BaseResponse):
    """申请交易账单的响应数据.

    Attributes:
        hash_type: 哈希类型。
        hash_value: 哈希值。
        download_url: 下载地址。
    """

    hash_type: str = Field(description="哈希类型")
    hash_value: str = Field(max_length=1024, description="哈希值")
    download_url: str = Field(min_length=1, max_length=2048, description="下载地址")


class GetFundFlowBillResponse(BaseResponse):
    """申请资金账单的响应数据.

    Attributes:
        hash_type: 哈希类型。
        hash_value: 哈希值。
        download_url: 下载地址。
    """

    hash_type: str = Field(description="哈希类型")
    hash_value: str = Field(max_length=1024, description="哈希值")
    download_url: str = Field(min_length=1, max_length=2048, description="下载地址")
