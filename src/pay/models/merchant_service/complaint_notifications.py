"""微信支付商户服务投诉通知的数据模型."""

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import EmptyResponse as EmptyResponse


class CreateCallbackResponse(BaseResponse):
    """创建投诉通知回调地址的响应数据.

    Attributes:
        mch_id: 商户号。协议字段为 mchid。
        url: 通知地址。
    """

    mch_id: str = Field(alias="mchid", max_length=64, description="商户号")
    url: str = Field(max_length=255, description="通知地址")


class GetCallbackResponse(BaseResponse):
    """查询投诉通知回调地址的响应数据.

    Attributes:
        mch_id: 商户号。协议字段为 mchid。
        url: 通知地址。
    """

    mch_id: str = Field(alias="mchid", max_length=64, description="商户号")
    url: str = Field(max_length=255, description="通知地址")


class UpdateCallbackResponse(BaseResponse):
    """更新投诉通知回调地址的响应数据.

    Attributes:
        mch_id: 商户号。协议字段为 mchid。
        url: 通知地址。
    """

    mch_id: str = Field(alias="mchid", max_length=64, description="商户号")
    url: str = Field(max_length=255, description="通知地址")


class CreateCallbackRequest(BaseRequest):
    """创建投诉通知回调地址的请求参数.

    Attributes:
        url: 通知地址。
    """

    url: str = Field(description="通知地址。")


class UpdateCallbackRequest(BaseRequest):
    """更新投诉通知回调地址的请求参数.

    Attributes:
        url: 通知地址。
    """

    url: str = Field(description="通知地址。")
