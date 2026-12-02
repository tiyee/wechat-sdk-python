# Generated from src/work/api/external_contact/customer_acquisition_app.py by tools/generate_aio_api.py.
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.external_contact.customer_acquisition_app import (
    GetPermitResponse,
)


class CustomerAcquisitionAppAPI(WorkAPI):
    async def get_permit(self) -> GetPermitResponse:
        """接口英文名：get_permit

        该接口用于获取客户可建联成员。

        自建应用、代开发应用暂不支持此接口。

        :returns: GetPermitResponse 对象，保留微信返回的业务字段。
        :rtype: GetPermitResponse

        https://developer.work.weixin.qq.com/document/path/101146
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/customer_acquisition_app/get_permit",
            unsupported=("self-built", "customized"),
            result_processor=response_parser(GetPermitResponse),
        )
