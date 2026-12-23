"""小程序直播间管理的数据模型."""

from typing import Annotated, List, Optional

from pydantic import Field, model_validator, with_config
from typing_extensions import TypedDict

from ....core.models import (
    REQUEST_FIELDS_CONFIG,
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
    check_timestamp_span,
    text_width,
)
from ....core.models import StatusResponse as StatusResponse


class UsersFields(RequestFields, total=False):
    """用户数组条目.

    Attributes:
        username: 用户微信号。
        nickname: 用户昵称。
    """

    username: Optional[str]
    nickname: Optional[str]


GoodsFields = TypedDict(
    "GoodsFields",
    {
        "goodsId": Optional[JSONNumber],
    },
    total=False,
)
with_config(REQUEST_FIELDS_CONFIG)(GoodsFields)


class LiveRoomParams(BaseRequest):
    """查询直播间小助手的查询参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
    """

    room_id: int = Field(alias="roomId", description="房间ID")


class GetSharedCodeParams(BaseRequest):
    """获取直播间分享二维码的查询参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        params: 自定义参数。
    """

    room_id: int = Field(alias="roomId", description="房间ID")
    params: Optional[str] = Field(None, description="自定义参数")


class CreateRoomResponse(BaseResponse):
    """创建直播间的响应数据.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        qr_code_url: 小程序直播小程序码。协议字段为 qrcode_url。
    """

    room_id: Optional[JSONNumber] = Field(None, alias="roomId", description="房间ID")
    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="小程序直播小程序码"
    )


class DownloadGoodsVideoResponse(BaseResponse):
    """下载商品讲解视频的响应数据.

    Attributes:
        url: 讲解链接。
    """

    url: Optional[str] = Field(None, description="讲解链接")


class GetAssistantListList(BaseResponse):
    """小助手条目.

    Attributes:
        timestamp: 修改时间。
        head_img: 头像。协议字段为 headimg。
        nickname: 昵称。
        alias: 微信号。
        open_id: 用户在当前应用的 OpenID。协议字段为 openid。
    """

    timestamp: Optional[int] = Field(None, description="修改时间")
    head_img: Optional[str] = Field(None, alias="headimg", description="头像")
    nickname: Optional[str] = Field(None, description="昵称")
    alias: Optional[str] = Field(None, description="微信号")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户在当前应用的 OpenID"
    )


class GetAssistantListResponse(BaseResponse):
    """查询直播间小助手的响应数据.

    Attributes:
        list: 小助手列表。
        count: 小助手个数。
        max_count: 小助手最大个数。协议字段为 maxCount。
    """

    list: Optional[List[GetAssistantListList]] = Field(None, description="小助手列表")
    count: Optional[int] = Field(None, description="小助手个数")
    max_count: Optional[int] = Field(
        None, alias="maxCount", description="小助手最大个数"
    )


class GetDefaultGoodsKeyResponse(BaseResponse):
    """直播挂件获取全局KEY的响应数据.

    Attributes:
        vendor_goods_key: 全局KEY。协议字段为 vendorGoodsKey。
    """

    vendor_goods_key: Optional[list[JSONValue]] = Field(
        None, alias="vendorGoodsKey", description="全局KEY"
    )


class GetLiveInfoRoomInfoGoods(BaseResponse):
    """商品条目.

    Attributes:
        name: 商品名称。
        cover_img: 商品封面图链接。
        url: 商品小程序路径。
        price: 商品价格（分）。
        price2: 商品价格，使用方式看price_type。
        price_type: 价格类型，1：一口价（只需要传入price，price2不传） 2：价格区间（price字段为左边界，price2字段为右边界，price和price2必传） 3：显示折扣价（price字段为原价，price2字段为现价， price和price2必传）。
        goods_id: 商品id。
        third_party_app_id: 第三方商品appid ,当前小程序商品则为空。协议字段为 third_party_appid。
    """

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
    third_party_app_id: Optional[str] = Field(
        None,
        alias="third_party_appid",
        description="第三方商品appid ,当前小程序商品则为空",
    )


