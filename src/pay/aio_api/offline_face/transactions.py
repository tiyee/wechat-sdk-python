# Generated from src/pay/api/offline_face/transactions.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON, PayResource, segment
from wechat_sdk.pay.models.offline_face.transactions import (
    GetOrderParams,
    GetOrderResponse,
    PayRequest,
    PayResponse,
)


class TransactionsAPI(PayResource):
    @renamed_keywords(sub_mchid="sub_mch_id", sub_appid="sub_app_id")
    @validate_request
    async def pay(
        self,
        *,
        auth_code: str,
        sub_mch_id: str,
        amount: JSON,
        scene_info: JSON,
        description: str,
        attach: str,
        out_trade_no: str,
        business: JSON,
        sub_app_id: Optional[str] = None,
        goods_tag: Optional[str] = None,
        settle_info: Optional[JSON] = None,
    ) -> PayResponse:
        """接口英文名：POST /v3/offlineface/transactions

        该接口用于按校园刷脸凭据扣款。

        :param auth_code: 微信刷脸 SDK 返回的扣款凭证。
        :type auth_code: str
        :param sub_mch_id: 子商户商户号。
        :type sub_mch_id: str
        :param amount: 订单金额对象，total（int）为总金额，单位分；currency（str）填写 "CNY"。
        :type amount: JSON
        :param scene_info: 终端场景对象，device_ip（str）为发起交易的设备 IP。
        :type scene_info: JSON
        :param description: 商品信息。
        :type description: str
        :param attach: 商品附加信息。
        :type attach: str
        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :param business: business_product_id（int）为项目类型，2 表示 K12，11 表示企业团餐。
            business_scene_id（int）按项目填写：K12 的 3、4、5、6 分别为食堂、超市、校医院和测试；团餐的 124、125、126 分别为测试、企业食堂和腾讯食堂。
        :type business: JSON
        :param sub_app_id: 子商户公众号appid。
        :type sub_app_id: Optional[str]
        :param goods_tag: 优惠标记。
        :type goods_tag: Optional[str]
        :param settle_info: 结算配置对象，可用 profit_sharing（bool）指定是否分账。
        :type settle_info: Optional[JSON]
        :returns: PayResponse 对象，包含 sp_app_id、sp_mch_id、sub_app_id、sub_mch_id 等字段。
        :rtype: PayResponse

        https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "POST",
            "/v3/offlineface/transactions",
            json=PayRequest(
                auth_code=auth_code,
                sp_appid=self.client._require_credential("app_id"),
                sp_mchid=self.client.merchant.mchid,
                sub_mchid=sub_mch_id,
                amount=amount,
                scene_info=scene_info,
                description=description,
                attach=attach,
                out_trade_no=out_trade_no,
                business=business,
                sub_appid=sub_app_id,
                goods_tag=goods_tag,
                settle_info=settle_info,
            ).to_payload(),
            result_processor=response_parser(PayResponse),
        )

    @renamed_keywords(sub_mchid="sub_mch_id")
    @validate_request
    async def get_order(
        self,
        *,
        out_trade_no: str,
        sub_mch_id: str,
        business_product_id: int,
    ) -> GetOrderResponse:
        """接口英文名：GET /v3/offlineface/transactions/out-trade-no/{out_trade_no}

        该接口用于查询校园刷脸交易。

        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :param sub_mch_id: 子商户商户号。
        :type sub_mch_id: str
        :param business_product_id: 平台产品ID。
        :type business_product_id: int
        :returns: GetOrderResponse 对象，包含 sp_app_id、sp_mch_id、sub_app_id、sub_mch_id 等字段。
        :rtype: GetOrderResponse

        https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "GET",
            f"/v3/offlineface/transactions/out-trade-no/{segment(out_trade_no)}",
            params=parse_query(
                GetOrderParams,
                {
                    "sp_mchid": self.client.merchant.mchid,
                    "sub_mchid": sub_mch_id,
                    "business_product_id": business_product_id,
                },
            ),
            result_processor=response_parser(GetOrderResponse),
        )
