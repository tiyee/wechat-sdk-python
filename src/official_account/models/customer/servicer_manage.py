from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import (
    CustomerServiceAccountParams as CustomerServiceAccountParams,
)
from wechat_sdk.core.models.account import (
    CustomerServiceListParams as CustomerServiceListParams,
)


class GetKfListKfList(BaseResponse):
    kf_account: Optional[str] = Field(
        None, description="完整客服账号，格式为：账号前缀@公众号微信号"
    )
    kf_nick: Optional[str] = Field(None, description="客服昵称")
    kf_id: Optional[str] = Field(None, description="客服编号")
    kf_head_img_url: Optional[str] = Field(
        None, alias="kf_headimgurl", description="客服头像"
    )
    kf_wx: Optional[str] = Field(
        None, description="如果客服账号已绑定了客服人员微信号， 则此处显示微信号"
    )
    invite_wx: Optional[str] = Field(
        None,
        description="如果客服账号尚未绑定微信号，但是已经发起了一个绑定邀请， 则此处显示绑定邀请的微信号",
    )
    invite_expire_time: Optional[str] = Field(
        None,
        description="如果客服账号尚未绑定微信号，但是已经发起过一个绑定邀请， 邀请的过期时间，为unix 时间戳",
    )
    invite_status: Optional[str] = Field(
        None,
        description="邀请的状态，有等待确认“waiting”，被拒绝“rejected”， 过期“expired”",
    )
    kf_open_id: Optional[str] = Field(None, alias="kf_openid", description="客服openid")


class GetKfListKfOnlineList(BaseResponse):
    kf_account: Optional[str] = Field(None, description="客服账号")
    kf_head_img_url: Optional[str] = Field(
        None, alias="kf_headimgurl", description="客服头像链接"
    )
    kf_id: Optional[str] = Field(None, description="客服编号")
    kf_nick: Optional[str] = Field(None, description="客服昵称")
    kf_wx: Optional[str] = Field(None, description="客服绑定的微信号")
    kf_open_id: Optional[str] = Field(
        None, alias="kf_openid", description="客服的 OpenID"
    )
    status: Optional[int] = Field(None, description="客服在线状态")
    accepted_case: Optional[int] = Field(None, ge=0, description="已接入的会话数")


class GetKfListResponse(BaseResponse):
    kf_list: Optional[list[GetKfListKfList]] = Field(None, description="客服列表")
    kf_online_list: Optional[list[GetKfListKfOnlineList]] = Field(
        None, description="在线客服列表"
    )


class GetOnlineKfListKfOnlineList(BaseResponse):
    kf_account: Optional[str] = Field(
        None, description="完整客服账号，格式为：账号前缀@公众号微信号"
    )
    status: Optional[int] = Field(
        None, description="客服在线状态，目前为：0-不在线，1-web 在线"
    )
    kf_id: Optional[Union[int, str]] = Field(None, description="客服编号")
    accepted_case: Optional[JSONNumber] = Field(
        None, description="客服当前正在接待的会话数"
    )
    kf_open_id: Optional[str] = Field(None, alias="kf_openid", description="客服openid")


class GetOnlineKfListResponse(BaseResponse):
    kf_online_list: Optional[list[GetOnlineKfListKfOnlineList]] = Field(
        None, description="在线客服列表"
    )


class AddKfAccountRequest(BaseRequest):
    kf_account: str = Field(
        pattern=r"^[A-Za-z0-9_]{1,10}@[^@]{1,30}$",
        description="完整客服账号，格式为：账号前缀@公众号微信号，账号前缀最多10个字符，必须是英文、数字字符或者下划线，后缀为公众号微信号，长度不超过30个字符。",
    )
    nickname: str = Field(max_length=16, description="客服昵称，最长16个字。")
    business_id: Optional[str] = Field(
        None,
        description="客服子商户的business_id，对于普通账号客服不需要填business_id。",
    )


class DelKfAccountRequest(BaseRequest):
    kf_account: str = Field(description="完整客服帐号，格式为：帐号前缀@公众号微信号。")
    business_id: Optional[str] = Field(
        None,
        description="客服子商户的business_id，对于普通账号客服不需要填business_id。",
    )


class InviteKfWorkerRequest(BaseRequest):
    kf_account: str = Field(description="完整客服帐号，格式为：帐号前缀@公众号微信号。")
    invite_wx: str = Field(description="接收绑定邀请的客服微信号。")


class UpdateKfAccountRequest(BaseRequest):
    kf_account: str = Field(
        pattern=r"^[A-Za-z0-9_]{1,10}@[^@]{1,30}$",
        description="完整客服账号，格式为：账号前缀@公众号微信号，账号前缀最多10个字符，必须是英文、数字字符或者下划线，后缀为公众号微信号，长度不超过30个字符。",
    )
    nickname: str = Field(max_length=16, description="客服昵称，最长16个字。")
