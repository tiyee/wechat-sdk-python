from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class GetCallbackParams(BaseRequest):
    mch_id: str = Field(
        alias="mchid", max_length=20, min_length=1, description="商户号"
    )


class GetCallbackResponse(BaseResponse):
    notify_url: str = Field(description="通知地址")
    app_id: Optional[str] = Field(None, alias="appid", description="公众账号ID")
    mch_id: str = Field(alias="mchid", description="商户号")


class UpdateCallbackResponse(BaseResponse):
    update_time: str = Field(description="修改时间")
    notify_url: str = Field(description="通知地址")
    app_id: Optional[str] = Field(None, alias="appid", description="公众账号ID")


class UpdateCallbackRequest(BaseRequest):
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    notify_url: str = Field(
        description="接收代金券营销事件通知的回调地址，须为可访问且不含查询参数的 HTTPS URL。"
    )
    switch: Optional[bool] = Field(
        None, description="营销事件推送开关，传 True 开启。关闭推送须在商户平台操作。"
    )
    app_id: Optional[str] = Field(None, alias="appid", description="调用账号的 AppID")
