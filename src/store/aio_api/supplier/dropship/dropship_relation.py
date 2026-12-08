# Generated from src/store/api/supplier/dropship/dropship_relation.py by tools/generate_aio_api.py.
from typing import Optional

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.supplier.dropship.dropship_relation import (
    AcceptInvitationRequest,
    GetEcListRequest,
    GetEcListResponse,
    RejectInvitationRequest,
    StatusResponse,
)
from ..._api import StoreAPI


class DropshipRelationAPI(StoreAPI):
    @renamed_keywords(type="relation_status")
    @validate_request
    async def get_ec_list(
        self,
        *,
        offset: int,
        limit: int,
        is_filter_type: Optional[bool] = None,
        relation_status: Optional[int] = None,
    ) -> GetEcListResponse:
        """接口英文名：get_ec_list

        该接口用于获取关联的商家列表。

        :param offset: 分页游标，起始位置。
        :type offset: int
        :param limit: 分页数量。
        :type limit: int
        :param is_filter_type: 是否开启状态筛选。
        :type is_filter_type: Optional[bool]
        :param relation_status: 筛选类型，当 is_filter_type 为 true 时生效。枚举值： 1: 已关联 (FilterTypeBind) 2: 待审核 (FilterTypeAuditing) 3: 已取消/历史记录 (FilterTypeCancel)。
        :type relation_status: Optional[int]
        :returns: GetEcListResponse 对象，包含 list、total_count。
        :rtype: GetEcListResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-relation/api_get_ec_list.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/get_ec_list",
            json=GetEcListRequest(
                offset=offset,
                limit=limit,
                is_filter_type=is_filter_type,
                type=relation_status,
            ).to_payload(),
            result_processor=response_parser(GetEcListResponse),
        )

    @renamed_keywords(ec_appid="ec_app_id")
    @validate_request
    async def accept_invitation(
        self,
        *,
        ec_app_id: str,
        service_id: Optional[int] = None,
        remark: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：accept_invitation

        该接口用于同意商家关联申请。

        :param ec_app_id: 发起关联申请的小店商家appid。
        :type ec_app_id: str
        :param service_id: 第三方服务商ServiceID。
        :type service_id: Optional[int]
        :param remark: 第三方服务商备注信息，应清晰说明具体的调用场景。
        :type remark: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-relation/api_accept_invitation.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/accept_invitation",
            json=AcceptInvitationRequest(
                ec_appid=ec_app_id, service_id=service_id, remark=remark
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(ec_appid="ec_app_id")
    @validate_request
    async def reject_invitation(
        self,
        *,
        ec_app_id: str,
        service_id: Optional[int] = None,
        remark: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：reject_invitation

        该接口用于拒绝商家关联申请。

        :param ec_app_id: 发起邀请的小店商家appid。
        :type ec_app_id: str
        :param service_id: 第三方服务商ServiceID。
        :type service_id: Optional[int]
        :param remark: 第三方服务商备注信息，应清晰说明具体的调用场景。
        :type remark: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-relation/api_reject_invitation.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/reject_invitation",
            json=RejectInvitationRequest(
                ec_appid=ec_app_id, service_id=service_id, remark=remark
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
