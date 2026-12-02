# Generated from src/miniapp/api/city_service/elder_medical.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.city_service.elder_medical import (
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


class ElderMedicalAPI(MiniAppAPI):
    @renamed_keywords(
        wxmed_authcode="wx_med_auth_code", wxmed_auth_code="wx_med_auth_code"
    )
    @validate_request
    async def city_service_get_med_real_name(
        self, app_id: str, open_id: str, wx_med_auth_code: str
    ) -> CityServiceGetMedRealNameResponse:
        """接口英文名：cityservice_getmedrealname

        该接口用于查询用户实名API。

        :param app_id: 业务方appid。
        :type app_id: str
        :param open_id: 微信用户openid。
        :type open_id: str
        :param wx_med_auth_code: 实名信息code，对应url中的wxmed_authcode，有效期10分钟。
        :type wx_med_auth_code: str
        :returns: CityServiceGetMedRealNameResponse 对象，包含 cipher_real_name、cipher_algorithm、key_version、app_id 等字段。
        :rtype: CityServiceGetMedRealNameResponse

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
        """接口英文名：cityservice_getmsgrelation

        该接口用于查询用户是否开通。

        :param business_id: 业务id，长辈就医业务填130。
        :type business_id: str
        :param open_id: 微信用户openid。
        :type open_id: str
        :returns: CityServiceGetMsgRelationResponse 对象中的 is_subscribed 表示是否订阅。
        :rtype: CityServiceGetMsgRelationResponse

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
        """接口英文名：intp_eldermed_gethospnoticelist

        该接口用于查询所有公告。

        :param app_id: 业务方公众号的appid。
        :type app_id: str
        :param notice_type: 公告类型。
        :type notice_type: int
        :returns: IntpElderMedGetHospNoticeListResponse 对象，包含 notice_list、preview_open_id。
        :rtype: IntpElderMedGetHospNoticeListResponse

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
        """接口英文名：intp_eldermed_publichopsnotice

        该接口用于正式发布公告。

        :param app_id: 业务方公众号的appid。
        :type app_id: str
        :param notice_type: 公告类型。
        :type notice_type: int
        :param notice_id: 公告ID。
        :type notice_id: int
        :returns: IntpElderMedPublicHopsNoticeResponse 对象中的 notice_id 表示公告ID。
        :rtype: IntpElderMedPublicHopsNoticeResponse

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
        """接口英文名：previewHopsNotice

        该接口用于公告草稿预览设置。

        :param app_id: 业务方公众号的appid。
        :type app_id: str
        :param notice_type: 公告类型。
        :type notice_type: int
        :param notice_id: 公告ID。
        :type notice_id: str
        :param preview_username: 可以预览公告的微信号。
        :type preview_username: str
        :param operation: 操作类型。
        :type operation: int
        :returns: PreviewHopsNoticeResponse 对象中的 notice_id 表示草稿ID。
        :rtype: PreviewHopsNoticeResponse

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
        """接口英文名：sethopsnotice

        该接口用于添加公告草稿。

        :param app_id: 业务方公众号的appid。
        :type app_id: str
        :param notice_type: 公告类型。
        :type notice_type: int
        :param notice_content: 公告内容，长度限制3000个字符，支持富文本，图片用标签的方式嵌入富文本内，具体可看下文。
        :type notice_content: str
        :param notice_id: 公告ID，不传notice_id则新增一条草稿，传notice_id不新增，会覆盖指定草稿的内容。
        :type notice_id: Optional[int]
        :returns: SetHopsNoticeResponse 对象中的 notice_id 表示草稿ID。
        :rtype: SetHopsNoticeResponse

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
