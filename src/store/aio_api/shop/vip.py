# Generated from src/store/api/shop/vip.py by tools/generate_aio_api.py.
"""微信小店会员接口."""

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.shop.vip import (
    GetUserInfoRequest,
    GetUserInfoResponse,
    GetUserListRequest,
    GetUserListResponse,
    GetUserScoreFlowRecordRequest,
    GetUserScoreFlowRecordResponse,
    GetVipUserScoreRequest,
    GetVipUserScoreResponse,
)
from .._api import StoreAPI


class VipAPI(StoreAPI):
    """微信小店会员接口."""

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_vip_user_score(self, *, open_id: str) -> GetVipUserScoreResponse:
        """接口英文名：getvipuserscore.

        该接口用于获取用户积分。

        Args:
            open_id (str): 用户 openid。

        Returns:
            GetVipUserScoreResponse: info 表示用户积分信息。

        Notes:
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
        """接口英文名：getuserinfo.

        该接口用于获取用户信息。

        Args:
            open_id (str): 用户 openid。

        Returns:
            GetUserInfoResponse: info 表示用户信息。

        Notes:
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
        """接口英文名：getuserlist.

        该接口用于获取用户列表。

        Args:
            page_num (int): 当前页，从 1 开始。
            page_size (int): 每页数量，最大 200。

        Returns:
            GetUserListResponse: 包含 list、total_num。

        Notes:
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
        """接口英文名：getuserscoreflowrecord.

        该接口用于获取用户积分流水。

        Args:
            open_id (str): 用户 openid。
            page_num (int): 当前页，从 1 开始。
            page_size (int): 每页数量。

        Returns:
            GetUserScoreFlowRecordResponse: 包含 list、total_num。

        Notes:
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
