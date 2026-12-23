"""公众号客服消息管理的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse
from ....core.models.account import (
    CustomerServiceAccountParams as CustomerServiceAccountParams,
)


class GetKfSessionParams(BaseRequest):
    """查询指定用户当前的客服会话状态的查询参数.

    Attributes:
        open_id: 粉丝的openid。
    """

    open_id: str = Field(alias="openid", min_length=1, description="粉丝的openid")


class GetKfSessionResponse(BaseResponse):
    """查询指定用户当前的客服会话状态的响应数据.

    Attributes:
        create_time: 会话接入时间。协议字段为 createtime。
        kf_account: 接待客服账号。
    """

    create_time: Optional[int] = Field(
        None, alias="createtime", description="会话接入时间"
    )
    kf_account: Optional[str] = Field(None, description="接待客服账号")


class GetKfSessionListSessionList(BaseResponse):
    """会话条目.

    Attributes:
        create_time: 会话接入时间。协议字段为 createtime。
        open_id: 用户openid。
    """

    create_time: Optional[int] = Field(
        None, alias="createtime", description="会话接入时间"
    )
    open_id: Optional[str] = Field(None, alias="openid", description="用户openid")


class GetKfSessionListResponse(BaseResponse):
    """列出指定客服账号正在接待的用户的响应数据.

    Attributes:
        session_list: 会话列表。协议字段为 sessionlist。
    """

    session_list: Optional[list[GetKfSessionListSessionList]] = Field(
        None, alias="sessionlist", description="会话列表"
    )


class GetWaitCaseWaitCaseList(BaseResponse):
    """未接入会话条目.

    Attributes:
        latest_time: 用户的最后一条消息的时间。
        open_id: 用户openid。
    """

    latest_time: Optional[int] = Field(None, description="用户的最后一条消息的时间")
    open_id: Optional[str] = Field(None, alias="openid", description="用户openid")


class GetWaitCaseResponse(BaseResponse):
    """列出正在等待客服接入的用户的响应数据.

    Attributes:
        count: 未接入会话数量。
        wait_case_list: 未接入会话列表，最多返回100条数据，按照来访顺序。协议字段为 waitcaselist。
    """

    count: Optional[int] = Field(None, description="未接入会话数量")
    wait_case_list: Optional[list[GetWaitCaseWaitCaseList]] = Field(
        None,
        alias="waitcaselist",
        max_length=100,
        description="未接入会话列表，最多返回100条数据，按照来访顺序",
    )


class CloseSessionRequest(BaseRequest):
    """关闭客服与指定用户的会话的请求参数.

    Attributes:
        kf_account: 完整客服账号，格式为：账号前缀@公众号微信号。
        open_id: 粉丝的openid。
    """

    kf_account: str = Field(description="完整客服账号，格式为：账号前缀@公众号微信号。")
    open_id: str = Field(alias="openid", description="粉丝的openid。")


class CreateKfSessionRequest(BaseRequest):
    """为指定用户和客服账号建立会话的请求参数.

    Attributes:
        kf_account: 完整客服账号，格式为：账号前缀@公众号微信号。
        open_id: 粉丝的openid。
    """

    kf_account: str = Field(description="完整客服账号，格式为：账号前缀@公众号微信号。")
    open_id: str = Field(alias="openid", description="粉丝的openid。")
