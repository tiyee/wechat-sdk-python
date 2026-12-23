"""微信支付 V2 企业红包的数据模型."""

from typing import Optional, Union

from pydantic import Field, model_validator

from .....core.models import BaseResponse
from .._request import V2Request, XMLPositiveInteger


class SendRedPackRequest(V2Request):
    """发放红包的请求参数.

    Attributes:
        mch_bill_no: 商户订单号。协议字段为 mch_billno。
        re_open_id: 用户openid。协议字段为 re_openid。
        total_amount: 付款金额。
        total_num: 红包发放总人数。
        send_name: 商户名称。
        wishing: 红包祝福语。
        client_ip: Ip地址。
        act_name: 活动名称。
        remark: 备注。
    """

    mch_bill_no: str = Field(
        alias="mch_billno", min_length=1, description="商户订单号。"
    )
    re_open_id: str = Field(alias="re_openid", min_length=1, description="用户openid。")
    total_amount: XMLPositiveInteger = Field(description="付款金额。")
    total_num: XMLPositiveInteger = Field(description="红包发放总人数。")
    send_name: str = Field(min_length=1, description="商户名称。")
    wishing: str = Field(min_length=1, description="红包祝福语。")
    client_ip: str = Field(min_length=1, description="Ip地址。")
    act_name: str = Field(min_length=1, description="活动名称。")
    remark: str = Field(min_length=1, description="备注。")


class GetHbInfoRequest(V2Request):
    """查询红包记录的请求参数.

    Attributes:
        mch_bill_no: 商户订单号。协议字段为 mch_billno。
        bill_type: 订单类型。
    """

    mch_bill_no: str = Field(
        alias="mch_billno", min_length=1, description="商户订单号。"
    )
    bill_type: str = Field(min_length=1, description="订单类型。")


class SendWorkWxRedPackRequest(V2Request):
    """向企业成员发放企业红包的请求参数.

    Attributes:
        mch_bill_no: 商户生成的红包订单号，用于标识本次发放。协议字段为 mch_billno。
        re_open_id: 领取红包的员工在应用下的 OpenID。协议字段为 re_openid。
        total_amount: 本次红包的金额，单位为分。
        wishing: 向领取红包的员工展示的祝福语。
        act_name: 此次发放款项的项目名称。
        remark: 发放红包的备注信息。
        sender_name: 个人名义发放时使用的发送者名称，与 agent_id 互斥。
        agent_id: 企业应用名义发放时使用的应用 ID。协议字段为 agentid。
        scene_id: 红包场景，金额低于 100 分或高于 20000 分时必填。
    """

    mch_bill_no: str = Field(
        alias="mch_billno",
        min_length=1,
        description="商户生成的红包订单号，用于标识本次发放。",
    )
    re_open_id: str = Field(
        alias="re_openid", min_length=1, description="领取红包的员工在应用下的 OpenID。"
    )
    total_amount: XMLPositiveInteger = Field(description="本次红包的金额，单位为分。")
    wishing: str = Field(min_length=1, description="向领取红包的员工展示的祝福语。")
    act_name: str = Field(min_length=1, description="此次发放款项的项目名称。")
    remark: str = Field(min_length=1, description="发放红包的备注信息。")
    sender_name: Optional[str] = Field(
        None, description="个人名义发放时使用的发送者名称，与 agent_id 互斥。"
    )
    agent_id: Optional[Union[int, str]] = Field(
        None, alias="agentid", description="企业应用名义发放时使用的应用 ID。"
    )
    scene_id: Optional[str] = Field(
        None, description="红包场景，金额低于 100 分或高于 20000 分时必填。"
    )

    @model_validator(mode="after")
    def check_red_pack(self):
        """校验企业红包发放参数.

        Returns:
            通过校验的 SendWorkWxRedPackRequest 实例。
        """
        if self.sender_name is not None and self.agent_id is not None:
            raise ValueError("sender_name and agent_id are mutually exclusive")
        if (
            not 100 <= int(self.total_amount) <= 20000
            and not (self.scene_id or "").strip()
        ):
            raise ValueError("scene_id is required outside the 100–20000 fen range")
        return self


class QueryWorkWxRedPackRequest(V2Request):
    """查询企业红包订单的领取状态的请求参数.

    Attributes:
        mch_bill_no: 商户生成的红包订单号，用于标识本次发放。协议字段为 mch_billno。
    """

    mch_bill_no: str = Field(
        alias="mch_billno",
        min_length=1,
        description="商户生成的红包订单号，用于标识本次发放。",
    )


