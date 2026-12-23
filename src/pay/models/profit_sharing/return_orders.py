"""微信支付分账回退的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse


class GetReturnOrderParams(BaseRequest):
    """查询分账回退结果的查询参数.

    Attributes:
        out_order_no: 商户分账单号。
    """

    out_order_no: str = Field(max_length=64, min_length=1, description="商户分账单号")


class CreateReturnOrderResponse(BaseResponse):
    """请求分账回退的响应数据.

    Attributes:
        order_id: 微信分账单号。
        out_order_no: 商户分账单号。
        out_return_no: 商户回退单号。
        return_id: 微信回退单号。
        return_mch_id: 回退商户号。协议字段为 return_mchid。
        amount: 回退金额，单位为分。
        description: 回退描述。
        result: 回退结果。
        fail_reason: 失败原因。
        create_time: 创建时间。
        finish_time: 完成时间。
    """

    order_id: str = Field(max_length=64, description="微信分账单号")
    out_order_no: str = Field(max_length=64, description="商户分账单号")
    out_return_no: str = Field(max_length=64, description="商户回退单号")
    return_id: str = Field(max_length=64, description="微信回退单号")
    return_mch_id: str = Field(
        alias="return_mchid", max_length=32, description="回退商户号"
    )
    amount: int = Field(description="回退金额，单位为分")
    description: str = Field(max_length=80, description="回退描述")
    result: str = Field(description="回退结果")
    fail_reason: Optional[str] = Field(None, description="失败原因")
    create_time: str = Field(description="创建时间")
    finish_time: str = Field(description="完成时间")


class GetReturnOrderResponse(BaseResponse):
    """查询分账回退结果的响应数据.

    Attributes:
        order_id: 微信分账单号。
        out_order_no: 商户分账单号。
        out_return_no: 商户回退单号。
        return_id: 微信回退单号。
        return_mch_id: 回退商户号。协议字段为 return_mchid。
        amount: 回退金额，单位为分。
        description: 回退描述。
        result: 回退结果。
        fail_reason: 失败原因。
        create_time: 创建时间。
        finish_time: 完成时间。
    """

    order_id: str = Field(max_length=64, description="微信分账单号")
    out_order_no: str = Field(max_length=64, description="商户分账单号")
    out_return_no: str = Field(max_length=64, description="商户回退单号")
    return_id: str = Field(max_length=64, description="微信回退单号")
    return_mch_id: str = Field(
        alias="return_mchid", max_length=32, description="回退商户号"
    )
    amount: int = Field(description="回退金额，单位为分")
    description: str = Field(max_length=80, description="回退描述")
    result: str = Field(description="回退结果")
    fail_reason: Optional[str] = Field(None, description="失败原因")
    create_time: str = Field(description="创建时间")
    finish_time: str = Field(description="完成时间")


class CreateReturnOrderRequest(BaseRequest):
    """请求分账回退的请求参数.

    Attributes:
        order_id: 微信分账单号，与 out_order_no 二选一。
        out_order_no: 商户分账单号，与 order_id 二选一。
        out_return_no: 商户回退单号。
        return_mch_id: 回退商户号。协议字段为 return_mchid。
        amount: 回退金额，单位为分。
        description: 回退描述。
    """

    order_id: Optional[str] = Field(
        None, description="微信分账单号，与 out_order_no 二选一。"
    )
    out_order_no: Optional[str] = Field(
        None, description="商户分账单号，与 order_id 二选一。"
    )
    out_return_no: str = Field(description="商户回退单号。")
    return_mch_id: str = Field(alias="return_mchid", description="回退商户号。")
    amount: int = Field(description="回退金额，单位为分。")
    description: str = Field(description="回退描述。")
