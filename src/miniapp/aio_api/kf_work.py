# Generated from src/miniapp/api/kf_work.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.kf_work import (
    BindKfWorkRequest,
    GetKfWorkBoundResponse,
    StatusResponse,
    UnbindKfWorkRequest,
)


class KfWorkAPI(MiniAppAPI):
    @renamed_keywords(corpid="corp_id")
    @validate_request
    async def bind_kf_work(self, corp_id: str) -> StatusResponse:
        """接口英文名：bindKfWork

        该接口用于绑定微信客服。

        :param corp_id: 企业ID，获取方式参考：术语说明-corpid。
        :type corp_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-work/api_bindkfwork.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-work/api_bindkfwork.md
        """
        return await self._arequest(
            "POST",
            "/customservice/work/bind",
            json=BindKfWorkRequest(corpid=corp_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_kf_work_bound(self) -> GetKfWorkBoundResponse:
        """接口英文名：getKfWorkBound

        该接口用于查询绑定情况。

        :returns: GetKfWorkBoundResponse 对象，包含 entity_name、corp_id、bind_time。
        :rtype: GetKfWorkBoundResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-work/api_getkfworkbound.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-work/api_getkfworkbound.md
        """
        return await self._arequest(
            "GET",
            "/customservice/work/get",
            result_processor=response_parser(GetKfWorkBoundResponse),
        )

    @renamed_keywords(corpid="corp_id")
    @validate_request
    async def unbind_kf_work(self, corp_id: str) -> StatusResponse:
        """接口英文名：unbindKfWork

        该接口用于解除绑定微信客服。

        :param corp_id: 企业ID，获取方式参考：术语说明-corpid。
        :type corp_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-work/api_unbindkfwork.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-work/api_unbindkfwork.md
        """
        return await self._arequest(
            "POST",
            "/customservice/work/unbind",
            json=UnbindKfWorkRequest(corpid=corp_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
