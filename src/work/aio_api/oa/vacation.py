# Generated from src/work/api/oa/vacation.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.oa.vacation import (
    GetCorpConfResponse,
    GetUserVacationQuotaBody,
    GetUserVacationQuotaResponse,
    SetOneUserQuotaBody,
)


class VacationAPI(WorkAPI):
    async def get_corp_conf(self) -> GetCorpConfResponse:
        """接口英文名：getcorpconf

        该接口用于获取企业假期管理配置。

        :returns: GetCorpConfResponse 对象，保留微信返回的业务字段。
        :rtype: GetCorpConfResponse

        https://developer.work.weixin.qq.com/document/path/93375
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/oa/vacation/getcorpconf",
            result_processor=response_parser(GetCorpConfResponse),
        )

    async def get_user_vacation_quota(
        self, **fields: Unpack[GetUserVacationQuotaBody]
    ) -> GetUserVacationQuotaResponse:
        """接口英文名：getuservacationquota

        该接口用于获取成员假期余额。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserVacationQuotaBody]
        :returns: GetUserVacationQuotaResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserVacationQuotaResponse

        https://developer.work.weixin.qq.com/document/path/93376
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/vacation/getuservacationquota",
            json=self._checked_body(GetUserVacationQuotaBody, fields),
            result_processor=response_parser(GetUserVacationQuotaResponse),
        )

    async def set_one_user_quota(
        self, **fields: Unpack[SetOneUserQuotaBody]
    ) -> StatusResponse:
        """接口英文名：setoneuserquota

        该接口用于修改成员假期余额。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetOneUserQuotaBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93377
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/vacation/setoneuserquota",
            json=self._checked_body(SetOneUserQuotaBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    getcorpconf = get_corp_conf
    getuservacationquota = get_user_vacation_quota
    setoneuserquota = set_one_user_quota
