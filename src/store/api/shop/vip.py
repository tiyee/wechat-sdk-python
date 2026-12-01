from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.vip import (
    GetUserInfoRequest,
    GetUserInfoResponse,
    GetUserListRequest,
    GetUserListResponse,
    GetUserScoreFlowRecordRequest,
    GetUserScoreFlowRecordResponse,
    GetVipUserScoreRequest,
    GetVipUserScoreResponse,
)


class VipAPI(StoreAPI):
    @validate_request
    def get_vip_user_score(self, *, openid: str) -> GetVipUserScoreResponse:
        """接口英文名：getvipuserscore

        该接口用于获取用户积分。

        :param openid: 用户 openid。
        :type openid: str
        :returns: GetVipUserScoreResponse 对象中的 info 表示用户积分信息。
        :rtype: GetVipUserScoreResponse

        https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getvipuserscore.md
        """
        return self._request(
            "POST",
            "/channels/ec/vip/user/score/get",
            json=GetVipUserScoreRequest(openid=openid).to_payload(),
            result_processor=response_parser(GetVipUserScoreResponse),
        )

    @validate_request
    def get_user_info(self, *, openid: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo

        该接口用于获取用户信息。

        :param openid: 用户 openid。
        :type openid: str
        :returns: GetUserInfoResponse 对象中的 info 表示用户信息。
        :rtype: GetUserInfoResponse

        https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserinfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/vip/user/info/get",
            json=GetUserInfoRequest(openid=openid).to_payload(),
            result_processor=response_parser(GetUserInfoResponse),
        )

    @validate_request
    def get_user_list(self, *, page_num: int, page_size: int) -> GetUserListResponse:
        """接口英文名：getuserlist

        该接口用于获取用户列表。

        :param page_num: 当前页，从 1 开始。
        :type page_num: int
        :param page_size: 每页数量，最大 200。
        :type page_size: int
        :returns: GetUserListResponse 对象，包含 list、total_num。
        :rtype: GetUserListResponse

        https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/vip/user/list/get",
            json=GetUserListRequest(
                page_num=page_num, page_size=page_size
            ).to_payload(),
            result_processor=response_parser(GetUserListResponse),
        )

    @validate_request
    def get_user_score_flow_record(
        self, *, openid: str, page_num: int, page_size: int
    ) -> GetUserScoreFlowRecordResponse:
        """接口英文名：getuserscoreflowrecord

        该接口用于获取用户积分流水。

        :param openid: 用户 openid。
        :type openid: str
        :param page_num: 当前页，从 1 开始。
        :type page_num: int
        :param page_size: 每页数量。
        :type page_size: int
        :returns: GetUserScoreFlowRecordResponse 对象，包含 list、total_num。
        :rtype: GetUserScoreFlowRecordResponse

        https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserscoreflowrecord.md
        """
        return self._request(
            "POST",
            "/channels/ec/vip/user/score/flowrecord/get",
            json=GetUserScoreFlowRecordRequest(
                openid=openid, page_num=page_num, page_size=page_size
            ).to_payload(),
            result_processor=response_parser(GetUserScoreFlowRecordResponse),
        )
