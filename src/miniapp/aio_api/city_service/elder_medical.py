# Generated from src/miniapp/api/city_service/elder_medical.py by tools/generate_aio_api.py.
"""小程序城市服务适老就医接口."""

from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.city_service.elder_medical import (
    CityServiceGetMedRealNameRequest,
    CityServiceGetMedRealNameResponse,
    CityServiceGetMsgRelationRequest,
    CityServiceGetMsgRelationResponse,
    IntpElderMedGetHospNoticeListRequest,
    IntpElderMedGetHospNoticeListResponse,
    IntpElderMedPublicHopsNoticeRequest,
    IntpElderMedPublicHopsNoticeResponse,
    PreviewHopsNoticeRequest,
    PreviewHopsNoticeResponse,
    SetHopsNoticeRequest,
    SetHopsNoticeResponse,
)
from .._base import MiniAppAPI


class ElderMedicalAPI(MiniAppAPI):
    """小程序城市服务适老就医接口."""

    @renamed_keywords(
        wxmed_authcode="wx_med_auth_code", wxmed_auth_code="wx_med_auth_code"
    )
    @validate_request
    async def city_service_get_med_real_name(
        self, app_id: str, open_id: str, wx_med_auth_code: str
    ) -> CityServiceGetMedRealNameResponse:
        """接口英文名：cityservice_getmedrealname.

        该接口用于查询用户实名API。

        Args:
            app_id (str): 业务方appid。
            open_id (str): 微信用户openid。
            wx_med_auth_code (str): 实名信息code，对应url中的wxmed_authcode，有效期10分钟。

        Returns:
            CityServiceGetMedRealNameResponse: 包含 cipher_real_name、cipher_algorithm、key_version、app_id 等字段。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_cityservice_getmedrealname.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_cityservice_getmedrealname.md
        """
        return await self._arequest(
            "POST",
            "/cityservice/getmedrealname",
            json=CityServiceGetMedRealNameRequest(
                app_id=app_id, open_id=open_id, wxmed_authcode=wx_med_auth_code
            ).to_payload(),
            result_processor=response_parser(CityServiceGetMedRealNameResponse),
        )

    @validate_request
    async def city_service_get_msg_relation(
        self, business_id: str, open_id: str
    ) -> CityServiceGetMsgRelationResponse:
        """接口英文名：cityservice_getmsgrelation.

        该接口用于查询用户是否开通。

        Args:
            business_id (str): 业务id，长辈就医业务填130。
            open_id (str): 微信用户openid。

        Returns:
            CityServiceGetMsgRelationResponse: is_subscribed 表示是否订阅。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_cityservice_getmsgrelation.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_cityservice_getmsgrelation.md
        """
        return await self._arequest(
            "POST",
            "/cityservice/getmsgrelation",
            json=CityServiceGetMsgRelationRequest(
                business_id=business_id, open_id=open_id
            ).to_payload(),
            result_processor=response_parser(CityServiceGetMsgRelationResponse),
        )

    @validate_request
    async def intp_elder_med_get_hosp_notice_list(
        self, app_id: str, notice_type: int
    ) -> IntpElderMedGetHospNoticeListResponse:
        """接口英文名：intp_eldermed_gethospnoticelist.

        该接口用于查询所有公告。

        Args:
            app_id (str): 业务方公众号的appid。
            notice_type (int): 公告类型。

        Returns:
            IntpElderMedGetHospNoticeListResponse: 包含 notice_list、preview_open_id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_intp_eldermed_gethospnoticelist.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_intp_eldermed_gethospnoticelist.md
        """
        return await self._arequest(
            "POST",
            "/intp/eldermedical/gethospnoticelist",
            json=IntpElderMedGetHospNoticeListRequest(
                app_id=app_id, notice_type=notice_type
            ).to_payload(),
            result_processor=response_parser(IntpElderMedGetHospNoticeListResponse),
        )

    @validate_request
    async def intp_elder_med_public_hops_notice(
        self, app_id: str, notice_type: int, notice_id: int
    ) -> IntpElderMedPublicHopsNoticeResponse:
        """接口英文名：intp_eldermed_publichopsnotice.

        该接口用于正式发布公告。

        Args:
            app_id (str): 业务方公众号的appid。
            notice_type (int): 公告类型。
            notice_id (int): 公告ID。

        Returns:
            IntpElderMedPublicHopsNoticeResponse: notice_id 表示公告ID。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_intp_eldermed_publichopsnotice.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_intp_eldermed_publichopsnotice.md
        """
        return await self._arequest(
            "POST",
            "/intp/eldermedical/publichopsnotice",
            json=IntpElderMedPublicHopsNoticeRequest(
                app_id=app_id, notice_type=notice_type, notice_id=notice_id
            ).to_payload(),
            result_processor=response_parser(IntpElderMedPublicHopsNoticeResponse),
        )

    @validate_request
    async def preview_hops_notice(
        self,
        app_id: str,
        notice_type: int,
        notice_id: str,
        preview_username: str,
        operation: int,
    ) -> PreviewHopsNoticeResponse:
        """接口英文名：previewHopsNotice.

        该接口用于公告草稿预览设置。

        Args:
            app_id (str): 业务方公众号的appid。
            notice_type (int): 公告类型。
            notice_id (str): 公告ID。
            preview_username (str): 可以预览公告的微信号。
            operation (int): 操作类型。

        Returns:
            PreviewHopsNoticeResponse: notice_id 表示草稿ID。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_previewhopsnotice.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_previewhopsnotice.md
        """
        return await self._arequest(
            "POST",
            "/intp/eldermedical/previewhopsnotice",
            json=PreviewHopsNoticeRequest(
                app_id=app_id,
                notice_type=notice_type,
                notice_id=notice_id,
                preview_username=preview_username,
                operation=operation,
            ).to_payload(),
            result_processor=response_parser(PreviewHopsNoticeResponse),
        )

    @validate_request
    async def set_hops_notice(
        self,
        app_id: str,
        notice_type: int,
        notice_content: str,
        *,
        notice_id: Optional[int] = None,
    ) -> SetHopsNoticeResponse:
        """接口英文名：sethopsnotice.

        该接口用于新建就医公告草稿，或按 notice_id 覆盖指定草稿。

        Args:
            app_id (str): 业务方公众号的appid。
            notice_type (int): 公告类型。
            notice_content (str): 公告内容，长度限制3000个字符，支持富文本，图片用 img 标签嵌入，src 指定图片地址。
            notice_id (Optional[int]): 公告ID，不传notice_id则新增一条草稿，传notice_id不新增，会覆盖指定草稿的内容。

        Returns:
            SetHopsNoticeResponse: notice_id 表示草稿ID。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_sethopsnotice.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/elderMedical/api_sethopsnotice.md
        """
        return await self._arequest(
            "POST",
            "/intp/eldermedical/sethopsnotice",
            json=SetHopsNoticeRequest(
                app_id=app_id,
                notice_type=notice_type,
                notice_content=notice_content,
                notice_id=notice_id,
            ).to_payload(),
            result_processor=response_parser(SetHopsNoticeResponse),
        )
