# Generated from src/miniapp/api/virtual_payment/goods.py by tools/generate_aio_api.py.
from typing import List, Optional

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.request import JSON, parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.models.virtual_payment.goods import (
    QueryPublishGoodsRequest,
    QueryPublishGoodsResponse,
    QueryUploadGoodsRequest,
    QueryUploadGoodsResponse,
    StartPublishGoodsRequest,
    StartUploadGoodsRequest,
)
from wechat_sdk.miniapp.models.virtual_payment.signatures import PaymentSignatureParams

from ._base import VirtualPaymentGroupAPI


class GoodsAPI(VirtualPaymentGroupAPI):
    @validate_request
    async def query_publish_goods(
        self,
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> QueryPublishGoodsResponse:
        """接口英文名：query_publish_goods

        该接口用于查询批量发布道具任务。

        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryPublishGoodsResponse 对象，包含 publish_item、status。
        :rtype: QueryPublishGoodsResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_publish_goods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_publish_goods.md
        """
        return await self._xpay(
            "/xpay/query_publish_goods",
            QueryPublishGoodsRequest(env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(QueryPublishGoodsResponse),
        )

    @validate_request
    async def query_upload_goods(
        self,
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> QueryUploadGoodsResponse:
        """接口英文名：query_upload_goods

        该接口用于查询批量上传道具任务。

        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: QueryUploadGoodsResponse 对象，包含 upload_item、status。
        :rtype: QueryUploadGoodsResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_upload_goods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_upload_goods.md
        """
        return await self._xpay(
            "/xpay/query_upload_goods",
            QueryUploadGoodsRequest(env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(QueryUploadGoodsResponse),
        )

    @validate_request
    async def start_publish_goods(
        self,
        publish_item: List[JSON],
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：start_publish_goods

        该接口用于启动批量发布道具任务。

        :param publish_item: 发布的商品列表。
            每个元素使用以下字段。

            - id（str，道具id，添加到开发环境时传的道具id）

        :type publish_item: List[JSON]
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_publish_goods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_publish_goods.md
        """
        return await self._xpay(
            "/xpay/start_publish_goods",
            StartPublishGoodsRequest(publish_item=publish_item, env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def start_upload_goods(
        self,
        upload_item: List[JSON],
        env: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：start_upload_goods

        该接口用于批量上传道具。

        :param upload_item: 上传的商品列表。
            每个元素使用以下字段。

            - id（str）
            - name（str）
            - price（数值，道具单价，单位分，需要大于0）
            - remark（str）
            - item_url（str，道具图片的url地址，当前仅支持jpg,png等格式）

        :type upload_item: List[JSON]
        :param env: 0-正式环境 1-沙箱环境。
        :type env: int
        :param pay_sig: 支付签名。
        :type pay_sig: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_upload_goods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_start_upload_goods.md
        """
        return await self._xpay(
            "/xpay/start_upload_goods",
            StartUploadGoodsRequest(upload_item=upload_item, env=env).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )
