"""小程序直播订阅管理的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONValue
from ....core.models import StatusResponse as StatusResponse


class GetFollowersResponse(BaseResponse):
    """获取长期订阅用户的响应数据.

    Attributes:
        followers: 长期订阅用户列表。
        open_id: 长期订阅用户OpenId。协议字段为 openid。
        subscribe_time: 长期订阅用户订阅时间。
        room_id: 用户订阅时所处房间。
        room_status: 用户订阅时房间状态。
        page_break: 翻页标记，获取下一页时带上该值。
    """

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
    """发送直播开始事件的响应数据.

    Attributes:
        message_id: 此次群发消息的标识ID，用于对应【长期订阅群发结果回调】的message_id。
    """

    message_id: Optional[str] = Field(
        None,
        description="此次群发消息的标识ID，用于对应【长期订阅群发结果回调】的message_id",
    )


class GetFollowersRequest(BaseRequest):
    """获取长期订阅用户的请求参数.

    Attributes:
        limit: 获取长期订阅用户的个数限制，默认200，最大2000。
        page_break: 翻页标记，获取第一页时不带，第二页开始需带上上一页返回结果中的page_break。
    """

    limit: Optional[int] = Field(
        200, le=2000, description="获取长期订阅用户的个数限制，默认200，最大2000。"
    )
    page_break: Optional[int] = Field(
        None,
        description="翻页标记，获取第一页时不带，第二页开始需带上上一页返回结果中的page_break。",
    )


class PushMessageRequest(BaseRequest):
    """发送直播开始事件的请求参数.

    Attributes:
        room_id: 直播开始事件的房间ID。
        user_open_id: 接收该群发开播事件的订阅用户OpenId列表。协议字段为 user_openid。
    """

    room_id: int = Field(description="直播开始事件的房间ID。")
    user_open_id: List[JSONValue] = Field(
        alias="user_openid", description="接收该群发开播事件的订阅用户OpenId列表。"
    )
