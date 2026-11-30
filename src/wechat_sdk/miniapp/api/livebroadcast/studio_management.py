from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.livebroadcast.studio_management import (
    AddSubAnchorRequest,
    AddveAssistantRequest,
    CreateRoomRequest,
    CreateRoomResponse,
    DeleteDoodsRequest,
    DeleteRoomRequest,
    DeleteSubAnchorRequest,
    DownloadGoodsVideoRequest,
    DownLoadGoodsVideoResponse,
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
    SetdefaultGoodskeyRequest,
    SortGoodsRequest,
    StatusResponse,
    UpdateCommentRequest,
    UpdateFeedPublicRequest,
    UpdateKFRequest,
    UpdateReplayRequest,
)


class StudioManagementAPI(MiniAppAPI):
    @validate_request
    def addsubanchor(self, roomId: int, username: str) -> StatusResponse:
        """接口英文名：addSubAnchor

        该接口用于添加主播副号。

        :param roomId: 房间ID。
        :type roomId: int
        :param username: 用户微信号。
        :type username: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_addsubanchor.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_addsubanchor.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/addsubanchor",
            json=AddSubAnchorRequest(roomId=roomId, username=username).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def addveassistant(self, roomId: int, users: List[JSON]) -> StatusResponse:
        """接口英文名：addveAssistant

        该接口用于添加管理直播间小助手。

        :param roomId: 房间ID。
        :type roomId: int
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
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/addassistant",
            json=AddveAssistantRequest(roomId=roomId, users=users).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def createroom(
        self,
        name: str,
        coverImg: str,
        startTime: int,
        endTime: int,
        anchorName: str,
        anchorWechat: str,
        shareImg: str,
        feedsImg: str,
        type: int,
        closeLike: int,
        closeGoods: int,
        closeComment: int,
        *,
        subAnchorWechat: Optional[str] = None,
        createrWechat: Optional[str] = None,
        isFeedsPublic: Optional[int] = 1,
        closeReplay: Optional[int] = 1,
        closeShare: Optional[int] = 0,
        closeKf: Optional[int] = 1,
    ) -> AccountResponse[CreateRoomResponse]:
        """接口英文名：createRoom

        该接口用于创建直播间。

        :param name: 直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。
        :type name: str
        :param coverImg: 背景图，填入mediaID（mediaID获取后，三天内有效）。
        :type coverImg: str
        :param startTime: 直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。
        :type startTime: int
        :param endTime: 直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。
        :type endTime: int
        :param anchorName: 主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。
        :type anchorName: str
        :param anchorWechat: 主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。
        :type anchorWechat: str
        :param shareImg: 分享图，填入mediaID（mediaID获取后，三天内有效）。
        :type shareImg: str
        :param feedsImg: 购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。
        :type feedsImg: str
        :param type: 直播间类型 【1: 推流，0：手机直播】。
        :type type: int
        :param closeLike: 是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。
        :type closeLike: int
        :param closeGoods: 是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。
        :type closeGoods: int
        :param closeComment: 是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。
        :type closeComment: int
        :param subAnchorWechat: 主播副号微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。
        :type subAnchorWechat: Optional[str]
        :param createrWechat: 创建者微信号，不传入则此直播间所有成员可见。
        :type createrWechat: Optional[str]
        :param isFeedsPublic: 是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。
        :type isFeedsPublic: Optional[int]
        :param closeReplay: 是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。
        :type closeReplay: Optional[int]
        :param closeShare: 是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。
        :type closeShare: Optional[int]
        :param closeKf: 是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。
        :type closeKf: Optional[int]
        :returns: CreateRoomResponse 对象，包含 roomId、qrcode_url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreateRoomResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_createroom.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_createroom.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/create",
            json=CreateRoomRequest(
                name=name,
                coverImg=coverImg,
                startTime=startTime,
                endTime=endTime,
                anchorName=anchorName,
                anchorWechat=anchorWechat,
                subAnchorWechat=subAnchorWechat,
                createrWechat=createrWechat,
                shareImg=shareImg,
                feedsImg=feedsImg,
                isFeedsPublic=isFeedsPublic,
                type=type,
                closeLike=closeLike,
                closeGoods=closeGoods,
                closeComment=closeComment,
                closeReplay=closeReplay,
                closeShare=closeShare,
                closeKf=closeKf,
            ).to_payload(),
            result_processor=account_response_parser(CreateRoomResponse),
        )

    @validate_request
    def deletedoods(self, roomId: int, goodsId: int) -> StatusResponse:
        """接口英文名：deleteDoods

        该接口用于删除直播间商品。

        :param roomId: 房间ID。
        :type roomId: int
        :param goodsId: 商品ID。
        :type goodsId: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deletedoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deletedoods.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/deleteInRoom",
            json=DeleteDoodsRequest(roomId=roomId, goodsId=goodsId).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def deleteroom(self, id: int) -> StatusResponse:
        """接口英文名：deleteRoom

        该接口用于删除直播间。

        :param id: 房间ID。
        :type id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deleteroom.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deleteroom.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/deleteroom",
            json=DeleteRoomRequest(id=id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def deletesubanchor(self, roomId: int) -> StatusResponse:
        """接口英文名：deleteSubAnchor

        该接口用于删除主播副号。

        :param roomId: 房间ID。
        :type roomId: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deletesubanchor.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_deletesubanchor.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/deletesubanchor",
            json=DeleteSubAnchorRequest(roomId=roomId).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def downloadgoodsvideo(
        self, roomId: int, goodsId: int
    ) -> AccountResponse[DownLoadGoodsVideoResponse]:
        """接口英文名：downloadGoodsVideo

        该接口用于下载商品讲解视频。

        :param roomId: 房间ID。
        :type roomId: int
        :param goodsId: 商品ID。
        :type goodsId: int
        :returns: DownLoadGoodsVideoResponse 对象中的 url 表示讲解链接。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DownLoadGoodsVideoResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_downloadgoodsvideo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_downloadgoodsvideo.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/getVideo",
            json=DownloadGoodsVideoRequest(roomId=roomId, goodsId=goodsId).to_payload(),
            result_processor=account_response_parser(DownLoadGoodsVideoResponse),
        )

    @validate_request
    def editroom(
        self,
        id: int,
        name: str,
        coverImg: str,
        startTime: int,
        endTime: int,
        anchorName: str,
        anchorWechat: str,
        shareImg: str,
        feedsImg: str,
        closeLike: int,
        closeGoods: int,
        closeComment: int,
        *,
        isFeedsPublic: Optional[int] = 1,
        closeReplay: Optional[int] = 1,
        closeShare: Optional[int] = 0,
        closeKf: Optional[int] = 1,
    ) -> StatusResponse:
        """接口英文名：editRoom

        该接口用于编辑直播间。

        :param id: 直播间id。
        :type id: int
        :param name: 直播间名字，最短3个汉字，最长17个汉字，1个汉字相当于2个字符。
        :type name: str
        :param coverImg: 背景图，填入mediaID（mediaID获取后，三天内有效）。
        :type coverImg: str
        :param startTime: 直播计划开始时间（开播时间需要在当前时间的10分钟后 并且 开始时间不能在 6 个月后）。
        :type startTime: int
        :param endTime: 直播计划结束时间（开播时间和结束时间间隔不得短于30分钟，不得超过24小时）。
        :type endTime: int
        :param anchorName: 主播昵称，最短2个汉字，最长15个汉字，1个汉字相当于2个字符。
        :type anchorName: str
        :param anchorWechat: 主播微信号，如果未实名认证，需要先前往小程序直播小程序进行实名验证。
        :type anchorWechat: str
        :param shareImg: 分享图，填入mediaID（mediaID获取后，三天内有效）。
        :type shareImg: str
        :param feedsImg: 购物直播频道封面图，填入mediaID（mediaID获取后，三天内有效）。
        :type feedsImg: str
        :param closeLike: 是否关闭点赞 【0：开启，1：关闭】（若关闭，观众端将隐藏点赞按钮，直播开始后不允许开启）。
        :type closeLike: int
        :param closeGoods: 是否关闭货架 【0：开启，1：关闭】（若关闭，观众端将隐藏商品货架，直播开始后不允许开启）。
        :type closeGoods: int
        :param closeComment: 是否关闭评论 【0：开启，1：关闭】（若关闭，观众端将隐藏评论入口，直播开始后不允许开启）。
        :type closeComment: int
        :param isFeedsPublic: 是否开启官方收录 【1: 开启，0：关闭】，默认开启收录。
        :type isFeedsPublic: Optional[int]
        :param closeReplay: 是否关闭回放 【0：开启，1：关闭】默认关闭回放（直播开始后允许开启）。
        :type closeReplay: Optional[int]
        :param closeShare: 是否关闭分享 【0：开启，1：关闭】默认开启分享（直播开始后不允许修改）。
        :type closeShare: Optional[int]
        :param closeKf: 是否关闭客服 【0：开启，1：关闭】 默认关闭客服（直播开始后允许开启）。
        :type closeKf: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_editroom.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_editroom.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/editroom",
            json=EditRoomRequest(
                id=id,
                name=name,
                coverImg=coverImg,
                startTime=startTime,
                endTime=endTime,
                anchorName=anchorName,
                anchorWechat=anchorWechat,
                shareImg=shareImg,
                feedsImg=feedsImg,
                isFeedsPublic=isFeedsPublic,
                closeLike=closeLike,
                closeGoods=closeGoods,
                closeComment=closeComment,
                closeReplay=closeReplay,
                closeShare=closeShare,
                closeKf=closeKf,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getassistantlist(
        self, roomId: int
    ) -> AccountResponse[GetAssistantListResponse]:
        """接口英文名：getAssistantList

        该接口用于查询直播间小助手。

        :param roomId: 房间ID。
        :type roomId: int
        :returns: GetAssistantListResponse 对象，包含 list、count、maxCount。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAssistantListResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getassistantlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getassistantlist.md
        """
        return self._request(
            "GET",
            "/wxaapi/broadcast/room/getassistantlist",
            params=parse_query(LiveRoomParams, {"roomId": roomId}),
            result_processor=account_response_parser(GetAssistantListResponse),
        )

    @validate_request
    def getdefault_goodskey(self) -> AccountResponse[GetDefaultGoodsKeyResponse]:
        """接口英文名：getdefault_goodskey

        该接口用于直播挂件获取全局KEY。

        :returns: GetDefaultGoodsKeyResponse 对象中的 vendorGoodsKey 表示全局KEY。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetDefaultGoodsKeyResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getdefault_goodskey.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getdefault_goodskey.md
        """
        return self._request(
            "GET",
            "/wxaapi/broadcast/goods/getkey",
            result_processor=account_response_parser(GetDefaultGoodsKeyResponse),
        )

    @validate_request
    def getliveinfo(
        self,
        start: int,
        limit: int,
        *,
        action: Optional[str] = None,
        room_id: Optional[int] = None,
    ) -> AccountResponse[GetLiveInfoResponse]:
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
        :returns: GetLiveInfoResponse 对象，包含 room_info、total、live_replay。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLiveInfoResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getliveinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getliveinfo.md
        """
        return self._request(
            "POST",
            "/wxa/business/getliveinfo",
            json=GetLiveInfoRequest(
                start=start, limit=limit, action=action, room_id=room_id
            ).to_payload(),
            result_processor=account_response_parser(GetLiveInfoResponse),
        )

    @validate_request
    def getpushurl(self, roomId: int) -> AccountResponse[GetPushUrlResponse]:
        """接口英文名：getPushUrl

        该接口用于获取直播间推流地址。

        :param roomId: 房间ID。
        :type roomId: int
        :returns: GetPushUrlResponse 对象中的 pushAddr 表示推流地址。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPushUrlResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getpushurl.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getpushurl.md
        """
        return self._request(
            "GET",
            "/wxaapi/broadcast/room/getpushurl",
            params=parse_query(LiveRoomParams, {"roomId": roomId}),
            result_processor=account_response_parser(GetPushUrlResponse),
        )

    @validate_request
    def getsharedcode(
        self,
        roomId: int,
        *,
        params: Optional[str] = None,
    ) -> AccountResponse[GetShaRedCodeResponse]:
        """接口英文名：getSharedCode

        该接口用于获取直播间分享二维码。

        :param roomId: 房间ID。
        :type roomId: int
        :param params: 自定义参数。
        :type params: Optional[str]
        :returns: GetShaRedCodeResponse 对象，包含 cdnUrl、pagePath、posterUrl。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetShaRedCodeResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getsharedcode.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getsharedcode.md
        """
        return self._request(
            "GET",
            "/wxaapi/broadcast/room/getsharedcode",
            params=parse_query(
                GetSharedCodeParams, {"roomId": roomId, "params": params}
            ),
            result_processor=account_response_parser(GetShaRedCodeResponse),
        )

    @validate_request
    def getsubanchor(self, roomId: int) -> AccountResponse[GetSubAnchorResponse]:
        """接口英文名：getSubAnchor

        该接口用于获取主播副号。

        :param roomId: 房间ID。
        :type roomId: int
        :returns: GetSubAnchorResponse 对象中的 username 表示主播微信号。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetSubAnchorResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getsubanchor.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_getsubanchor.md
        """
        return self._request(
            "GET",
            "/wxaapi/broadcast/room/getsubanchor",
            params=parse_query(LiveRoomParams, {"roomId": roomId}),
            result_processor=account_response_parser(GetSubAnchorResponse),
        )

    @validate_request
    def importgoods(self, ids: List[int], roomId: int) -> StatusResponse:
        """接口英文名：importGoods

        该接口用于导入商品。

        :param ids: 数组列表，可传入多个，里面填写 商品 ID。
        :type ids: List[int]
        :param roomId: 房间ID。
        :type roomId: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_importgoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_importgoods.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/addgoods",
            json=ImportGoodsRequest(ids=ids, roomId=roomId).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def modifyassistant(
        self, roomId: int, username: str, nickname: str
    ) -> StatusResponse:
        """接口英文名：modifyAssistant

        该接口用于修改直播间小助手。

        :param roomId: 房间ID。
        :type roomId: int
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
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/modifyassistant",
            json=ModifyAssistantRequest(
                roomId=roomId, username=username, nickname=nickname
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def modifysubanchor(self, roomId: int, username: str) -> StatusResponse:
        """接口英文名：modifySubAnchor

        该接口用于修改主播副号。

        :param roomId: 房间ID。
        :type roomId: int
        :param username: 微信号。
        :type username: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_modifysubanchor.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_modifysubanchor.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/modifysubanchor",
            json=ModifySubAnchorRequest(roomId=roomId, username=username).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def pushgoods(self, roomId: int, goodsId: int) -> StatusResponse:
        """接口英文名：pushGoods

        该接口用于推送商品。

        :param roomId: 房间ID。
        :type roomId: int
        :param goodsId: 商品ID。
        :type goodsId: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_pushgoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_pushgoods.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/push",
            json=PushGoodsRequest(roomId=roomId, goodsId=goodsId).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def removeassistant(self, roomId: int, username: str) -> StatusResponse:
        """接口英文名：removeAssistant

        该接口用于删除直播间小助手。

        :param roomId: 房间ID。
        :type roomId: int
        :param username: 用户微信号。
        :type username: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_removeassistant.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_removeassistant.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/removeassistant",
            json=RemoveAssistantRequest(roomId=roomId, username=username).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def salegoods(self, roomId: int, goodsId: int, onSale: int) -> StatusResponse:
        """接口英文名：SaleGoods

        该接口用于上下架商品。

        :param roomId: 房间ID。
        :type roomId: int
        :param goodsId: 商品ID。
        :type goodsId: int
        :param onSale: 上下架 【0：下架，1：上架】。
        :type onSale: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_salegoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_salegoods.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/onsale",
            json=SaleGoodsRequest(
                roomId=roomId, goodsId=goodsId, onSale=onSale
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def setdefault_goodskey(self, goodsKey: List[Any]) -> StatusResponse:
        """接口英文名：setdefault_goodskey

        该接口用于直播挂件设置全局KEY。

        :param goodsKey: 商品KEY。
        :type goodsKey: List[Any]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_setdefault_goodskey.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_setdefault_goodskey.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/setkey",
            json=SetdefaultGoodskeyRequest(goodsKey=goodsKey).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def sortgoods(self, roomId: int, goods: List[JSON]) -> StatusResponse:
        """接口英文名：sortGoods

        该接口用于直播间商品排序。

        :param roomId: 房间ID。
        :type roomId: int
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
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/sort",
            json=SortGoodsRequest(roomId=roomId, goods=goods).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def updatecomment(
        self,
        banComment: int,
        *,
        id: Optional[int] = None,
        roomId: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：updateComment

        该接口用于设置直播间的禁言状态。

        :param banComment: 1-禁言，0-取消禁言。
        :type banComment: int
        :param id: 房间ID。
        :type id: Optional[int]
        :param roomId: 直播间 ID。
        :type roomId: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatecomment.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatecomment.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/updatecomment",
            json=UpdateCommentRequest(
                id=id, banComment=banComment, roomId=roomId
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def updatefeedpublic(self, roomId: int, isFeedsPublic: int) -> StatusResponse:
        """接口英文名：updateFeedPublic

        该接口用于设置直播间是否允许官方收录。

        :param roomId: 房间ID。
        :type roomId: int
        :param isFeedsPublic: 是否开启官方收录 【1: 开启，0：关闭】。
        :type isFeedsPublic: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatefeedpublic.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatefeedpublic.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/updatefeedpublic",
            json=UpdateFeedPublicRequest(
                roomId=roomId, isFeedsPublic=isFeedsPublic
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def updatekf(self, roomId: int, closeKf: int) -> StatusResponse:
        """接口英文名：updateKF

        该接口用于客服功能管理。

        :param roomId: 房间ID。
        :type roomId: int
        :param closeKf: 是否关闭客服 【0：开启，1：关闭】。
        :type closeKf: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatekf.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatekf.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/updatekf",
            json=UpdateKFRequest(roomId=roomId, closeKf=closeKf).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def updatereplay(self, roomId: int, closeReplay: int) -> StatusResponse:
        """接口英文名：updateReplay

        该接口用于回放功能管理。

        :param roomId: 房间ID。
        :type roomId: int
        :param closeReplay: 是否关闭回放 【0：开启，1：关闭】。
        :type closeReplay: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatereplay.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/studio-management/api_updatereplay.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/room/updatereplay",
            json=UpdateReplayRequest(
                roomId=roomId, closeReplay=closeReplay
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