class SendRedPackResponse(BaseResponse):
    """发放红包的响应数据.

    Attributes:
        return_code: 返回状态码。
        return_msg: 返回信息。
        result_code: 业务结果。
        err_code: 错误代码。
        err_code_des: 错误代码描述。
        mch_bill_no: 商户订单号。协议字段为 mch_billno。
        mch_id: 商户号。
        wx_app_id: 公众账号appid。协议字段为 wxappid。
        re_open_id: 用户openid。协议字段为 re_openid。
        total_amount: 付款金额。
        send_list_id: 微信单号。协议字段为 send_listid。
    """

    return_code: str = Field(description="返回状态码")
    return_msg: Optional[str] = Field(None, description="返回信息")
    result_code: str = Field(description="业务结果")
    err_code: Optional[str] = Field(None, description="错误代码")
    err_code_des: Optional[str] = Field(None, description="错误代码描述")
    mch_bill_no: str = Field(alias="mch_billno", description="商户订单号")
    mch_id: str = Field(description="商户号")
    wx_app_id: str = Field(alias="wxappid", description="公众账号appid")
    re_open_id: str = Field(alias="re_openid", description="用户openid")
    total_amount: str = Field(description="付款金额")
    send_list_id: Optional[str] = Field(
        None, alias="send_listid", description="微信单号"
    )


class GetHbInfoHbList(BaseResponse):
    """红包领取记录条目.

    Attributes:
        open_id: 领取红包的Openid。协议字段为 openid。
        amount: 金额。
        rcv_time: 接收时间。
    """

    open_id: str = Field(alias="openid", description="领取红包的Openid")
    amount: str = Field(description="金额")
    rcv_time: str = Field(description="接收时间")


class GetHbInfoResponse(BaseResponse):
    """查询红包记录的响应数据.

    Attributes:
        return_code: 返回状态码。
        return_msg: 返回信息。
        result_code: 业务结果。
        err_code: 错误代码。
        err_code_des: 错误代码描述。
        mch_bill_no: 商户订单号。协议字段为 mch_billno。
        mch_id: 商户号。
        detail_id: 红包单号。
        status: 红包状态。
        send_type: 发放类型。
        hb_type: 红包类型。
        total_num: 红包个数。
        total_amount: 红包金额。
        reason: 失败原因。
        send_time: 红包发送时间。
        refund_time: 红包退款时间。
        refund_amount: 红包退款金额。
        wishing: 祝福语。
        remark: 活动描述。
        act_name: 活动名称。
        hb_list: 红包领取记录。协议字段为 hblist。
    """

    return_code: str = Field(description="返回状态码")
    return_msg: Optional[str] = Field(None, description="返回信息")
    result_code: str = Field(description="业务结果")
    err_code: Optional[str] = Field(None, description="错误代码")
    err_code_des: Optional[str] = Field(None, description="错误代码描述")
    mch_bill_no: str = Field(alias="mch_billno", description="商户订单号")
    mch_id: str = Field(description="商户号")
    detail_id: str = Field(description="红包单号")
    status: str = Field(description="红包状态")
    send_type: str = Field(description="发放类型")
    hb_type: str = Field(description="红包类型")
    total_num: str = Field(description="红包个数")
    total_amount: str = Field(description="红包金额")
    reason: Optional[str] = Field(None, description="失败原因")
    send_time: str = Field(description="红包发送时间")
    refund_time: Optional[str] = Field(None, description="红包退款时间")
    refund_amount: Optional[str] = Field(None, description="红包退款金额")
    wishing: Optional[str] = Field(None, description="祝福语")
    remark: Optional[str] = Field(None, description="活动描述")
    act_name: Optional[str] = Field(None, description="活动名称")
    hb_list: Optional[list[GetHbInfoHbList]] = Field(
        None, alias="hblist", description="红包领取记录"
    )


class WorkRedPackQueryResponse(BaseResponse):
    """查询企业红包订单的领取状态的响应数据.

    Attributes:
        mch_bill_no: 商户红包订单号。协议字段为 mch_billno。
        detail_id: 微信红包单号。
        status: 红包状态。
    """

    mch_bill_no: str = Field(alias="mch_billno", description="商户红包订单号")
    detail_id: str = Field(description="微信红包单号")
    status: str = Field(description="红包状态")


WorkRedpackQueryResponse = WorkRedPackQueryResponse
