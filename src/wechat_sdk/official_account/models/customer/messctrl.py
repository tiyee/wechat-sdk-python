from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import (
    CustomerServiceAccountParams as CustomerServiceAccountParams,
)


class GetKfSessionParams(BaseRequest):
    openid: str = Field(min_length=1, description="粉丝的openid")


class GetKfSessionResponse(BaseResponse):
    createtime: Optional[int] = Field(None, description="会话接入时间")
    kf_account: Optional[str] = Field(None, description="接待客服账号")


class GetKfSessionListSessionList(BaseResponse):
    createtime: Optional[int] = Field(None, description="会话接入时间")
    openid: Optional[str] = Field(None, description="用户openid")


class GetKfSessionListResponse(BaseResponse):
    sessionlist: Optional[list[GetKfSessionListSessionList]] = Field(
        None, description="会话列表"
    )


class GetWaitcaseWaitcaselist(BaseResponse):
    latest_time: Optional[int] = Field(None, description="用户的最后一条消息的时间")
    openid: Optional[str] = Field(None, description="用户openid")


class GetWaitcaseResponse(BaseResponse):
    count: Optional[int] = Field(None, description="未接入会话数量")
    waitcaselist: Optional[list[GetWaitcaseWaitcaselist]] = Field(
        None,
        max_length=100,
        description="未接入会话列表，最多返回100条数据，按照来访顺序",
    )


class CloseSessionRequest(BaseRequest):
    kf_account: str = Field(description="完整客服账号，格式为：账号前缀@公众号微信号。")
    openid: str = Field(description="粉丝的openid。")


class CreatekfsessionRequest(BaseRequest):
    kf_account: str = Field(description="完整客服账号，格式为：账号前缀@公众号微信号。")
    openid: str = Field(description="粉丝的openid。")
