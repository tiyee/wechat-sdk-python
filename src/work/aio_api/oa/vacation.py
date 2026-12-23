# Generated from src/work/api/oa/vacation.py by tools/generate_aio_api.py.
"""企业微信办公假期接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.oa.vacation import (
    GetCorpConfResponse,
    GetUserVacationQuotaBody,
    GetUserVacationQuotaResponse,
    SetOneUserQuotaBody,
)
from .. import WorkAPI


class VacationAPI(WorkAPI):
    """企业微信办公假期接口."""

    async def get_corp_conf(self) -> GetCorpConfResponse:
        """接口英文名：getcorpconf.

        该接口用于获取企业假期管理配置。

        Returns:
            GetCorpConfResponse: 包含 lists。

        Notes:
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
        """接口英文名：getuservacationquota.

        该接口用于获取成员假期余额。

        Args:
            **fields (Unpack[GetUserVacationQuotaBody]): 必填参数为 user_id。按 GetUserVacationQuotaBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserVacationQuotaResponse: 包含 lists。

        Notes:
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
        """接口英文名：setoneuserquota.

        该接口用于修改成员假期余额。

        Args:
            **fields (Unpack[SetOneUserQuotaBody]): 必填参数为 user_id、vacation_id、left_duration、time_attr。按 SetOneUserQuotaBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
