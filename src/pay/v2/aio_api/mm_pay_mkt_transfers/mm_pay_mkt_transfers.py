# Generated from src/pay/v2/api/mm_pay_mkt_transfers/mm_pay_mkt_transfers.py by tools/generate_aio_api.py.
from typing import Any, Callable, Optional, Union, overload

import httpx

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ...._resource import fields
from ..._resource import (
    DecodedT,
    ResultT,
    V2Resource,
    xml_positive_int,
)
from ...models.mm_pay_mkt_transfers import (
    GetHbInfoResponse,
    SendRedPackResponse,
)
from ...models.mm_pay_mkt_transfers.mm_pay_mkt_transfers import (
    WorkRedPackQueryResponse,
)
from .promotion import PromotionAPI


class MmPayMktTransfersAPI(V2Resource):
    @overload
    async def send_red_pack(
        self,
        *,
        mch_bill_no: str,
        re_open_id: str,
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
    async def send_red_pack(
        self,
        *,
        mch_bill_no: str,
        re_open_id: str,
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
    async def send_red_pack(
        self,
        *,
        mch_bill_no: str,
        re_open_id: str,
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
    async def send_red_pack(
        self,
        *,
        mch_bill_no: str,
        re_open_id: str,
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

    @renamed_keywords(mch_billno="mch_bill_no", re_openid="re_open_id")
    @validate_request
    async def send_red_pack(
        self,
        *,
        mch_bill_no: str,
        re_open_id: str,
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

        :param mch_bill_no: 商户订单号。
        :type mch_bill_no: str
        :param re_open_id: 用户openid。
        :type re_open_id: str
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
        :returns: 默认返回 SendRedPackResponse 对象，包含 mch_bill_no、wx_app_id、re_open_id、total_amount 等字段。自定义处理时返回最后一个回调的结果。
        :rtype: Union[SendRedPackResponse, ResultT, DecodedT]

        https://pay.weixin.qq.com/doc/v2/merchant/4011974053.md
        """
        return await self._call(
            "/mmpaymkttransfers/sendredpack",
            fields(
                mch_billno=mch_bill_no,
                re_openid=re_open_id,
                total_amount=total_amount,
                total_num=total_num,
                send_name=send_name,
                wishing=wishing,
                client_ip=client_ip,
                act_name=act_name,
                remark=remark,
                **options,
            ),
            asynchronous=True,
            default_processor=response_parser(SendRedPackResponse),
        )

    @overload
    async def get_hb_info(
        self,
        *,
        mch_bill_no: str,
        bill_type: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def get_hb_info(
        self,
        *,
        mch_bill_no: str,
        bill_type: str,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def get_hb_info(
        self,
        *,
        mch_bill_no: str,
        bill_type: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def get_hb_info(
        self,
        *,
        mch_bill_no: str,
        bill_type: str,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> GetHbInfoResponse: ...

    @renamed_keywords(mch_billno="mch_bill_no")
    @validate_request
    async def get_hb_info(
        self, *, mch_bill_no: str, bill_type: str, **options: Any
    ) -> Union[GetHbInfoResponse, ResultT, DecodedT]:
        """接口英文名：POST /mmpaymkttransfers/gethbinfo

        该接口用于查询红包记录。

        :param mch_bill_no: 商户订单号。
        :type mch_bill_no: str
        :param bill_type: 订单类型。
        :type bill_type: str
        :param options: 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。
        :type options: Any
        :returns: 默认返回 GetHbInfoResponse 对象，包含 mch_bill_no、detail_id、status、send_type 等字段。自定义处理时返回最后一个回调的结果。
        :rtype: Union[GetHbInfoResponse, ResultT, DecodedT]

        https://pay.weixin.qq.com/doc/v2/merchant/4011981612.md
        """
        return await self._call(
            "/mmpaymkttransfers/gethbinfo",
            fields(mch_billno=mch_bill_no, bill_type=bill_type, **options),
            asynchronous=True,
            default_processor=response_parser(GetHbInfoResponse),
        )

    def _init_children(self):
        self.promotion = PromotionAPI(self.client)

    @renamed_keywords(
        mch_billno="mch_bill_no", re_openid="re_open_id", agentid="agent_id"
    )
    async def send_work_wx_red_pack(
        self,
        *,
        mch_bill_no: str,
        re_open_id: str,
        total_amount: Union[int, str],
        wishing: str,
        act_name: str,
        remark: str,
        sender_name: Optional[str] = None,
        agent_id: Optional[Union[int, str]] = None,
        scene_id: Optional[str] = None,
        **options: Union[int, str],
    ) -> SendRedPackResponse:
        """接口英文名：sendworkwxredpack

        该接口用于向企业成员发放企业红包。

        :param mch_bill_no: 商户生成的红包订单号，用于标识本次发放。
        :type mch_bill_no: str
        :param re_open_id: 领取红包的员工在应用下的 OpenID。
        :type re_open_id: str
        :param total_amount: 本次红包的金额，单位为分。
        :type total_amount: Union[int, str]
        :param wishing: 向领取红包的员工展示的祝福语。
        :type wishing: str
        :param act_name: 此次发放款项的项目名称。
        :type act_name: str
        :param remark: 发放红包的备注信息。
        :type remark: str
        :param sender_name: 个人名义发放时使用的发送者名称，与 agent_id 互斥。
        :type sender_name: Optional[str]
        :param agent_id: 企业应用名义发放时使用的应用 ID。
        :type agent_id: Optional[Union[int, str]]
        :param scene_id: 红包场景，金额低于 100 分或高于 20000 分时必填。
        :type scene_id: Optional[str]
        :param options: 按微信支付 V2 协议字段名传入的其他业务参数。
        :type options: Union[int, str]
        :returns: SendRedPackResponse 对象，包含商户订单号、收款人和金额。
        :rtype: SendRedPackResponse

        https://developer.work.weixin.qq.com/document/path/90275
        """
        if sender_name == "":
            sender_name = None
        if agent_id == "":
            agent_id = None
        if sender_name is not None and agent_id is not None:
            raise ValueError("sender_name and agent_id are mutually exclusive")
        amount = xml_positive_int(total_amount, "total_amount")
        if not 100 <= amount <= 20000 and not (
            isinstance(scene_id, str) and scene_id.strip()
        ):
            raise ValueError("scene_id is required outside the 100–20000 fen range")
        return await self._call(
            "/mmpaymkttransfers/sendworkwxredpack",
            dict(
                mch_billno=mch_bill_no,
                re_openid=re_open_id,
                total_amount=total_amount,
                wishing=wishing,
                act_name=act_name,
                remark=remark,
                sender_name=sender_name,
                agentid=agent_id,
                scene_id=scene_id,
                **options,
            ),
            asynchronous=True,
            default_processor=response_parser(SendRedPackResponse),
        )

    @renamed_keywords(mch_billno="mch_bill_no")
    async def query_work_wx_red_pack(
        self, *, mch_bill_no: str
    ) -> WorkRedPackQueryResponse:
        """接口英文名：queryworkwxredpack

        该接口用于查询企业红包订单的领取状态。

        :param mch_bill_no: 商户生成的红包订单号，用于标识本次发放。
        :type mch_bill_no: str
        :returns: WorkRedPackQueryResponse 对象，包含红包单号和状态。
        :rtype: WorkRedPackQueryResponse

        https://developer.work.weixin.qq.com/document/path/90276
        """
        return await self._call(
            "/mmpaymkttransfers/queryworkwxredpack",
            {"mch_billno": mch_bill_no},
            asynchronous=True,
            default_processor=response_parser(WorkRedPackQueryResponse),
        )

    sendworkwxredpack = send_work_wx_red_pack
    queryworkwxredpack = query_work_wx_red_pack
