# Generated from src/store/api/shop/vip.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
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
    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_vip_user_score(self, *, open_id: str) -> GetVipUserScoreResponse:
        """接口英文名：getvipuserscore

        该接口用于获取用户积分。

        :param open_id: 用户 openid。
        :type open_id: str
        :returns: GetVipUserScoreResponse 对象中的 info 表示用户积分信息。
        :rtype: GetVipUserScoreResponse

        https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getvipuserscore.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/vip/user/score/get",
            json=GetVipUserScoreRequest(openid=open_id).to_payload(),
            result_processor=response_parser(GetVipUserScoreResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_user_info(self, *, open_id: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo

        该接口用于获取用户信息。

        :param open_id: 用户 openid。
        :type open_id: str
        :returns: GetUserInfoResponse 对象中的 info 表示用户信息。
        :rtype: GetUserInfoResponse

        https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserinfo.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/vip/user/info/get",
            json=GetUserInfoRequest(openid=open_id).to_payload(),
            result_processor=response_parser(GetUserInfoResponse),
        )

    @validate_request
    async def get_user_list(
        self, *, page_num: int, page_size: int
    ) -> GetUserListResponse:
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
        return await self._arequest(
            "POST",
            "/channels/ec/vip/user/list/get",
            json=GetUserListRequest(
                page_num=page_num, page_size=page_size
            ).to_payload(),
            result_processor=response_parser(GetUserListResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_user_score_flow_record(
        self, *, open_id: str, page_num: int, page_size: int
    ) -> GetUserScoreFlowRecordResponse:
        """接口英文名：getuserscoreflowrecord

        该接口用于获取用户积分流水。

        :param open_id: 用户 openid。
        :type open_id: str
        :param page_num: 当前页，从 1 开始。
        :type page_num: int
        :param page_size: 每页数量。
        :type page_size: int
        :returns: GetUserScoreFlowRecordResponse 对象，包含 list、total_num。
        :rtype: GetUserScoreFlowRecordResponse

        https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserscoreflowrecord.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/vip/user/score/flowrecord/get",
            json=GetUserScoreFlowRecordRequest(
                openid=open_id, page_num=page_num, page_size=page_size
            ).to_payload(),
            result_processor=response_parser(GetUserScoreFlowRecordResponse),
        )
