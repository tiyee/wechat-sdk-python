from typing import Annotated, List, Optional

from pydantic import Field, model_validator

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
    check_timestamp_span,
    text_width,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class LiveRoomParams(BaseRequest):
    roomId: int = Field(description="房间ID")


class GetSharedCodeParams(BaseRequest):
    roomId: int = Field(description="房间ID")
    params: Optional[str] = Field(None, description="自定义参数")


class CreateRoomResponse(BaseResponse):
    roomId: Optional[JSONNumber] = Field(None, description="房间ID")
    qrcode_url: Optional[str] = Field(None, description="小程序直播小程序码")


class DownLoadGoodsVideoResponse(BaseResponse):
    url: Optional[str] = Field(None, description="讲解链接")


class GetAssistantListList(BaseResponse):
    timestamp: Optional[int] = Field(None, description="修改时间")
    headimg: Optional[str] = Field(None, description="头像")
    nickname: Optional[str] = Field(None, description="昵称")
    alias: Optional[str] = Field(None, description="微信号")
    openid: Optional[str] = Field(None, description="用户在当前应用的 OpenID")


class GetAssistantListResponse(BaseResponse):
    list: Optional[List[GetAssistantListList]] = Field(None, description="小助手列表")
    count: Optional[int] = Field(None, description="小助手个数")
    maxCount: Optional[int] = Field(None, description="小助手最大个数")


class GetDefaultGoodsKeyResponse(BaseResponse):
    vendorGoodsKey: Optional[list[JSONValue]] = Field(None, description="全局KEY")


class GetLiveInfoRoomInfoGoods(BaseResponse):
    name: Optional[str] = Field(None, description="商品名称")
    cover_img: Optional[str] = Field(None, description="商品封面图链接")
    url: Optional[str] = Field(None, description="商品小程序路径")
    price: Optional[int] = Field(None, description="商品价格（分）")
    price2: Optional[JSONNumber] = Field(
        None, description="商品价格，使用方式看price_type"
    )
    price_type: Optional[int] = Field(
        None,
        description="价格类型，1：一口价（只需要传入price，price2不传） 2：价格区间（price字段为左边界，price2字段为右边界，price和price2必传） 3：显示折扣价（price字段为原价，price2字段为现价， price和price2必传）",
    )
    goods_id: Optional[int] = Field(None, description="商品id")
    third_party_appid: Optional[str] = Field(
        None, description="第三方商品appid ,当前小程序商品则为空"
    )


class GetLiveInfoRoomInfo(BaseResponse):
    name: Optional[str] = Field(None, description="直播间名称")
    cover_img: Optional[str] = Field(None, description="直播间背景图链接")
    start_time: Optional[int] = Field(
        None, description="直播间开始时间，列表按照start_time降序排列"
    )
    end_time: Optional[int] = Field(None, description="直播计划结束时间")
    anchor_name: Optional[str] = Field(None, description="主播名")
    roomid: Optional[JSONNumber] = Field(None, description="直播间ID")
    goods: Optional[list[GetLiveInfoRoomInfoGoods]] = Field(None, description="商品")
    live_status: Optional[int] = Field(
        None,
        description="直播间状态。101：直播中，102：未开始，103已结束，104禁播，105：暂停，106：异常，107：已过期",
    )
    share_img: Optional[str] = Field(None, description="直播间分享图链接")
    live_type: Optional[int] = Field(None, description="直播类型，1 推流 0 手机直播")
    close_like: Optional[JSONNumber] = Field(
        None,
        description="是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）",
    )
    close_goods: Optional[JSONNumber] = Field(
        None,
        description="是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）",
    )
    close_comment: Optional[JSONNumber] = Field(
        None,
        description="是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）",
    )
    close_kf: Optional[JSONNumber] = Field(
        None,
        description="是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）",
    )
    close_replay: Optional[JSONNumber] = Field(
        None,
        description="是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）",
    )
    is_feeds_public: Optional[JSONNumber] = Field(
        None, description="是否开启官方收录，1 开启，0 关闭"
    )
    creater_openid: Optional[str] = Field(None, description="创建者openid")
    feeds_img: Optional[str] = Field(None, description="官方收录封面")


class GetLiveInfoLiveReplay(BaseResponse):
    create_time: Optional[str] = Field(None, description="回放视频创建时间")
    expire_time: Optional[str] = Field(None, description="回放视频url过期时间")
    media_url: Optional[str] = Field(None, description="回放视频链接")


class GetLiveInfoResponse(BaseResponse):
    room_info: Optional[list[GetLiveInfoRoomInfo]] = Field(
        None, description='action="get_replay"不返回'
    )
    total: Optional[int] = Field(None, description="拉取房间总数")
    live_replay: Optional[list[GetLiveInfoLiveReplay]] = Field(
        None, description='action="get_replay"才返回'
    )


class GetPushUrlResponse(BaseResponse):
    pushAddr: Optional[str] = Field(None, description="推流地址")


class GetShaRedCodeResponse(BaseResponse):
    cdnUrl: Optional[str] = Field(None, description="分享二维码cdn url")
    pagePath: Optional[str] = Field(None, description="分享路径")
    posterUrl: Optional[str] = Field(None, description="分享海报 url")


class GetSubAnchorResponse(BaseResponse):
    username: Optional[str] = Field(None, description="主播微信号")


class AddSubAnchorRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    username: str = Field(description="用户微信号。")


class AddveAssistantRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    users: List[JSONObject] = Field(description="用户数组。")