class GetLiveInfoRoomInfo(BaseResponse):
    """直播间基本信息及关联商品.

    Attributes:
        name: 直播间名称。
        cover_img: 直播间背景图链接。
        start_time: 直播间开始时间，列表按照start_time降序排列。
        end_time: 直播计划结束时间。
        anchor_name: 主播名。
        room_id: 直播间ID。协议字段为 roomid。
        goods: 商品。
        live_status: 直播间状态。101：直播中，102：未开始，103已结束，104禁播，105：暂停，106：异常，107：已过期。
        share_img: 直播间分享图链接。
        live_type: 直播类型，1 推流 0 手机直播。
        close_like: 是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。
        close_goods: 是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。
        close_comment: 是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。
        close_kf: 是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。
        close_replay: 是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。
        is_feeds_public: 是否开启官方收录，1 开启，0 关闭。
        creater_open_id: 创建者openid。协议字段为 creater_openid。
        feeds_img: 官方收录封面。
    """

    name: Optional[str] = Field(None, description="直播间名称")
    cover_img: Optional[str] = Field(None, description="直播间背景图链接")
    start_time: Optional[int] = Field(
        None, description="直播间开始时间，列表按照start_time降序排列"
    )
    end_time: Optional[int] = Field(None, description="直播计划结束时间")
    anchor_name: Optional[str] = Field(None, description="主播名")
    room_id: Optional[JSONNumber] = Field(None, alias="roomid", description="直播间ID")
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
    creater_open_id: Optional[str] = Field(
        None, alias="creater_openid", description="创建者openid"
    )
    feeds_img: Optional[str] = Field(None, description="官方收录封面")


class GetLiveInfoLiveReplay(BaseResponse):
    """查询直播回放时返回的视频记录.

    Attributes:
        create_time: 回放视频创建时间。
        expire_time: 回放视频url过期时间。
        media_url: 回放视频链接。
    """

    create_time: Optional[str] = Field(None, description="回放视频创建时间")
    expire_time: Optional[str] = Field(None, description="回放视频url过期时间")
    media_url: Optional[str] = Field(None, description="回放视频链接")


class GetLiveInfoResponse(BaseResponse):
    """获取直播间列表和回放的响应数据.

    Attributes:
        room_info: 直播间列表，查询回放时不返回。
        total: 拉取房间总数。
        live_replay: 仅在 action 为 get_replay 时返回的回放列表。
    """

    room_info: Optional[list[GetLiveInfoRoomInfo]] = Field(
        None, description='action="get_replay"不返回'
    )
    total: Optional[int] = Field(None, description="拉取房间总数")
    live_replay: Optional[list[GetLiveInfoLiveReplay]] = Field(
        None, description='action="get_replay"才返回'
    )


class GetPushUrlResponse(BaseResponse):
    """获取直播间推流地址的响应数据.

    Attributes:
        push_addr: 推流地址。协议字段为 pushAddr。
    """

    push_addr: Optional[str] = Field(None, alias="pushAddr", description="推流地址")


class GetShaRedCodeResponse(BaseResponse):
    """获取直播间分享二维码的响应数据.

    Attributes:
        cdn_url: 分享二维码cdn url。协议字段为 cdnUrl。
        page_path: 分享路径。协议字段为 pagePath。
        poster_url: 分享海报 url。协议字段为 posterUrl。
    """

    cdn_url: Optional[str] = Field(
        None, alias="cdnUrl", description="分享二维码cdn url"
    )
    page_path: Optional[str] = Field(None, alias="pagePath", description="分享路径")
    poster_url: Optional[str] = Field(
        None, alias="posterUrl", description="分享海报 url"
    )


class GetSubAnchorResponse(BaseResponse):
    """获取主播副号的响应数据.

    Attributes:
        username: 主播微信号。
    """

    username: Optional[str] = Field(None, description="主播微信号")


