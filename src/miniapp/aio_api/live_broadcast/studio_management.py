# Generated from src/miniapp/api/live_broadcast/studio_management.py by tools/generate_aio_api.py.
from typing import Any, List, Optional

from ....core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.live_broadcast.studio_management import (
    AddSubAnchorRequest,
    AddVeAssistantRequest,
    CreateRoomRequest,
    CreateRoomResponse,
    DeleteDoodsRequest,
    DeleteRoomRequest,
    DeleteSubAnchorRequest,
    DownloadGoodsVideoRequest,
    DownloadGoodsVideoResponse,
    EditRoomRequest,
    GetAssistantListResponse,
    GetDefaultGoodsKeyResponse,
    GetLiveInfoRequest,
    GetLiveInfoResponse,
    GetPushUrlResponse,
    GetSharedCodeParams,
    GetShaRedCodeResponse,
    GetSubAnchorResponse,
    ImportGoodsRequest,
    LiveRoomParams,
    ModifyAssistantRequest,
    ModifySubAnchorRequest,
    PushGoodsRequest,
    RemoveAssistantRequest,
    SaleGoodsRequest,
    SetDefaultGoodsKeyRequest,
    SortGoodsRequest,
    StatusResponse,
    UpdateCommentRequest,
    UpdateFeedPublicRequest,
    UpdateKFRequest,
    UpdateReplayRequest,
)
from .._base import MiniAppAPI


