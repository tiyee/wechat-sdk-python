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
            **fields (Unpack[BatchGetBody]): BatchGetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                external_user_id_list: 必填。external_userid列表可填充个数：1 ~ 100。
                    超过100个需分批调用，协议字段 external_userid_list。
                need_enter_session_context: 是否需要返回客户48小时内最后一次进入会话的上下文信息。0-不返回 1-返回。
                    默认不返回。

        Returns:
            BatchGetResponse: 包含 customer_list、invalid_external_user_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[CancelUpgradeServiceBody]): CancelUpgradeServiceBody 定义的关键字参数。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                external_user_id: 必填。微信客户的external_userid，协议字段 external_userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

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
            **fields (Unpack[UpgradeServiceBody]): UpgradeServiceBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                external_user_id: 必填。微信客户的external_userid，协议字段 external_userid。
                type: 必填。表示是升级到专员服务还是客户群服务。1:专员服务。2:客户群服务。
                member: 推荐的服务专员，type等于1时有效。可传 userid、wording。
                group_chat: 推荐的客户群，type等于2时有效，协议字段 groupchat。可传 chat_id、wording。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