class AddSubAnchorRequest(BaseRequest):
    """添加主播副号的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        username: 用户微信号。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    username: str = Field(description="用户微信号。")


class AddVeAssistantRequest(BaseRequest):
    """添加管理直播间小助手的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        users: 用户数组。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    users: List[RequestObject[UsersFields]] = Field(description="用户数组。")


class CreateRoomRequest(BaseRequest):
    """创建直播间的请求参数.

    Attributes:
        name: 直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。
        cover_img: 背景图，填入mediaID（mediaID获取后，三天内有效）。协议字段为 coverImg。
        start_time: 直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。协议字段为 startTime。
        end_time: 直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。协议字段为 endTime。
        anchor_name: 主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。协议字段为 anchorName。
        anchor_wechat: 主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。协议字段为 anchorWechat。
        sub_anchor_wechat: 主播副号微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。协议字段为 subAnchorWechat。
        creater_wechat: 创建者微信号，不传入则此直播间所有成员可见。协议字段为 createrWechat。
        share_img: 分享图，填入mediaID（mediaID获取后，三天内有效）。协议字段为 shareImg。
        feeds_img: 购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。协议字段为 feedsImg。
        is_feeds_public: 是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。协议字段为 isFeedsPublic。
        type: 直播间类型 【1: 推流，0：手机直播】。
        close_like: 是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。协议字段为 closeLike。
        close_goods: 是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。协议字段为 closeGoods。
        close_comment: 是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。协议字段为 closeComment。
        close_replay: 是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。协议字段为 closeReplay。
        close_share: 是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。协议字段为 closeShare。
        close_kf: 是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。协议字段为 closeKf。
    """

    name: Annotated[str, text_width(6, 34)] = Field(
        description="直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。"
    )
    cover_img: str = Field(
        alias="coverImg",
        description="背景图，填入mediaID（mediaID获取后，三天内有效）。",
    )
    start_time: int = Field(
        alias="startTime",
        description="直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。",
    )
    end_time: int = Field(
        alias="endTime",
        description="直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。",
    )
    anchor_name: Annotated[str, text_width(4, 30)] = Field(
        alias="anchorName",
        description="主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。",
    )
    anchor_wechat: str = Field(
        alias="anchorWechat",
        description="主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。",
    )
    sub_anchor_wechat: Optional[str] = Field(
        None,
        alias="subAnchorWechat",
        description="主播副号微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。",
    )
    creater_wechat: Optional[str] = Field(
        None,
        alias="createrWechat",
        description="创建者微信号，不传入则此直播间所有成员可见。",
    )
    share_img: str = Field(
        alias="shareImg",
        description="分享图，填入mediaID（mediaID获取后，三天内有效）。",
    )
    feeds_img: str = Field(
        alias="feedsImg",
        description="购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。",
    )
    is_feeds_public: Optional[int] = Field(
        1,
        alias="isFeedsPublic",
        description="是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。",
    )
    type: int = Field(description="直播间类型 【1: 推流，0：手机直播】。")
    close_like: int = Field(
        alias="closeLike",
        description="是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。",
    )
    close_goods: int = Field(
        alias="closeGoods",
        description="是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。",
    )
    close_comment: int = Field(
        alias="closeComment",
        description="是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。",
    )
    close_replay: Optional[int] = Field(
        1,
        alias="closeReplay",
        description="是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。",
    )
    close_share: Optional[int] = Field(
        0,
        alias="closeShare",
        description="是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。",
    )
    close_kf: Optional[int] = Field(
        1,
        alias="closeKf",
        description="是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。",
    )

    @model_validator(mode="after")
    def check_time_range(self):
        """检查起止时间和允许的区间长度.

        Returns:
            通过校验的 CreateRoomRequest 实例。
        """
        check_timestamp_span(self.start_time, self.end_time, 24 * 3600, minimum=30 * 60)
        return self


