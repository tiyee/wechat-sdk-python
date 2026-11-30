from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.drama_others_api import (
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


class DramaOthersApiAPI(MiniAppAPI):
    @validate_request
    def batchprocessdramapromotion(
        self, action_type: int, list: List[JSON]
    ) -> AccountResponse[BatchProcessDramaPromotionResponse]:
        """接口英文名：batchProcessDramaPromotion

        该接口用于批处理短剧合作推广计划。

        :param action_type: 操作类型。1-加入计划；2-查询计划；3-退出计划。
        :type action_type: int
        :param list: 短剧数组。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）

        :type list: List[JSON]
        :returns: BatchProcessDramaPromotionResponse 对象中的 list 表示短剧数组。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BatchProcessDramaPromotionResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_batchprocessdramapromotion.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_batchprocessdramapromotion.md
        """
        return self._request(
            "POST",
            "/wxadrama/batchprocessdramapromotion",
            json=BatchProcessDramaPromotionRequest(
                action_type=action_type, list=list
            ).to_payload(),
            result_processor=account_response_parser(
                BatchProcessDramaPromotionResponse
            ),
        )

    @validate_request
    def developergetiaadrama(
        self, list: List[JSON]
    ) -> AccountResponse[DeveloperGetIaaDramaResponse]:
        """接口英文名：developerGetIaaDrama

        该接口用于获取短剧变现类型。

        :param list: 本次查询或设置的剧目信息列表。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）

        :type list: List[JSON]
        :returns: DeveloperGetIaaDramaResponse 对象。list 属性可为 DeveloperGetIaaDramaList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 src_appid（提审方小程序的appid）、drama_id（提审的剧目id）、iaa_type（短剧变现类型）、vip_flag（是否存在会员功能）。
        :rtype: AccountResponse[DeveloperGetIaaDramaResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developergetiaadrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developergetiaadrama.md
        """
        return self._request(
            "POST",
            "/wxadrama/developergetiaadrama",
            json=DeveloperGetIaaDramaRequest(list=list).to_payload(),
            result_processor=account_response_parser(DeveloperGetIaaDramaResponse),
        )

    @validate_request
    def developergetpublisheddrama(
        self,
    ) -> AccountResponse[DeveloperGetPublishedDramaResponse]:
        """接口英文名：developerGetPublishedDrama

        该接口用于获取已上架短剧。

        :returns: DeveloperGetPublishedDramaResponse 对象。list 属性可为 DeveloperGetPublishedDramaList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 src_appid（提审方小程序的appid）、drama_id（提审的剧目id）、publish_time（上架时间戳（秒级别））。
        :rtype: AccountResponse[DeveloperGetPublishedDramaResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developergetpublisheddrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developergetpublisheddrama.md
        """
        return self._request(
            "POST",
            "/wxadrama/developergetpublisheddrama",
            result_processor=account_response_parser(
                DeveloperGetPublishedDramaResponse
            ),
        )

    @validate_request
    def developerpublishdrama(self, list: List[JSON]) -> StatusResponse:
        """接口英文名：developerPublishDrama

        该接口用于短剧上架。

        :param list: 本次查询或设置的剧目信息列表。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）
            - drama_name（str，短剧名称）
            - publish_time（数值，上架时间戳（秒级别））

        :type list: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developerpublishdrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developerpublishdrama.md
        """
        return self._request(
            "POST",
            "/wxadrama/developerpublishdrama",
            json=DeveloperPublishDramaRequest(list=list).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def developersetflushdrama(self, list: List[JSON]) -> StatusResponse:
        """接口英文名：developerSetFlushDrama

        该接口用于刷剧剧目设置。

        :param list: 本次查询或设置的剧目信息列表。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）
            - drama_name（str，短剧名称）

        :type list: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetflushdrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetflushdrama.md
        """
        return self._request(
            "POST",
            "/wxadrama/developersetflushdrama",
            json=DeveloperSetFlushDramaRequest(list=list).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def developersetiaadrama(self, list: List[JSON]) -> StatusResponse:
        """接口英文名：developerSetIaaDrama

        该接口用于设置短剧变现类型。

        :param list: 本次查询或设置的剧目信息列表。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）
            - iaa_type（数值，短剧变现类型）
            - vip_flag（数值，是否存在会员功能）

        :type list: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetiaadrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetiaadrama.md
        """
        return self._request(
            "POST",
            "/wxadrama/developersetiaadrama",
            json=DeveloperSetIaaDramaRequest(list=list).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def developersetrecmddrama(
        self,
        entry_type: int,
        *,
        src_appid: Optional[str] = None,
        drama_id: Optional[str] = None,
        list: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：developerSetRecmdDrama

        该接口用于推荐剧目。

        :param entry_type: 1-剧结束 2-选集最右侧推荐 3-剧集profile页相关推荐。
        :type entry_type: int
        :param src_appid: 提审方小程序的appid。
        :type src_appid: Optional[str]
        :param drama_id: 提审的剧目id。
        :type drama_id: Optional[str]
        :param list: 本次查询或设置的剧目信息列表。
            每个元素使用以下字段。

            - src_appid（str，提审方小程序的appid）
            - drama_id（str，提审的剧目id）

        :type list: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetrecmddrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_developersetrecmddrama.md
        """
        return self._request(
            "POST",
            "/wxadrama/developersetrecmddrama",
            json=DeveloperSetRecmdDramaRequest(
                entry_type=entry_type, src_appid=src_appid, drama_id=drama_id, list=list
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getfinderevent(
        self,
        *,
        event_id_list: Optional[List[Any]] = None,
    ) -> AccountResponse[GetFinderEventResponse]:
        """接口英文名：getFinderEvent

        该接口用于获取短剧合作推广活动。

        :param event_id_list: 筛选短剧合作推广活动。
        :type event_id_list: Optional[List[Any]]
        :returns: GetFinderEventResponse 对象中的 finder_event_list 表示推广计划数组。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFinderEventResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_getfinderevent.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_getfinderevent.md
        """
        return self._request(
            "POST",
            "/wxadrama/getfinderevent",
            json=GetFinderEventRequest(event_id_list=event_id_list).to_payload(),
            result_processor=account_response_parser(GetFinderEventResponse),
        )

    @validate_request
    def setplayerdramarecmdswitch(
        self, entry_type: int, switch_status: bool
    ) -> StatusResponse:
        """接口英文名：setPlayerDramaRecmdSwitch

        该接口用于播放原始视频-推荐位控制接口。

        :param entry_type: 此处填2002（当需要控制推荐位时，可选值为：1-剧结束 2-选集最右侧推荐 3-剧集profile页相关推荐）。
        :type entry_type: int
        :param switch_status: 传 True 打开推荐、False 关闭。未开启过时默认关闭；单独控制推荐位时，剧结束页（1）和剧集资料页（3）默认开启。
        :type switch_status: bool
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_setplayerdramarecmdswitch.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/dramaOthersAPI/api_setplayerdramarecmdswitch.md
        """
        return self._request(
            "POST",
            "/wxadrama/setplayerdramarecmdswitch",
            json=SetPlayerDramaRecmdSwitchRequest(
                entry_type=entry_type, switch_status=switch_status
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
