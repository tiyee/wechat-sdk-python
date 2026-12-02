# Generated from src/work/api/kf/customer.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.kf.customer import (
    BatchGetBody,
    BatchGetResponse,
    CancelUpgradeServiceBody,
    GetUpgradeServiceConfigResponse,
    UpgradeServiceBody,
)


class CustomerAPI(WorkAPI):
    async def batch_get(self, **fields: Unpack[BatchGetBody]) -> BatchGetResponse:
        """接口英文名：batchget

        该接口用于获取客户基础信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchGetBody]
        :returns: BatchGetResponse 对象，保留微信返回的业务字段。
        :rtype: BatchGetResponse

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
        """接口英文名：cancel_upgrade_service

        该接口用于为客户取消推荐。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelUpgradeServiceBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94674
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/customer/cancel_upgrade_service",
            json=self._checked_body(CancelUpgradeServiceBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_upgrade_service_config(self) -> GetUpgradeServiceConfigResponse:
        """接口英文名：get_upgrade_service_config

        该接口用于获取配置的专员与客户群。

        :returns: GetUpgradeServiceConfigResponse 对象，保留微信返回的业务字段。
        :rtype: GetUpgradeServiceConfigResponse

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
        """接口英文名：upgrade_service

        该接口用于为客户升级为专员或客户群服务。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpgradeServiceBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94674
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/customer/upgrade_service",
            json=self._checked_body(UpgradeServiceBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    batchget = batch_get
