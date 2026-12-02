# Generated from src/pay/api/fund_app/mch_transfer/user_confirm_authorization.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON, PayResource, segment
from wechat_sdk.pay.models.fund_app.mch_transfer.user_confirm_authorization import (
    CloseResponse,
    CreateAuthorizationRequest,
    CreateAuthorizationResponse,
    GetAuthorizationParams,
    GetAuthorizationResponse,
)


class UserConfirmAuthorizationAPI(PayResource):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def create_authorization(
        self,
        *,
        out_authorization_no: str,
        open_id: str,
        transfer_scene_id: str,
        user_display_name: str,
        user_recv_perception: Optional[str] = None,
        authorization_notify_url: str,
        scene_info: Optional[JSON] = None,
    ) -> CreateAuthorizationResponse:
        """接口英文名：POST /v3/fund-app/mch-transfer/user-confirm-authorization

        该接口用于发起免确认收款授权。

        :param out_authorization_no: 商户侧授权单号。
        :type out_authorization_no: str
        :param open_id: 收款用户OpenID。
        :type open_id: str
        :param transfer_scene_id: 转账场景ID。
        :type transfer_scene_id: str
        :param user_display_name: 用户展示名称。
        :type user_display_name: str
        :param user_recv_perception: 用户收款感知。
        :type user_recv_perception: Optional[str]
        :param authorization_notify_url: 授权结果通知地址。
        :type authorization_notify_url: str
        :param scene_info: 场景信息。

            - client_ip（str，用户终端IP）
            - device_id（str，用户设备ID）
            - device_type（str，用户设备类型）

        :type scene_info: Optional[JSON]
        :returns: CreateAuthorizationResponse 对象，包含 out_authorization_no、state、create_time、package_info。
        :rtype: CreateAuthorizationResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4015901167.md
        """
        return await self._arequest(
            "POST",
            "/v3/fund-app/mch-transfer/user-confirm-authorization",
            json=CreateAuthorizationRequest(
                out_authorization_no=out_authorization_no,
                appid=self.client._require_credential("app_id"),
                openid=open_id,
                transfer_scene_id=transfer_scene_id,
                user_display_name=user_display_name,
                user_recv_perception=user_recv_perception,
                authorization_notify_url=authorization_notify_url,
                scene_info=scene_info,
            ).to_payload(),
            result_processor=response_parser(CreateAuthorizationResponse),
        )

    @validate_request
    async def get_authorization(
        self,
        *,
        out_authorization_no: str,
        is_display_authorization: Optional[bool] = None,
    ) -> GetAuthorizationResponse:
        """接口英文名：GET /v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{out_authorization_no}

        该接口用于商户单号查询授权结果。

        :param out_authorization_no: 商户侧授权单号。
        :type out_authorization_no: str
        :param is_display_authorization: 是否展示用户授权信息。
        :type is_display_authorization: Optional[bool]
        :returns: GetAuthorizationResponse 对象，包含 out_authorization_no、open_id、user_display_name、authorization_id 等字段。
        :rtype: GetAuthorizationResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4014399423.md
        """
        return await self._arequest(
            "GET",
            f"/v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{segment(out_authorization_no)}",
            params=parse_query(
                GetAuthorizationParams,
                {"is_display_authorization": is_display_authorization},
            ),
            result_processor=response_parser(GetAuthorizationResponse),
        )

    @validate_request
    async def close(self, *, out_authorization_no: str) -> CloseResponse:
        """接口英文名：POST /v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{out_authorization_no}/close

        该接口用于解除免确认收款授权。

        :param out_authorization_no: 商户侧授权单号。
        :type out_authorization_no: str
        :returns: CloseResponse 对象，包含 out_authorization_no、open_id、user_display_name、authorization_id 等字段。
        :rtype: CloseResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4015653811.md
        """
        return await self._arequest(
            "POST",
            f"/v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{segment(out_authorization_no)}/close",
            result_processor=response_parser(CloseResponse),
        )
