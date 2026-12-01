from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetFollowersResponse(BaseResponse):
    followers: Optional[list[JSONValue]] = Field(None, description="长期订阅用户列表")
    open_id: Optional[list[JSONValue]] = Field(
        None, alias="openid", description="长期订阅用户OpenId"
    )
    subscribe_time: Optional[int] = Field(None, description="长期订阅用户订阅时间")
    room_id: Optional[int] = Field(None, description="用户订阅时所处房间")
    room_status: Optional[int] = Field(None, description="用户订阅时房间状态")
    page_break: Optional[int] = Field(
        None, description="翻页标记，获取下一页时带上该值"
    )


class PushMessageResponse(BaseResponse):
    message_id: Optional[str] = Field(
        None,
        description="此次群发消息的标识ID，用于对应【长期订阅群发结果回调】的message_id",
    )


class GetFollowersRequest(BaseRequest):
    limit: Optional[int] = Field(
        200, le=2000, description="获取长期订阅用户的个数限制，默认200，最大2000。"
    )
    page_break: Optional[int] = Field(
        None,
        description="翻页标记，获取第一页时不带，第二页开始需带上上一页返回结果中的page_break。",
    )


class PushMessageRequest(BaseRequest):
    room_id: int = Field(description="直播开始事件的房间ID。")
    user_open_id: List[JSONValue] = Field(
        alias="user_openid", description="接收该群发开播事件的订阅用户OpenId列表。"
    )
