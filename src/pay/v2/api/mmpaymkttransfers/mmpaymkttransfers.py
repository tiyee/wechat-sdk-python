from typing import Any, Callable, Optional, Union, overload

import httpx

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import fields
from wechat_sdk.pay.v2._resource import DecodedT, ResultT, V2Resource, xml_positive_int
from wechat_sdk.pay.v2.models.mmpaymkttransfers import (
    GetHbInfoResponse,
    SendRedPackResponse,
)
from wechat_sdk.pay.v2.models.mmpaymkttransfers.mmpaymkttransfers import (
    WorkRedpackQueryResponse,
)

from .promotion import PromotionAPI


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

    def _init_children(self):
        self.promotion = PromotionAPI(self.client)

    def sendworkwxredpack(
        self,
        *,
        mch_billno: str,
        re_openid: str,
        total_amount: Union[int, str],
        wishing: str,
        act_name: str,
        remark: str,
        sender_name: Optional[str] = None,
        agentid: Optional[Union[int, str]] = None,
        scene_id: Optional[str] = None,
        **options: Union[int, str],
    ) -> SendRedPackResponse:
        """接口英文名：sendworkwxredpack

        该接口用于向企业成员发放企业红包。

        :type mch_billno: str
        :type re_openid: str
        :type total_amount: Union[int, str]
        :type wishing: str
        :type act_name: str
        :type remark: str
        :param sender_name: 个人名义发放时使用的发送者名称，与 agentid 互斥。
        :type sender_name: Optional[str]
        :param agentid: 企业应用名义发放时使用的应用 ID。
        :type agentid: Optional[Union[int, str]]
        :param scene_id: 红包场景，金额低于 100 分或高于 20000 分时必填。
        :type scene_id: Optional[str]
        :type options: Union[int, str]
        :returns: SendRedPackResponse 对象，包含商户订单号、收款人和金额。
        :rtype: SendRedPackResponse

        https://developer.work.weixin.qq.com/document/path/90275
        """
        if sender_name == "":
            sender_name = None
        if agentid == "":
            agentid = None
        if sender_name is not None and agentid is not None:
            raise ValueError("sender_name and agentid are mutually exclusive")
        amount = xml_positive_int(total_amount, "total_amount")
        if not 100 <= amount <= 20000 and not (
            isinstance(scene_id, str) and scene_id.strip()
        ):
            raise ValueError("scene_id is required outside the 100–20000 fen range")
        return self._call(
            "/mmpaymkttransfers/sendworkwxredpack",
            dict(
                mch_billno=mch_billno,
                re_openid=re_openid,
                total_amount=total_amount,
                wishing=wishing,
                act_name=act_name,
                remark=remark,
                sender_name=sender_name,
                agentid=agentid,
                scene_id=scene_id,
                **options,
            ),
            default_processor=response_parser(SendRedPackResponse),
        )

    def queryworkwxredpack(self, *, mch_billno: str) -> WorkRedpackQueryResponse:
        """接口英文名：queryworkwxredpack

        该接口用于查询企业红包订单的领取状态。

        :type mch_billno: str
        :returns: WorkRedpackQueryResponse 对象，包含红包单号和状态。
        :rtype: WorkRedpackQueryResponse

        https://developer.work.weixin.qq.com/document/path/90276
        """
        return self._call(
            "/mmpaymkttransfers/queryworkwxredpack",
            {"mch_billno": mch_billno},
            default_processor=response_parser(WorkRedpackQueryResponse),
        )