class DeleteDoodsRequest(BaseRequest):
    """删除直播间商品的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        goods_id: 商品ID。协议字段为 goodsId。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    goods_id: int = Field(alias="goodsId", description="商品ID。")


class DeleteRoomRequest(BaseRequest):
    """删除直播间的请求参数.

    Attributes:
        id: 房间ID。
    """

    id: int = Field(description="房间ID。")


class DeleteSubAnchorRequest(BaseRequest):
    """删除主播副号的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")


class DownloadGoodsVideoRequest(BaseRequest):
    """下载商品讲解视频的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        goods_id: 商品ID。协议字段为 goodsId。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    goods_id: int = Field(alias="goodsId", description="商品ID。")


class EditRoomRequest(BaseRequest):
    """编辑直播间的请求参数.

    Attributes:
        id: 直播间id。
        name: 直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。
        cover_img: 背景图，填入mediaID（mediaID获取后，三天内有效）。协议字段为 coverImg。
        start_time: 直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。协议字段为 startTime。
        end_time: 直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。协议字段为 endTime。
        anchor_name: 主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。协议字段为 anchorName。
        anchor_wechat: 主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。协议字段为 anchorWechat。
        share_img: 分享图，填入mediaID（mediaID获取后，三天内有效）。协议字段为 shareImg。
        feeds_img: 购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。协议字段为 feedsImg。
        is_feeds_public: 是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。协议字段为 isFeedsPublic。
        close_like: 是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。协议字段为 closeLike。
        close_goods: 是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。协议字段为 closeGoods。
        close_comment: 是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。协议字段为 closeComment。
        close_replay: 是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。协议字段为 closeReplay。
        close_share: 是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。协议字段为 closeShare。
        close_kf: 是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。协议字段为 closeKf。
    """

    id: int = Field(description="直播间id。")
    name: Annotated[str, text_width(6, 34)] = Field(
        description="直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。"
    )
    cover_img: str = Field(
        alias="coverImg",
        description="背景图，填入mediaID（mediaID获取后，三天内有效）。",
    )
    start_time: int = Field(
        alias="startTime",
        description="直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。",
    )
    end_time: int = Field(
        alias="endTime",
        description="直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。",
    )
    anchor_name: Annotated[str, text_width(4, 30)] = Field(
        alias="anchorName",
        description="主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。",
    )
    anchor_wechat: str = Field(
        alias="anchorWechat",
        description="主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。",
    )
    share_img: str = Field(
        alias="shareImg",
        description="分享图，填入mediaID（mediaID获取后，三天内有效）。",
    )
    feeds_img: str = Field(
        alias="feedsImg",
        description="购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。",
    )
    is_feeds_public: Optional[int] = Field(
        1,
        alias="isFeedsPublic",
        description="是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。",
    )
    close_like: int = Field(
        alias="closeLike",
        description="是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。",
    )
    close_goods: int = Field(
        alias="closeGoods",
        description="是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。",
    )
    close_comment: int = Field(
        alias="closeComment",
        description="是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。",
    )
    close_replay: Optional[int] = Field(
        1,
        alias="closeReplay",
        description="是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。",
    )
    close_share: Optional[int] = Field(
        0,
        alias="closeShare",
        description="是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。",
    )
    close_kf: Optional[int] = Field(
        1,
        alias="closeKf",
        description="是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。",
    )

    @model_validator(mode="after")
    def check_time_range(self):
        """检查起止时间和允许的区间长度.

        Returns:
            通过校验的 EditRoomRequest 实例。
        """
        check_timestamp_span(self.start_time, self.end_time, 24 * 3600, minimum=30 * 60)
        return self


class GetLiveInfoRequest(BaseRequest):
    """获取直播间列表和回放的请求参数.

    Attributes:
        start: 起始拉取视频，0表示从第一个视频片段开始拉取。
        limit: 每次拉取的数量，建议100以内。
        action: 只能填"get_replay"，表示获取回放。
        room_id: 当action有值时该字段必填，直播间ID。
    """

    start: int = Field(description="起始拉取视频，0表示从第一个视频片段开始拉取。")
    limit: int = Field(description="每次拉取的数量，建议100以内。")
    action: Optional[str] = Field(
        None, description='只能填"get_replay"，表示获取回放。'
    )
    room_id: Optional[int] = Field(
        None, description="当action有值时该字段必填，直播间ID。"
    )


class ImportGoodsRequest(BaseRequest):
    """导入商品的请求参数.

    Attributes:
        ids: 数组列表，可传入多个，里面填写 商品 ID。
        room_id: 房间ID。协议字段为 roomId。
    """

    ids: List[int] = Field(description="数组列表，可传入多个，里面填写 商品 ID。")
    room_id: int = Field(alias="roomId", description="房间ID。")


class ModifyAssistantRequest(BaseRequest):
    """修改直播间小助手的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        username: 用户微信号。
        nickname: 用户微信昵称。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    username: str = Field(description="用户微信号。")
    nickname: str = Field(description="用户微信昵称。")