class StudioManagementAPI(MiniAppAPI):
    @renamed_keywords(roomId="room_id")
    @validate_request
    async def add_sub_anchor(self, room_id: int, username: str) -> StatusResponse:
        """接口英文名：addSubAnchor

        该接口用于添加主播副号。

        :param room_id: 房间ID。
        :type room_id: int
        :param username: 用户微信号。
        :type username: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_addsubanchor.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_addsubanchor.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/addsubanchor",
            json=AddSubAnchorRequest(roomId=room_id, username=username).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def add_ve_assistant(self, room_id: int, users: List[JSON]) -> StatusResponse:
        """接口英文名：addveAssistant

        该接口用于添加管理直播间小助手。

        :param room_id: 房间ID。
        :type room_id: int
        :param users: 用户数组。
            每个元素使用以下字段。

            - username（str，用户微信号）
            - nickname（str，用户昵称）

        :type users: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_addveassistant.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_addveassistant.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/addassistant",
            json=AddVeAssistantRequest(roomId=room_id, users=users).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(
        type="room_type",
        coverImg="cover_img",
        startTime="start_time",
        endTime="end_time",
        anchorName="anchor_name",
        anchorWechat="anchor_wechat",
        shareImg="share_img",
        feedsImg="feeds_img",
        closeLike="close_like",
        closeGoods="close_goods",
        closeComment="close_comment",
        subAnchorWechat="sub_anchor_wechat",
        createrWechat="creater_wechat",
        isFeedsPublic="is_feeds_public",
        closeReplay="close_replay",
        closeShare="close_share",
        closeKf="close_kf",
    )
    @validate_request
    async def create_room(
        self,
        name: str,
        cover_img: str,
        start_time: int,
        end_time: int,
        anchor_name: str,
        anchor_wechat: str,
        share_img: str,
        feeds_img: str,
        room_type: int,
        close_like: int,
        close_goods: int,
        close_comment: int,
        *,
        sub_anchor_wechat: Optional[str] = None,
        creater_wechat: Optional[str] = None,
        is_feeds_public: Optional[int] = 1,
        close_replay: Optional[int] = 1,
        close_share: Optional[int] = 0,
        close_kf: Optional[int] = 1,
    ) -> CreateRoomResponse:
        """接口英文名：createRoom

        该接口用于创建直播间。

        :param name: 直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。
        :type name: str
        :param cover_img: 背景图，填入mediaID（mediaID获取后，三天内有效）。
        :type cover_img: str
        :param start_time: 直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。
        :type start_time: int
        :param end_time: 直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。
        :type end_time: int
        :param anchor_name: 主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。
        :type anchor_name: str
        :param anchor_wechat: 主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。
        :type anchor_wechat: str
        :param share_img: 分享图，填入mediaID（mediaID获取后，三天内有效）。
        :type share_img: str
        :param feeds_img: 购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。
        :type feeds_img: str
        :param room_type: 直播间类型 【1: 推流，0：手机直播】。
        :type room_type: int
        :param close_like: 是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。
        :type close_like: int
        :param close_goods: 是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。
        :type close_goods: int
        :param close_comment: 是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。
        :type close_comment: int
        :param sub_anchor_wechat: 主播副号微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。
        :type sub_anchor_wechat: Optional[str]
        :param creater_wechat: 创建者微信号，不传入则此直播间所有成员可见。
        :type creater_wechat: Optional[str]
        :param is_feeds_public: 是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。
        :type is_feeds_public: Optional[int]
        :param close_replay: 是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。
        :type close_replay: Optional[int]
        :param close_share: 是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。
        :type close_share: Optional[int]
        :param close_kf: 是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。
        :type close_kf: Optional[int]
        :returns: CreateRoomResponse 对象，包含 room_id、qr_code_url。
        :rtype: CreateRoomResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_createroom.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_createroom.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/create",
            json=CreateRoomRequest(
                name=name,
                coverImg=cover_img,
                startTime=start_time,
                endTime=end_time,
                anchorName=anchor_name,
                anchorWechat=anchor_wechat,
                subAnchorWechat=sub_anchor_wechat,
                createrWechat=creater_wechat,
                shareImg=share_img,
                feedsImg=feeds_img,
                isFeedsPublic=is_feeds_public,
                type=room_type,
                closeLike=close_like,
                closeGoods=close_goods,
                closeComment=close_comment,
                closeReplay=close_replay,
                closeShare=close_share,
                closeKf=close_kf,
            ).to_payload(),
            result_processor=response_parser(CreateRoomResponse),
        )

    @renamed_keywords(roomId="room_id", goodsId="goods_id")
    @validate_request
    async def delete_doods(self, room_id: int, goods_id: int) -> StatusResponse:
        """接口英文名：deleteDoods

        该接口用于删除直播间商品。

        :param room_id: 房间ID。
        :type room_id: int
        :param goods_id: 商品ID。
        :type goods_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deletedoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deletedoods.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/deleteInRoom",
            json=DeleteDoodsRequest(roomId=room_id, goodsId=goods_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(id="room_id")
    @validate_request
    async def delete_room(self, room_id: int) -> StatusResponse:
        """接口英文名：deleteRoom

        该接口用于删除直播间。

        :param room_id: 房间ID。
        :type room_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deleteroom.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deleteroom.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/deleteroom",
            json=DeleteRoomRequest(id=room_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def delete_sub_anchor(self, room_id: int) -> StatusResponse:
        """接口英文名：deleteSubAnchor

        该接口用于删除主播副号。

        :param room_id: 房间ID。
        :type room_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deletesubanchor.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deletesubanchor.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/deletesubanchor",
            json=DeleteSubAnchorRequest(roomId=room_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id", goodsId="goods_id")
    @validate_request
    async def download_goods_video(
        self, room_id: int, goods_id: int
    ) -> DownloadGoodsVideoResponse:
        """接口英文名：downloadGoodsVideo

        该接口用于下载商品讲解视频。

        :param room_id: 房间ID。
        :type room_id: int
        :param goods_id: 商品ID。
        :type goods_id: int
        :returns: DownloadGoodsVideoResponse 对象中的 url 表示讲解链接。
        :rtype: DownloadGoodsVideoResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_downloadgoodsvideo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_downloadgoodsvideo.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/getVideo",
            json=DownloadGoodsVideoRequest(
                roomId=room_id, goodsId=goods_id
            ).to_payload(),
            result_processor=response_parser(DownloadGoodsVideoResponse),
        )

    @renamed_keywords(
        id="room_id",
        coverImg="cover_img",
        startTime="start_time",
        endTime="end_time",
        anchorName="anchor_name",
        anchorWechat="anchor_wechat",
        shareImg="share_img",
        feedsImg="feeds_img",
        closeLike="close_like",
        closeGoods="close_goods",
        closeComment="close_comment",
        isFeedsPublic="is_feeds_public",
        closeReplay="close_replay",
        closeShare="close_share",
        closeKf="close_kf",
    )
    @validate_request
    async def edit_room(
        self,
        room_id: int,
        name: str,
        cover_img: str,
        start_time: int,
        end_time: int,
        anchor_name: str,
        anchor_wechat: str,
        share_img: str,
        feeds_img: str,
        close_like: int,
        close_goods: int,
        close_comment: int,
        *,
        is_feeds_public: Optional[int] = 1,
        close_replay: Optional[int] = 1,
        close_share: Optional[int] = 0,
        close_kf: Optional[int] = 1,
    ) -> StatusResponse:
        """接口英文名：editRoom

        该接口用于编辑直播间。

        :param room_id: 直播间id。
        :type room_id: int
        :param name: 直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。
        :type name: str
        :param cover_img: 背景图，填入mediaID（mediaID获取后，三天内有效）。
        :type cover_img: str
        :param start_time: 直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。
        :type start_time: int
        :param end_time: 直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。
        :type end_time: int
        :param anchor_name: 主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。
        :type anchor_name: str
        :param anchor_wechat: 主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。
        :type anchor_wechat: str
        :param share_img: 分享图，填入mediaID（mediaID获取后，三天内有效）。
        :type share_img: str
        :param feeds_img: 购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。
        :type feeds_img: str
        :param close_like: 是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。
        :type close_like: int
        :param close_goods: 是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。
        :type close_goods: int
        :param close_comment: 是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。
        :type close_comment: int
        :param is_feeds_public: 是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。
        :type is_feeds_public: Optional[int]
        :param close_replay: 是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。
        :type close_replay: Optional[int]
        :param close_share: 是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。
        :type close_share: Optional[int]
        :param close_kf: 是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。
        :type close_kf: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_editroom.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_editroom.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/editroom",
            json=EditRoomRequest(
                id=room_id,
                name=name,
                coverImg=cover_img,
                startTime=start_time,
                endTime=end_time,
                anchorName=anchor_name,
                anchorWechat=anchor_wechat,
                shareImg=share_img,
                feedsImg=feeds_img,
                isFeedsPublic=is_feeds_public,
                closeLike=close_like,
                closeGoods=close_goods,
                closeComment=close_comment,
                closeReplay=close_replay,
                closeShare=close_share,
                closeKf=close_kf,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def get_assistant_list(self, room_id: int) -> GetAssistantListResponse:
        """接口英文名：getAssistantList

        该接口用于查询直播间小助手。

        :param room_id: 房间ID。
        :type room_id: int
        :returns: GetAssistantListResponse 对象，包含 list、count、max_count。
        :rtype: GetAssistantListResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getassistantlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getassistantlist.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/broadcast/room/getassistantlist",
            params=parse_query(LiveRoomParams, {"roomId": room_id}),
            result_processor=response_parser(GetAssistantListResponse),
        )

    @validate_request
    async def get_default_goods_key(self) -> GetDefaultGoodsKeyResponse:
        """接口英文名：getdefault_goodskey

        该接口用于直播挂件获取全局KEY。

        :returns: GetDefaultGoodsKeyResponse 对象中的 vendor_goods_key 表示全局KEY。
        :rtype: GetDefaultGoodsKeyResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getdefault_goodskey.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getdefault_goodskey.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/broadcast/goods/getkey",
            result_processor=response_parser(GetDefaultGoodsKeyResponse),
        )

    @validate_request
    async def get_live_info(
        self,
        start: int,
        limit: int,
        *,
        action: Optional[str] = None,
        room_id: Optional[int] = None,
    ) -> GetLiveInfoResponse:
        """接口英文名：getLiveInfo

        该接口用于获取直播间列表和回放。

        :param start: 起始拉取视频，0表示从第一个视频片段开始拉取。
        :type start: int
        :param limit: 每次拉取的数量，建议100以内。
        :type limit: int
        :param action: 只能填"get_replay"，表示获取回放。
        :type action: Optional[str]
        :param room_id: 当action有值时该字段必填，直播间ID。
        :type room_id: Optional[int]
        :returns: GetLiveInfoResponse 对象，包含 room_info、total、live_replay。
        :rtype: GetLiveInfoResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getliveinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getliveinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/getliveinfo",
            json=GetLiveInfoRequest(
                start=start, limit=limit, action=action, room_id=room_id
            ).to_payload(),
            result_processor=response_parser(GetLiveInfoResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def get_push_url(self, room_id: int) -> GetPushUrlResponse:
        """接口英文名：getPushUrl

        该接口用于获取直播间推流地址。

        :param room_id: 房间ID。
        :type room_id: int
        :returns: GetPushUrlResponse 对象中的 push_addr 表示推流地址。
        :rtype: GetPushUrlResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getpushurl.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getpushurl.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/broadcast/room/getpushurl",
            params=parse_query(LiveRoomParams, {"roomId": room_id}),
            result_processor=response_parser(GetPushUrlResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def get_shared_code(
        self,
        room_id: int,
        *,
        params: Optional[str] = None,
    ) -> GetShaRedCodeResponse:
        """接口英文名：getSharedCode

        该接口用于获取直播间分享二维码。

        :param room_id: 房间ID。
        :type room_id: int
        :param params: 自定义参数。
        :type params: Optional[str]
        :returns: GetShaRedCodeResponse 对象，包含 cdn_url、page_path、poster_url。
        :rtype: GetShaRedCodeResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getsharedcode.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getsharedcode.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/broadcast/room/getsharedcode",
            params=parse_query(
                GetSharedCodeParams, {"roomId": room_id, "params": params}
            ),
            result_processor=response_parser(GetShaRedCodeResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def get_sub_anchor(self, room_id: int) -> GetSubAnchorResponse:
        """接口英文名：getSubAnchor

        该接口用于获取主播副号。

        :param room_id: 房间ID。
        :type room_id: int
        :returns: GetSubAnchorResponse 对象中的 username 表示主播微信号。
        :rtype: GetSubAnchorResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getsubanchor.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getsubanchor.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/broadcast/room/getsubanchor",
            params=parse_query(LiveRoomParams, {"roomId": room_id}),
            result_processor=response_parser(GetSubAnchorResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def import_goods(self, ids: List[int], room_id: int) -> StatusResponse:
        """接口英文名：importGoods

        该接口用于导入商品。

        :param ids: 数组列表，可传入多个，里面填写 商品 ID。
        :type ids: List[int]
        :param room_id: 房间ID。
        :type room_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_importgoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_importgoods.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/addgoods",
            json=ImportGoodsRequest(ids=ids, roomId=room_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def modify_assistant(
        self, room_id: int, username: str, nickname: str
    ) -> StatusResponse:
        """接口英文名：modifyAssistant

        该接口用于修改直播间小助手。

        :param room_id: 房间ID。
        :type room_id: int
        :param username: 用户微信号。
        :type username: str
        :param nickname: 用户微信昵称。
        :type nickname: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_modifyassistant.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_modifyassistant.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/modifyassistant",
            json=ModifyAssistantRequest(
                roomId=room_id, username=username, nickname=nickname
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def modify_sub_anchor(self, room_id: int, username: str) -> StatusResponse:
        """接口英文名：modifySubAnchor

        该接口用于修改主播副号。

        :param room_id: 房间ID。
        :type room_id: int
        :param username: 微信号。
        :type username: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_modifysubanchor.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_modifysubanchor.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/modifysubanchor",
            json=ModifySubAnchorRequest(roomId=room_id, username=username).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id", goodsId="goods_id")
    @validate_request
    async def push_goods(self, room_id: int, goods_id: int) -> StatusResponse:
        """接口英文名：pushGoods

        该接口用于推送商品。

        :param room_id: 房间ID。
        :type room_id: int
        :param goods_id: 商品ID。
        :type goods_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_pushgoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_pushgoods.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/push",
            json=PushGoodsRequest(roomId=room_id, goodsId=goods_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def remove_assistant(self, room_id: int, username: str) -> StatusResponse:
        """接口英文名：removeAssistant

        该接口用于删除直播间小助手。

        :param room_id: 房间ID。
        :type room_id: int
        :param username: 用户微信号。
        :type username: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_removeassistant.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_removeassistant.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/removeassistant",
            json=RemoveAssistantRequest(roomId=room_id, username=username).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id", goodsId="goods_id", onSale="on_sale")
    @validate_request
    async def sale_goods(
        self, room_id: int, goods_id: int, on_sale: int
    ) -> StatusResponse:
        """接口英文名：SaleGoods

        该接口用于上下架商品。

        :param room_id: 房间ID。
        :type room_id: int
        :param goods_id: 商品ID。
        :type goods_id: int
        :param on_sale: 上下架 【0：下架，1：上架】。
        :type on_sale: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_salegoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_salegoods.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/onsale",
            json=SaleGoodsRequest(
                roomId=room_id, goodsId=goods_id, onSale=on_sale
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(goodsKey="goods_key")
    @validate_request
    async def set_default_goods_key(self, goods_key: List[Any]) -> StatusResponse:
        """接口英文名：setdefault_goodskey

        该接口用于直播挂件设置全局KEY。

        :param goods_key: 商品KEY。
        :type goods_key: List[Any]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_setdefault_goodskey.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_setdefault_goodskey.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/setkey",
            json=SetDefaultGoodsKeyRequest(goodsKey=goods_key).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def sort_goods(self, room_id: int, goods: List[JSON]) -> StatusResponse:
        """接口英文名：sortGoods

        该接口用于直播间商品排序。

        :param room_id: 房间ID。
        :type room_id: int
        :param goods: 商品ID列表。
            每个元素使用以下字段。

            - goodsId（数值，商品id）

        :type goods: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_sortgoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_sortgoods.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/sort",
            json=SortGoodsRequest(roomId=room_id, goods=goods).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(id="id_", banComment="ban_comment", roomId="room_id")
    @validate_request
    async def update_comment(
        self,
        ban_comment: int,
        *,
        id_: Optional[int] = None,
        room_id: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：updateComment

        该接口用于设置直播间的禁言状态。

        :param ban_comment: 1-禁言，0-取消禁言。
        :type ban_comment: int
        :param id_: 房间ID。
        :type id_: Optional[int]
        :param room_id: 直播间 ID。
        :type room_id: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatecomment.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatecomment.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/updatecomment",
            json=UpdateCommentRequest(
                id=id_, banComment=ban_comment, roomId=room_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id", isFeedsPublic="is_feeds_public")
    @validate_request
    async def update_feed_public(
        self, room_id: int, is_feeds_public: int
    ) -> StatusResponse:
        """接口英文名：updateFeedPublic

        该接口用于设置直播间是否允许官方收录。

        :param room_id: 房间ID。
        :type room_id: int
        :param is_feeds_public: 是否开启官方收录 【1: 开启，0：关闭】。
        :type is_feeds_public: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatefeedpublic.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatefeedpublic.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/updatefeedpublic",
            json=UpdateFeedPublicRequest(
                roomId=room_id, isFeedsPublic=is_feeds_public
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id", closeKf="close_kf")
    @validate_request
    async def update_kf(self, room_id: int, close_kf: int) -> StatusResponse:
        """接口英文名：updateKF

        该接口用于客服功能管理。

        :param room_id: 房间ID。
        :type room_id: int
        :param close_kf: 是否关闭客服 【0：开启，1：关闭】。
        :type close_kf: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatekf.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatekf.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/updatekf",
            json=UpdateKFRequest(roomId=room_id, closeKf=close_kf).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(roomId="room_id", closeReplay="close_replay")
    @validate_request
    async def update_replay(self, room_id: int, close_replay: int) -> StatusResponse:
        """接口英文名：updateReplay

        该接口用于回放功能管理。

        :param room_id: 房间ID。
        :type room_id: int
        :param close_replay: 是否关闭回放 【0：开启，1：关闭】。
        :type close_replay: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatereplay.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatereplay.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/room/updatereplay",
            json=UpdateReplayRequest(
                roomId=room_id, closeReplay=close_replay
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
