# Generated from src/work/api/external_contact/customer_acquisition_app.py by tools/generate_aio_api.py.
"""企业微信客户联系获客应用接口."""

from ....core.responses import response_parser
from ...models.external_contact.customer_acquisition_app import (
    GetPermitResponse,
)
from .. import WorkAPI


class CustomerAcquisitionAppAPI(WorkAPI):
    """企业微信客户联系获客应用接口."""

    async def get_permit(self) -> GetPermitResponse:
        """接口英文名：get_permit.

        该接口用于获取客户可建联成员。

        自建应用、代开发应用暂不支持此接口。

        Returns:
            GetPermitResponse: 包含 user_list、department_list、tag_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101146
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/customer_acquisition_app/get_permit",
            unsupported=("self-built", "customized"),
            result_processor=response_parser(GetPermitResponse),
        )
