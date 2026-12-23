"""微信支付商家转账电子签约的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse


class CreateReceiptResponse(BaseResponse):
    """按商户或微信转账单号申请电子回单的响应数据.

    Attributes:
        state: 申请单状态。
        create_time: 申请单创建时间。
    """

    state: str = Field(description="申请单状态")
    create_time: str = Field(max_length=32, description="申请单创建时间")


class GetReceiptResponse(BaseResponse):
    """按商户或微信转账单号查询电子回单的响应数据.

    Attributes:
        state: 申请单状态。
        create_time: 申请单创建时间。
        update_time: 申请单更新时间。
        hash_type: 回单文件摘要类型。
        hash_value: 回单文件摘要值。
        download_url: 回单文件下载地址。
    """

    state: str = Field(description="申请单状态")
    create_time: str = Field(max_length=32, description="申请单创建时间")
    update_time: str = Field(max_length=32, description="申请单更新时间")
    hash_type: Optional[str] = Field(None, description="回单文件摘要类型")
    hash_value: Optional[str] = Field(
        None, max_length=512, description="回单文件摘要值"
    )
    download_url: Optional[str] = Field(
        None, max_length=3000, description="回单文件下载地址"
    )


class CreateReceiptRequest(BaseRequest):
    """按商户或微信转账单号申请电子回单的请求参数.

    Attributes:
        out_bill_no: 商户转账单号。
        transfer_bill_no: 微信转账单号。
    """

    out_bill_no: Optional[str] = Field(None, description="商户转账单号。")
    transfer_bill_no: Optional[str] = Field(None, description="微信转账单号。")
