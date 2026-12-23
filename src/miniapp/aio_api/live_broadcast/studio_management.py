# Generated from src/miniapp/api/live_broadcast/studio_management.py by tools/generate_aio_api.py.
"""小程序直播间管理接口."""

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
    """小程序直播间管理接口."""

    @renamed_keywords(roomId="room_id")
    @validate_request
    async def add_sub_anchor(self, room_id: int, username: str) -> StatusResponse:
        """接口英文名：addSubAnchor.

        该接口用于添加主播副号。

        Args:
            room_id (int): 房间ID。
            username (str): 用户微信号。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：addveAssistant.

        该接口用于添加管理直播间小助手。

        Args:
            room_id (int): 房间ID。
            users (List[JSON]): 用户数组。
                每个元素使用以下字段。

                - username（str，用户微信号）
                - nickname（str，用户昵称）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：createRoom.

        该接口用于创建直播间。

        Args:
            name (str): 直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。
            cover_img (str): 背景图，填入mediaID（mediaID获取后，三天内有效）。
            start_time (int): 直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。
            end_time (int): 直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。
            anchor_name (str): 主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。
            anchor_wechat (str): 主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。
            share_img (str): 分享图，填入mediaID（mediaID获取后，三天内有效）。
            feeds_img (str): 购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。
            room_type (int): 直播间类型 【1: 推流，0：手机直播】。
            close_like (int): 是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。
            close_goods (int): 是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。
            close_comment (int): 是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。
            sub_anchor_wechat (Optional[str]): 主播副号微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。
            creater_wechat (Optional[str]): 创建者微信号，不传入则此直播间所有成员可见。
            is_feeds_public (Optional[int]): 是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。
            close_replay (Optional[int]): 是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。
            close_share (Optional[int]): 是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。
            close_kf (Optional[int]): 是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。

        Returns:
            CreateRoomResponse: 包含 room_id、qr_code_url。

        Notes:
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
        """接口英文名：deleteDoods.

        该接口用于删除直播间商品。

        Args:
            room_id (int): 房间ID。
            goods_id (int): 商品ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：deleteRoom.

        该接口用于删除直播间。

        Args:
            room_id (int): 房间ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：deleteSubAnchor.

        该接口用于删除主播副号。

        Args:
            room_id (int): 房间ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：downloadGoodsVideo.

        该接口用于下载商品讲解视频。

        Args:
            room_id (int): 房间ID。
            goods_id (int): 商品ID。

        Returns:
            DownloadGoodsVideoResponse: url 表示讲解链接。

        Notes:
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
        """接口英文名：editRoom.

        该接口用于编辑直播间。

        Args:
            room_id (int): 直播间id。
            name (str): 直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。
            cover_img (str): 背景图，填入mediaID（mediaID获取后，三天内有效）。
            start_time (int): 直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。
            end_time (int): 直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。
            anchor_name (str): 主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。
            anchor_wechat (str): 主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。
            share_img (str): 分享图，填入mediaID（mediaID获取后，三天内有效）。
            feeds_img (str): 购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。
            close_like (int): 是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。
            close_goods (int): 是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。
            close_comment (int): 是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。
            is_feeds_public (Optional[int]): 是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。
            close_replay (Optional[int]): 是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。
            close_share (Optional[int]): 是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。
            close_kf (Optional[int]): 是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：getAssistantList.

        该接口用于查询直播间小助手。

        Args:
            room_id (int): 房间ID。

        Returns:
            GetAssistantListResponse: 包含 list、count、max_count。

        Notes:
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
        """接口英文名：getdefault_goodskey.

        该接口用于直播挂件获取全局KEY。

        Returns:
            GetDefaultGoodsKeyResponse: vendor_goods_key 表示全局KEY。

        Notes:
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
        """接口英文名：getLiveInfo.

        该接口用于获取直播间列表和回放。

        Args:
            start (int): 起始拉取视频，0表示从第一个视频片段开始拉取。
            limit (int): 每次拉取的数量，建议100以内。
            action (Optional[str]): 只能填"get_replay"，表示获取回放。
            room_id (Optional[int]): 当action有值时该字段必填，直播间ID。

        Returns:
            GetLiveInfoResponse: 包含 room_info、total、live_replay。

        Notes:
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
        """接口英文名：getPushUrl.

        该接口用于获取直播间推流地址。

        Args:
            room_id (int): 房间ID。

        Returns:
            GetPushUrlResponse: push_addr 表示推流地址。

        Notes:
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
        """接口英文名：getSharedCode.

        该接口用于获取直播间分享二维码。

        Args:
            room_id (int): 房间ID。
            params (Optional[str]): 自定义参数。

        Returns:
            GetShaRedCodeResponse: 包含 cdn_url、page_path、poster_url。

        Notes:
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
        """接口英文名：getSubAnchor.

        该接口用于获取主播副号。

        Args:
            room_id (int): 房间ID。

        Returns:
            GetSubAnchorResponse: username 表示主播微信号。

        Notes:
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
        """接口英文名：importGoods.

        该接口用于导入商品。

        Args:
            ids (List[int]): 数组列表，可传入多个，里面填写 商品 ID。
            room_id (int): 房间ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：modifyAssistant.

        该接口用于修改直播间小助手。

        Args:
            room_id (int): 房间ID。
            username (str): 用户微信号。
            nickname (str): 用户微信昵称。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：modifySubAnchor.

        该接口用于修改主播副号。

        Args:
            room_id (int): 房间ID。
            username (str): 微信号。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：pushGoods.

        该接口用于推送商品。

        Args:
            room_id (int): 房间ID。
            goods_id (int): 商品ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：removeAssistant.

        该接口用于删除直播间小助手。

        Args:
            room_id (int): 房间ID。
            username (str): 用户微信号。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：SaleGoods.

        该接口用于上下架商品。

        Args:
            room_id (int): 房间ID。
            goods_id (int): 商品ID。
            on_sale (int): 上下架 【0：下架，1：上架】。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：setdefault_goodskey.

        该接口用于直播挂件设置全局KEY。

        Args:
            goods_key (List[Any]): 商品KEY。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：sortGoods.

        该接口用于直播间商品排序。

        Args:
            room_id (int): 房间ID。
            goods (List[JSON]): 商品ID列表。
                每个元素使用以下字段。

                - goodsId（数值，商品id）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：updateComment.

        该接口用于设置直播间的禁言状态。

        Args:
            ban_comment (int): 1-禁言，0-取消禁言。
            id_ (Optional[int]): 房间ID。
            room_id (Optional[int]): 直播间 ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：updateFeedPublic.

        该接口用于设置直播间是否允许官方收录。

        Args:
            room_id (int): 房间ID。
            is_feeds_public (int): 是否开启官方收录 【1: 开启，0：关闭】。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：updateKF.

        该接口用于客服功能管理。

        Args:
            room_id (int): 房间ID。
            close_kf (int): 是否关闭客服 【0：开启，1：关闭】。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：updateReplay.

        该接口用于回放功能管理。

        Args:
            room_id (int): 房间ID。
            close_replay (int): 是否关闭回放 【0：开启，1：关闭】。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