class ModifySubAnchorRequest(BaseRequest):
    """修改主播副号的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        username: 微信号。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    username: str = Field(description="微信号。")


class PushGoodsRequest(BaseRequest):
    """推送商品的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        goods_id: 商品ID。协议字段为 goodsId。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    goods_id: int = Field(alias="goodsId", description="商品ID。")


class RemoveAssistantRequest(BaseRequest):
    """删除直播间小助手的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        username: 用户微信号。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    username: str = Field(description="用户微信号。")


class SaleGoodsRequest(BaseRequest):
    """上下架商品的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        goods_id: 商品ID。协议字段为 goodsId。
        on_sale: 上下架 【0：下架，1：上架】。协议字段为 onSale。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    goods_id: int = Field(alias="goodsId", description="商品ID。")
    on_sale: int = Field(alias="onSale", description="上下架 【0：下架，1：上架】。")


class SetDefaultGoodsKeyRequest(BaseRequest):
    """直播挂件设置全局KEY的请求参数.

    Attributes:
        goods_key: 商品KEY。协议字段为 goodsKey。
    """

    goods_key: List[JSONValue] = Field(alias="goodsKey", description="商品KEY。")


class SortGoodsRequest(BaseRequest):
    """直播间商品排序的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        goods: 商品ID列表。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    goods: List[RequestObject[GoodsFields]] = Field(description="商品ID列表。")


class UpdateCommentRequest(BaseRequest):
    """设置直播间的禁言状态的请求参数.

    Attributes:
        id: 房间ID。
        ban_comment: 1-禁言，0-取消禁言。协议字段为 banComment。
        room_id: 直播间 ID。协议字段为 roomId。
    """

    id: Optional[int] = Field(None, description="房间ID。")
    ban_comment: int = Field(alias="banComment", description="1-禁言，0-取消禁言。")
    room_id: Optional[int] = Field(None, alias="roomId", description="直播间 ID。")


class UpdateFeedPublicRequest(BaseRequest):
    """设置直播间是否允许官方收录的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        is_feeds_public: 是否开启官方收录 【1: 开启，0：关闭】。协议字段为 isFeedsPublic。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    is_feeds_public: int = Field(
        alias="isFeedsPublic", description="是否开启官方收录 【1: 开启，0：关闭】。"
    )


class UpdateKFRequest(BaseRequest):
    """客服功能管理的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        close_kf: 是否关闭客服 【0：开启，1：关闭】。协议字段为 closeKf。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    close_kf: int = Field(
        alias="closeKf", description="是否关闭客服 【0：开启，1：关闭】。"
    )


class UpdateReplayRequest(BaseRequest):
    """回放功能管理的请求参数.

    Attributes:
        room_id: 房间ID。协议字段为 roomId。
        close_replay: 是否关闭回放 【0：开启，1：关闭】。协议字段为 closeReplay。
    """

    room_id: int = Field(alias="roomId", description="房间ID。")
    close_replay: int = Field(
        alias="closeReplay", description="是否关闭回放 【0：开启，1：关闭】。"
    )
