"""微信支付代金券回调的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse


class GetCallbackParams(BaseRequest):
    """查询代金券消息通知地址的查询参数.

    Attributes:
        mch_id: 商户号。协议字段为 mchid。
    """

    mch_id: str = Field(
        alias="mchid", max_length=20, min_length=1, description="商户号"
    )


class GetCallbackResponse(BaseResponse):
    """查询代金券消息通知地址的响应数据.

    Attributes:
        notify_url: 通知地址。
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。协议字段为 mchid。
    """

    notify_url: str = Field(description="通知地址")
    app_id: Optional[str] = Field(None, alias="appid", description="公众账号ID")
    mch_id: str = Field(alias="mchid", description="商户号")


class UpdateCallbackResponse(BaseResponse):
    """设置代金券消息通知地址的响应数据.

    Attributes:
        update_time: 修改时间。
        notify_url: 通知地址。
        app_id: 公众账号ID。协议字段为 appid。
    """

    update_time: str = Field(description="修改时间")
    notify_url: str = Field(description="通知地址")
    app_id: Optional[str] = Field(None, alias="appid", description="公众账号ID")


class UpdateCallbackRequest(BaseRequest):
    """设置代金券消息通知地址的请求参数.

    Attributes:
        mch_id: 调用账号的商户号。协议字段为 mchid。
        notify_url: 接收代金券营销事件通知的回调地址，须为可访问且不含查询参数的 HTTPS URL。
        switch: 营销事件推送开关，传 True 开启。关闭推送须在商户平台操作。
        app_id: 调用账号的 AppID。协议字段为 appid。
    """

    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    notify_url: str = Field(
        description="接收代金券营销事件通知的回调地址，须为可访问且不含查询参数的 HTTPS URL。"
    )
    switch: Optional[bool] = Field(
        None, description="营销事件推送开关，传 True 开启。关闭推送须在商户平台操作。"
    )
    app_id: Optional[str] = Field(None, alias="appid", description="调用账号的 AppID")