class CreateRoomRequest(BaseRequest):
    name: Annotated[str, text_width(6, 34)] = Field(
        description="直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。"
    )
    coverImg: str = Field(
        description="背景图，填入mediaID（mediaID获取后，三天内有效）。"
    )
    startTime: int = Field(
        description="直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。"
    )
    endTime: int = Field(
        description="直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。"
    )
    anchorName: Annotated[str, text_width(4, 30)] = Field(
        description="主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。"
    )
    anchorWechat: str = Field(
        description="主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。"
    )
    subAnchorWechat: Optional[str] = Field(
        None,
        description="主播副号微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。",
    )
    createrWechat: Optional[str] = Field(
        None, description="创建者微信号，不传入则此直播间所有成员可见。"
    )
    shareImg: str = Field(
        description="分享图，填入mediaID（mediaID获取后，三天内有效）。"
    )
    feedsImg: str = Field(
        description="购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。"
    )
    isFeedsPublic: Optional[int] = Field(
        1, description="是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。"
    )
    type: int = Field(description="直播间类型 【1: 推流，0：手机直播】。")
    closeLike: int = Field(
        description="是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。"
    )
    closeGoods: int = Field(
        description="是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。"
    )
    closeComment: int = Field(
        description="是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。"
    )
    closeReplay: Optional[int] = Field(
        1,
        description="是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。",
    )
    closeShare: Optional[int] = Field(
        0,
        description="是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。",
    )
    closeKf: Optional[int] = Field(
        1,
        description="是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。",
    )

    @model_validator(mode="after")
    def check_time_range(self):
        check_timestamp_span(self.startTime, self.endTime, 24 * 3600, minimum=30 * 60)
        return self


class DeleteDoodsRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    goodsId: int = Field(description="商品ID。")


class DeleteRoomRequest(BaseRequest):
    id: int = Field(description="房间ID。")


class DeleteSubAnchorRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")


class DownloadGoodsVideoRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    goodsId: int = Field(description="商品ID。")


class EditRoomRequest(BaseRequest):
    id: int = Field(description="直播间id。")
    name: Annotated[str, text_width(6, 34)] = Field(
        description="直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。"
    )
    coverImg: str = Field(
        description="背景图，填入mediaID（mediaID获取后，三天内有效）。"
    )
    startTime: int = Field(
        description="直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。"
    )
    endTime: int = Field(
        description="直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。"
    )
    anchorName: Annotated[str, text_width(4, 30)] = Field(
        description="主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。"
    )
    anchorWechat: str = Field(
        description="主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。"
    )
    shareImg: str = Field(
        description="分享图，填入mediaID（mediaID获取后，三天内有效）。"
    )
    feedsImg: str = Field(
        description="购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。"
    )
    isFeedsPublic: Optional[int] = Field(
        1, description="是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。"
    )
    closeLike: int = Field(
        description="是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。"
    )
    closeGoods: int = Field(
        description="是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。"
    )
    closeComment: int = Field(
        description="是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。"
    )
    closeReplay: Optional[int] = Field(
        1,
        description="是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。",
    )
    closeShare: Optional[int] = Field(
        0,
        description="是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。",
    )
    closeKf: Optional[int] = Field(
        1,
        description="是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。",
    )

    @model_validator(mode="after")
    def check_time_range(self):
        check_timestamp_span(self.startTime, self.endTime, 24 * 3600, minimum=30 * 60)
        return self


class GetLiveInfoRequest(BaseRequest):
    start: int = Field(description="起始拉取视频，0表示从第一个视频片段开始拉取。")
    limit: int = Field(description="每次拉取的数量，建议100以内。")
    action: Optional[str] = Field(
        None, description='只能填"get_replay"，表示获取回放。'
    )
    room_id: Optional[int] = Field(
        None, description="当action有值时该字段必填，直播间ID。"
    )


class ImportGoodsRequest(BaseRequest):
    ids: List[int] = Field(description="数组列表，可传入多个，里面填写 商品 ID。")
    roomId: int = Field(description="房间ID。")


class ModifyAssistantRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    username: str = Field(description="用户微信号。")
    nickname: str = Field(description="用户微信昵称。")


class ModifySubAnchorRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    username: str = Field(description="微信号。")


class PushGoodsRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    goodsId: int = Field(description="商品ID。")


class RemoveAssistantRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    username: str = Field(description="用户微信号。")


class SaleGoodsRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    goodsId: int = Field(description="商品ID。")
    onSale: int = Field(description="上下架 【0：下架，1：上架】。")


class SetdefaultGoodskeyRequest(BaseRequest):
    goodsKey: List[JSONValue] = Field(description="商品KEY。")


class SortGoodsRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    goods: List[JSONObject] = Field(description="商品ID列表。")


class UpdateCommentRequest(BaseRequest):
    id: Optional[int] = Field(None, description="房间ID。")
    banComment: int = Field(description="1-禁言，0-取消禁言。")
    roomId: Optional[int] = Field(None, description="直播间 ID。")


class UpdateFeedPublicRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    isFeedsPublic: int = Field(description="是否开启官方收录 【1: 开启，0：关闭】。")


class UpdateKFRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    closeKf: int = Field(description="是否关闭客服 【0：开启，1：关闭】。")


class UpdateReplayRequest(BaseRequest):
    roomId: int = Field(description="房间ID。")
    closeReplay: int = Field(description="是否关闭回放 【0：开启，1：关闭】。")
