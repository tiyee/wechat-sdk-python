"""微信支付用户积分的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse


class GetCommitStatusParams(BaseRequest):
    """商圈会员待积分状态查询的查询参数.

    Attributes:
        sub_mch_id: 子商户号。协议字段为 sub_mchid。
        brand_id: 品牌ID。协议字段为 brandid。
        app_id: 应用ID。协议字段为 appid。
    """

    sub_mch_id: Optional[str] = Field(
        None, alias="sub_mchid", max_length=32, description="子商户号"
    )
    brand_id: int = Field(alias="brandid", description="品牌ID")
    app_id: str = Field(
        alias="appid", max_length=128, min_length=1, description="应用ID"
    )


class GetCommitStatusResponse(BaseResponse):
    """商圈会员待积分状态查询的响应数据.

    Attributes:
        points_commit_status: 商圈会员待积分状态。
    """

    points_commit_status: Optional[str] = Field(None, description="商圈会员待积分状态")
