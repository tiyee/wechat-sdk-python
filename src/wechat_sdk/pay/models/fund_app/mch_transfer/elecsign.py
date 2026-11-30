from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class CreateReceiptResponse(BaseResponse):
    state: str = Field(description="申请单状态")
    create_time: str = Field(max_length=32, description="申请单创建时间")


class GetReceiptResponse(BaseResponse):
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
    out_bill_no: Optional[str] = Field(None, description="商户转账单号。")
    transfer_bill_no: Optional[str] = Field(None, description="微信转账单号。")
