# Generated from src/work/api/kf/customer.py by tools/generate_aio_api.py.
"""企业微信客服接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.kf.customer import (
    BatchGetBody,
    BatchGetResponse,
    CancelUpgradeServiceBody,
    GetUpgradeServiceConfigResponse,
    UpgradeServiceBody,
)
from .. import WorkAPI


class CustomerAPI(WorkAPI):
    """企业微信客服接口."""

    async def batch_get(self, **fields: Unpack[BatchGetBody]) -> BatchGetResponse:
        """接口英文名：batchget.

        该接口用于获取客户基础信息。

        Args:
            **fields (Unpack[BatchGetBody]): 必填参数为 external_user_id_list。按 BatchGetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchGetResponse: 包含 customer_list、invalid_external_user_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95159
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/customer/batchget",
            json=self._checked_body(BatchGetBody, fields),
            result_processor=response_parser(BatchGetResponse),
        )

    async def cancel_upgrade_service(
        self, **fields: Unpack[CancelUpgradeServiceBody]
    ) -> StatusResponse:
        """接口英文名：cancel_upgrade_service.

        该接口用于为客户取消推荐。

        Args:
            **fields (Unpack[CancelUpgradeServiceBody]): 必填参数为 open_kf_id、external_user_id。按 CancelUpgradeServiceBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94674
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/customer/cancel_upgrade_service",
            json=self._checked_body(CancelUpgradeServiceBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_upgrade_service_config(self) -> GetUpgradeServiceConfigResponse:
        """接口英文名：get_upgrade_service_config.

        该接口用于获取配置的专员与客户群。

        Returns:
            GetUpgradeServiceConfigResponse: 包含 member_range、group_chat_range。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94674
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/kf/customer/get_upgrade_service_config",
            result_processor=response_parser(GetUpgradeServiceConfigResponse),
        )

    async def upgrade_service(
        self, **fields: Unpack[UpgradeServiceBody]
    ) -> StatusResponse:
        """接口英文名：upgrade_service.

        该接口用于为客户升级为专员或客户群服务。

        Args:
            **fields (Unpack[UpgradeServiceBody]): 必填参数为 open_kf_id、external_user_id、type。按 UpgradeServiceBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94674
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/customer/upgrade_service",
            json=self._checked_body(UpgradeServiceBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    batchget = batch_get
