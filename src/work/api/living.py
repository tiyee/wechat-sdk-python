from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.request import renamed_keywords
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.living import (
    CancelBody,
    CreateBody,
    CreateResponse,
    DeleteReplayDataBody,
    GetLivingCodeBody,
    GetLivingCodeResponse,
    GetLivingInfoResponse,
    GetLivingShareInfoBody,
    GetLivingShareInfoResponse,
    GetUserAllLivingidBody,
    GetUserAllLivingidResponse,
    GetUserLivingidBody,
    GetUserLivingidResponse,
    GetWatchStatBody,
    GetWatchStatResponse,
    ModifyBody,
)


class LivingAPI(WorkAPI):
    def cancel(self, **fields: Unpack[CancelBody]) -> StatusResponse:
        """接口英文名：cancel

        该接口用于取消预约直播。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93638
        """
        return self._request(
            "POST",
            "/cgi-bin/living/cancel",
            json=self._checked_body(CancelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create

        该接口用于创建预约直播。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/93637
        """
        return self._request(
            "POST",
            "/cgi-bin/living/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    def delete_replay_data(
        self, **fields: Unpack[DeleteReplayDataBody]
    ) -> StatusResponse:
        """接口英文名：delete_replay_data

        该接口用于删除直播回放。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteReplayDataBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93743
        """
        return self._request(
            "POST",
            "/cgi-bin/living/delete_replay_data",
            json=self._checked_body(DeleteReplayDataBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_living_code(
        self, **fields: Unpack[GetLivingCodeBody]
    ) -> GetLivingCodeResponse:
        """接口英文名：get_living_code

        该接口用于获取在微信中观看直播及回放的凭证。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetLivingCodeBody]
        :returns: GetLivingCodeResponse 对象，保留微信返回的业务字段。
        :rtype: GetLivingCodeResponse

        https://developer.work.weixin.qq.com/document/path/93641
        """
        return self._request(
            "POST",
            "/cgi-bin/living/get_living_code",
            json=self._checked_body(GetLivingCodeBody, fields),
            result_processor=response_parser(GetLivingCodeResponse),
        )

    @renamed_keywords(livingid="living_id")
    def get_living_info(self, *, living_id: str) -> GetLivingInfoResponse:
        """接口英文名：get_living_info

        该接口用于获取直播详情。

        :type living_id: str
        :returns: GetLivingInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetLivingInfoResponse

        https://developer.work.weixin.qq.com/document/path/93635
        """
        return self._request(
            "GET",
            "/cgi-bin/living/get_living_info",
            params={"livingid": living_id},
            result_processor=response_parser(GetLivingInfoResponse),
        )

    def get_living_share_info(
        self, **fields: Unpack[GetLivingShareInfoBody]
    ) -> GetLivingShareInfoResponse:
        """接口英文名：get_living_share_info

        该接口用于获取跳转小程序商城的直播观众信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetLivingShareInfoBody]
        :returns: GetLivingShareInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetLivingShareInfoResponse

        https://developer.work.weixin.qq.com/document/path/94442
        """
        return self._request(
            "POST",
            "/cgi-bin/living/get_living_share_info",
            json=self._checked_body(GetLivingShareInfoBody, fields),
            result_processor=response_parser(GetLivingShareInfoResponse),
        )

    def get_user_all_living_id(
        self, **fields: Unpack[GetUserAllLivingidBody]
    ) -> GetUserAllLivingidResponse:
        """接口英文名：get_user_all_livingid

        该接口用于获取老师直播ID列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserAllLivingidBody]
        :returns: GetUserAllLivingidResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserAllLivingidResponse

        https://developer.work.weixin.qq.com/document/path/93739
        """
        return self._request(
            "POST",
            "/cgi-bin/living/get_user_all_livingid",
            json=self._checked_body(GetUserAllLivingidBody, fields),
            result_processor=response_parser(GetUserAllLivingidResponse),
        )

    def get_user_living_id(
        self, **fields: Unpack[GetUserLivingidBody]
    ) -> GetUserLivingidResponse:
        """接口英文名：get_user_livingid

        该接口用于获取成员直播ID列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserLivingidBody]
        :returns: GetUserLivingidResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserLivingidResponse

        https://developer.work.weixin.qq.com/document/path/92735
        """
        return self._request(
            "POST",
            "/cgi-bin/living/get_user_livingid",
            json=self._checked_body(GetUserLivingidBody, fields),
            result_processor=response_parser(GetUserLivingidResponse),
        )

    def get_watch_stat(
        self, **fields: Unpack[GetWatchStatBody]
    ) -> GetWatchStatResponse:
        """接口英文名：get_watch_stat

        该接口用于获取直播观看明细。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetWatchStatBody]
        :returns: GetWatchStatResponse 对象，保留微信返回的业务字段。
        :rtype: GetWatchStatResponse

        https://developer.work.weixin.qq.com/document/path/93636
        """
        return self._request(
            "POST",
            "/cgi-bin/living/get_watch_stat",
            json=self._checked_body(GetWatchStatBody, fields),
            result_processor=response_parser(GetWatchStatResponse),
        )

    def modify(self, **fields: Unpack[ModifyBody]) -> StatusResponse:
        """接口英文名：modify

        该接口用于修改预约直播。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModifyBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93640
        """
        return self._request(
            "POST",
            "/cgi-bin/living/modify",
            json=self._checked_body(ModifyBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    get_user_all_livingid = get_user_all_living_id
    get_user_livingid = get_user_living_id
