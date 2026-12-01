from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import (
    CustomerServiceAccountParams as CustomerServiceAccountParams,
)


class GetKfSessionParams(BaseRequest):
    open_id: str = Field(alias="openid", min_length=1, description="粉丝的openid")


class GetKfSessionResponse(BaseResponse):
    create_time: Optional[int] = Field(
        None, alias="createtime", description="会话接入时间"
    )
    kf_account: Optional[str] = Field(None, description="接待客服账号")


class GetKfSessionListSessionList(BaseResponse):
    create_time: Optional[int] = Field(
        None, alias="createtime", description="会话接入时间"
    )
    open_id: Optional[str] = Field(None, alias="openid", description="用户openid")


class GetKfSessionListResponse(BaseResponse):
    session_list: Optional[list[GetKfSessionListSessionList]] = Field(
        None, alias="sessionlist", description="会话列表"
    )


class GetWaitCaseWaitCaseList(BaseResponse):
    latest_time: Optional[int] = Field(None, description="用户的最后一条消息的时间")
    open_id: Optional[str] = Field(None, alias="openid", description="用户openid")


class GetWaitCaseResponse(BaseResponse):
    count: Optional[int] = Field(None, description="未接入会话数量")
    wait_case_list: Optional[list[GetWaitCaseWaitCaseList]] = Field(
        None,
        alias="waitcaselist",
        max_length=100,
        description="未接入会话列表，最多返回100条数据，按照来访顺序",
    )


class CloseSessionRequest(BaseRequest):
    kf_account: str = Field(description="完整客服账号，格式为：账号前缀@公众号微信号。")
    open_id: str = Field(alias="openid", description="粉丝的openid。")


class CreateKfSessionRequest(BaseRequest):
    kf_account: str = Field(description="完整客服账号，格式为：账号前缀@公众号微信号。")
    open_id: str = Field(alias="openid", description="粉丝的openid。")
