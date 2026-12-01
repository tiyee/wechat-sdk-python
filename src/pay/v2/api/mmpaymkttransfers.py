from typing import Any, Callable, Union, overload

import httpx

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import fields
from wechat_sdk.pay.v2._resource import DecodedT, ResultT, V2Resource
from wechat_sdk.pay.v2.models.mmpaymkttransfers import (
    GetHbInfoResponse,
    SendRedPackResponse,
)


class MmPayMktTransfersAPI(V2Resource):
    @overload
    def send_red_pack(
        self,
        *,
        mch_billno: str,
        re_openid: str,
        total_amount: Union[int, str],
        total_num: Union[int, str],
        send_name: str,
        wishing: str,
        client_ip: str,
        act_name: str,
        remark: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    def send_red_pack(
        self,
        *,
        mch_billno: str,
        re_openid: str,
        total_amount: Union[int, str],
        total_num: Union[int, str],
        send_name: str,
        wishing: str,
        client_ip: str,
        act_name: str,
        remark: str,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    def send_red_pack(
        self,
        *,
        mch_billno: str,
        re_openid: str,
        total_amount: Union[int, str],
        total_num: Union[int, str],
        send_name: str,
        wishing: str,
        client_ip: str,
        act_name: str,
        remark: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    def send_red_pack(
        self,
        *,
        mch_billno: str,
        re_openid: str,
        total_amount: Union[int, str],
        total_num: Union[int, str],
        send_name: str,
        wishing: str,
        client_ip: str,
        act_name: str,
        remark: str,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> SendRedPackResponse: ...

    @validate_request
    def send_red_pack(
        self,
        *,
        mch_billno: str,
        re_openid: str,
        total_amount: Union[int, str],
        total_num: Union[int, str],
        send_name: str,
        wishing: str,
        client_ip: str,
        act_name: str,
        remark: str,
        **options: Any,
    ) -> Union[SendRedPackResponse, ResultT, DecodedT]:
        """接口英文名：POST /mmpaymkttransfers/sendredpack

        该接口用于发放红包。

        :param mch_billno: 商户订单号。
        :type mch_billno: str
        :param re_openid: 用户openid。
        :type re_openid: str
        :param total_amount: 付款金额。
        :type total_amount: Union[int, str]
        :param total_num: 红包发放总人数。
        :type total_num: Union[int, str]
        :param send_name: 商户名称。
        :type send_name: str
        :param wishing: 红包祝福语。
        :type wishing: str
        :param client_ip: Ip地址。
        :type client_ip: str
        :param act_name: 活动名称。
        :type act_name: str
        :param remark: 备注。
        :type remark: str
        :param options: 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。
        :type options: Any
        :returns: 默认返回 SendRedPackResponse 对象，包含 mch_billno、wxappid、re_openid、total_amount 等字段。自定义处理时返回最后一个回调的结果。
        :rtype: Union[SendRedPackResponse, ResultT, DecodedT]

        https://pay.weixin.qq.com/doc/v2/merchant/4011974053.md
        """
        return self._call(
            "/mmpaymkttransfers/sendredpack",
            fields(
                mch_billno=mch_billno,
                re_openid=re_openid,
                total_amount=total_amount,
                total_num=total_num,
                send_name=send_name,
                wishing=wishing,
                client_ip=client_ip,
                act_name=act_name,
                remark=remark,
                **options,
            ),
            default_processor=response_parser(SendRedPackResponse),
        )

    @overload
    def get_hb_info(
        self,
        *,
        mch_billno: str,
        bill_type: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    def get_hb_info(
        self,
        *,
        mch_billno: str,
        bill_type: str,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    def get_hb_info(
        self,
        *,
        mch_billno: str,
        bill_type: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    def get_hb_info(
        self,
        *,
        mch_billno: str,
        bill_type: str,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> GetHbInfoResponse: ...

    @validate_request
    def get_hb_info(
        self, *, mch_billno: str, bill_type: str, **options: Any
    ) -> Union[GetHbInfoResponse, ResultT, DecodedT]:
        """接口英文名：POST /mmpaymkttransfers/gethbinfo

        该接口用于查询红包记录。

        :param mch_billno: 商户订单号。
        :type mch_billno: str
        :param bill_type: 订单类型。
        :type bill_type: str
        :param options: 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。
        :type options: Any
        :returns: 默认返回 GetHbInfoResponse 对象，包含 mch_billno、detail_id、status、send_type 等字段。自定义处理时返回最后一个回调的结果。
        :rtype: Union[GetHbInfoResponse, ResultT, DecodedT]

        https://pay.weixin.qq.com/doc/v2/merchant/4011981612.md
        """
        return self._call(
            "/mmpaymkttransfers/gethbinfo",
            fields(mch_billno=mch_billno, bill_type=bill_type, **options),
            default_processor=response_parser(GetHbInfoResponse),
        )
