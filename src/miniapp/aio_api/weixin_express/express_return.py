# Generated from src/miniapp/api/weixin_express/express_return.py by tools/generate_aio_api.py.
from typing import List, Optional

from wechat_sdk.core.request import JSON, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.weixin_express.express_return import (
    AddReturnIdRequest,
    AddReturnIdResponse,
    GetReturnIdRequest,
    GetReturnIdResponse,
    StatusResponse,
    UnbindReturnIdRequest,
)


class ExpressReturnAPI(MiniAppAPI):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def add_return_id(
        self,
        shop_order_id: str,
        biz_addr: JSON,
        open_id: str,
        order_path: str,
        goods_list: List[JSON],
        order_price: int,
        wx_pay_id: str,
        *,
        user_addr: Optional[JSON] = None,
    ) -> AddReturnIdResponse:
        """接口英文名：addReturnId

        该接口用于创建退货ID。

        :param shop_order_id: 商家内部系统使用的退货编号。
        :type shop_order_id: str
        :param biz_addr: 商家退货地址。

            - name（str，发/收件人姓名，不超过64字节）
            - tel（str，发/收件人座机号码，若不填写则必须填写 mobile，不超过32字节）
            - mobile（str，发/收件人手机号码，若不填写则必须填写 tel，不超过32字节）
            - company（str，发/收件人公司名称，不超过64字节）
            - post_code（str，发/收件人邮编，不超过10字节）
            - country（str，发/收件人国家，不超过64字节）
            - province（str）
            - city（str）
            - area（str）
            - address（str）

        :type biz_addr: JSON
        :param open_id: 退货用户的openid。
        :type open_id: str
        :param order_path: 退货订单在商家小程序的path。
        :type order_path: str
        :param goods_list: 退货商品list，一个元素为对象的数组,结构如下↓ 如投保时已传入订单商品信息，则以投保时传入的为准。
            每个元素使用以下字段。

            - name（str，退货商品的名称）
            - url（str，退货商品图片的url）

        :type goods_list: List[JSON]
        :param order_price: 退货订单的价格。
        :type order_price: int
        :param wx_pay_id: 填写已投保的微信支付单号。
        :type wx_pay_id: str
        :param user_addr: 用户购物时的收货地址。

            - name（str，发/收件人姓名，不超过64字节）
            - tel（str，发/收件人座机号码，若不填写则必须填写 mobile，不超过32字节）
            - mobile（str，发/收件人手机号码，若不填写则必须填写 tel，不超过32字节）
            - company（str，发/收件人公司名称，不超过64字节）
            - post_code（str，发/收件人邮编，不超过10字节）
            - country（str，发/收件人国家，不超过64字节）
            - province（str）
            - city（str）
            - area（str）
            - address（str）

        :type user_addr: Optional[JSON]
        :returns: AddReturnIdResponse 对象中的 return_id 表示退货ID。
        :rtype: AddReturnIdResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-return/api_addreturnid.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-return/api_addreturnid.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/no_worry_return/add",
            json=AddReturnIdRequest(
                shop_order_id=shop_order_id,
                biz_addr=biz_addr,
                user_addr=user_addr,
                openid=open_id,
                order_path=order_path,
                goods_list=goods_list,
                order_price=order_price,
                wx_pay_id=wx_pay_id,
            ).to_payload(),
            result_processor=response_parser(AddReturnIdResponse),
        )

    @validate_request
    async def get_return_id(self, return_id: str) -> GetReturnIdResponse:
        """接口英文名：getReturnId

        该接口用于查询退货ID状态。

        :param return_id: 退货ID。
        :type return_id: str
        :returns: GetReturnIdResponse 对象，包含 status、waybill_id、order_status、delivery_id 等字段。
        :rtype: GetReturnIdResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-return/api_getreturnid.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-return/api_getreturnid.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/no_worry_return/get",
            json=GetReturnIdRequest(return_id=return_id).to_payload(),
            result_processor=response_parser(GetReturnIdResponse),
        )

    @validate_request
    async def unbind_return_id(self, return_id: str) -> StatusResponse:
        """接口英文名：unbindReturnId

        该接口用于解绑退货ID。

        :param return_id: 退货ID。
        :type return_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-return/api_unbindreturnid.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-return/api_unbindreturnid.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/delivery/no_worry_return/unbind",
            json=UnbindReturnIdRequest(return_id=return_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
