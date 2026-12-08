# Generated from src/miniapp/api/drama_others_api.py by tools/generate_aio_api.py.
from typing import Any, List, Optional

from ...core.request import JSON, renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.drama_others_api import (
    BatchProcessDramaPromotionRequest,
    BatchProcessDramaPromotionResponse,
    DeveloperGetIaaDramaRequest,
    DeveloperGetIaaDramaResponse,
    DeveloperGetPublishedDramaResponse,
    DeveloperPublishDramaRequest,
    DeveloperSetFlushDramaRequest,
    DeveloperSetIaaDramaRequest,
    DeveloperSetRecmdDramaRequest,
    GetFinderEventRequest,
    GetFinderEventResponse,
    SetPlayerDramaRecmdSwitchRequest,
    StatusResponse,
)
from ._base import MiniAppAPI


class DramaOthersApiAPI(MiniAppAPI):
    @renamed_keywords(list="dramas")
    @validate_request
    async def batch_process_drama_promotion(
        self, action_type: int, dramas: List[JSON]
    ) -> BatchProcessDramaPromotionResponse:
        """接口英文名：batchProcessDramaPromotion

        该接口用于批处理短剧合作推广计划。

        :param action_type: 操作类型。1-加入计划；2-查询计划；3-退出计划。
        :type action_type: int
        :param dramas: 短剧数组。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）

        :type dramas: List[JSON]
        :returns: BatchProcessDramaPromotionResponse 对象中的 list 表示短剧数组。
        :rtype: BatchProcessDramaPromotionResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_batchprocessdramapromotion.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_batchprocessdramapromotion.md
        """
        return await self._arequest(
            "POST",
            "/wxadrama/batchprocessdramapromotion",
            json=BatchProcessDramaPromotionRequest(
                action_type=action_type, list=dramas
            ).to_payload(),
            result_processor=response_parser(BatchProcessDramaPromotionResponse),
        )

    @renamed_keywords(list="dramas")
    @validate_request
    async def developer_get_iaa_drama(
        self, dramas: List[JSON]
    ) -> DeveloperGetIaaDramaResponse:
        """接口英文名：developerGetIaaDrama

        该接口用于获取短剧变现类型。

        :param dramas: 本次查询或设置的剧目信息列表。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）

        :type dramas: List[JSON]
        :returns: DeveloperGetIaaDramaResponse 对象。list 属性可为 DeveloperGetIaaDramaList 对象的列表，缺省为 None。
            每项可读取 src_appid（提审方小程序的appid）、drama_id（提审的剧目id）、iaa_type（短剧变现类型）、vip_flag（是否存在会员功能）。
        :rtype: DeveloperGetIaaDramaResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developergetiaadrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developergetiaadrama.md
        """
        return await self._arequest(
            "POST",
            "/wxadrama/developergetiaadrama",
            json=DeveloperGetIaaDramaRequest(list=dramas).to_payload(),
            result_processor=response_parser(DeveloperGetIaaDramaResponse),
        )

    @validate_request
    async def developer_get_published_drama(
        self,
    ) -> DeveloperGetPublishedDramaResponse:
        """接口英文名：developerGetPublishedDrama

        该接口用于获取已上架短剧。

        :returns: DeveloperGetPublishedDramaResponse 对象。list 属性可为 DeveloperGetPublishedDramaList 对象的列表，缺省为 None。
            每项可读取 src_appid（提审方小程序的appid）、drama_id（提审的剧目id）、publish_time（上架时间戳（秒级别））。
        :rtype: DeveloperGetPublishedDramaResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developergetpublisheddrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developergetpublisheddrama.md
        """
        return await self._arequest(
            "POST",
            "/wxadrama/developergetpublisheddrama",
            result_processor=response_parser(DeveloperGetPublishedDramaResponse),
        )

    @renamed_keywords(list="dramas")
    @validate_request
    async def developer_publish_drama(self, dramas: List[JSON]) -> StatusResponse:
        """接口英文名：developerPublishDrama

        该接口用于短剧上架。

        :param dramas: 本次查询或设置的剧目信息列表。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）
            - drama_name（str，短剧名称）
            - publish_time（数值，上架时间戳（秒级别））

        :type dramas: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developerpublishdrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developerpublishdrama.md
        """
        return await self._arequest(
            "POST",
            "/wxadrama/developerpublishdrama",
            json=DeveloperPublishDramaRequest(list=dramas).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(list="dramas")
    @validate_request
    async def developer_set_flush_drama(self, dramas: List[JSON]) -> StatusResponse:
        """接口英文名：developerSetFlushDrama

        该接口用于刷剧剧目设置。

        :param dramas: 本次查询或设置的剧目信息列表。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）
            - drama_name（str，短剧名称）

        :type dramas: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetflushdrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetflushdrama.md
        """
        return await self._arequest(
            "POST",
            "/wxadrama/developersetflushdrama",
            json=DeveloperSetFlushDramaRequest(list=dramas).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(list="dramas")
    @validate_request
    async def developer_set_iaa_drama(self, dramas: List[JSON]) -> StatusResponse:
        """接口英文名：developerSetIaaDrama

        该接口用于设置短剧变现类型。

        :param dramas: 本次查询或设置的剧目信息列表。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）
            - iaa_type（数值，短剧变现类型）
            - vip_flag（数值，是否存在会员功能）

        :type dramas: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetiaadrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetiaadrama.md
        """
        return await self._arequest(
            "POST",
            "/wxadrama/developersetiaadrama",
            json=DeveloperSetIaaDramaRequest(list=dramas).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(list="dramas", src_appid="src_app_id")
    @validate_request
    async def developer_set_recmd_drama(
        self,
        entry_type: int,
        *,
        src_app_id: Optional[str] = None,
        drama_id: Optional[str] = None,
        dramas: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：developerSetRecmdDrama

        该接口用于推荐剧目。

        :param entry_type: 1-剧结束 2-选集最右侧推荐 3-剧集profile页相关推荐。
        :type entry_type: int
        :param src_app_id: 提审方小程序的appid。
        :type src_app_id: Optional[str]
        :param drama_id: 提审的剧目id。
        :type drama_id: Optional[str]
        :param dramas: 本次查询或设置的剧目信息列表。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）

        :type dramas: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetrecmddrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetrecmddrama.md
        """
        return await self._arequest(
            "POST",
            "/wxadrama/developersetrecmddrama",
            json=DeveloperSetRecmdDramaRequest(
                entry_type=entry_type,
                src_appid=src_app_id,
                drama_id=drama_id,
                list=dramas,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_finder_event(
        self,
        *,
        event_id_list: Optional[List[Any]] = None,
    ) -> GetFinderEventResponse:
        """接口英文名：getFinderEvent

        该接口用于获取短剧合作推广活动。

        :param event_id_list: 筛选短剧合作推广活动。
        :type event_id_list: Optional[List[Any]]
        :returns: GetFinderEventResponse 对象中的 finder_event_list 表示推广计划数组。
        :rtype: GetFinderEventResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_getfinderevent.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_getfinderevent.md
        """
        return await self._arequest(
            "POST",
            "/wxadrama/getfinderevent",
            json=GetFinderEventRequest(event_id_list=event_id_list).to_payload(),
            result_processor=response_parser(GetFinderEventResponse),
        )

    @validate_request
    async def set_player_drama_recmd_switch(
        self, entry_type: int, switch_status: bool
    ) -> StatusResponse:
        """接口英文名：setPlayerDramaRecmdSwitch

        该接口用于设置短剧原始视频播放或指定推荐位的开关。

        :param entry_type: 2002 表示播放未经转码的原始视频；推荐位取 1（剧结束页）、2（选集最右侧）或 3（剧集资料页）。
        :type entry_type: int
        :param switch_status: 传 True 开启 entry_type 指定的功能，传 False 关闭。未开启过时默认关闭；单独控制推荐位时，剧结束页（1）和剧集资料页（3）默认开启。
        :type switch_status: bool
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_setplayerdramarecmdswitch.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_setplayerdramarecmdswitch.md
        """
        return await self._arequest(
            "POST",
            "/wxadrama/setplayerdramarecmdswitch",
            json=SetPlayerDramaRecmdSwitchRequest(
                entry_type=entry_type, switch_status=switch_status
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
