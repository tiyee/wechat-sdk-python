from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class SendRedPackResponse(BaseResponse):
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
    open_id: str = Field(alias="openid", description="领取红包的Openid")
    amount: str = Field(description="金额")
    rcv_time: str = Field(description="接收时间")


class GetHbInfoResponse(BaseResponse):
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
    mch_bill_no: str = Field(alias="mch_billno", description="商户红包订单号")
    detail_id: str = Field(description="微信红包单号")
    status: str = Field(description="红包状态")


WorkRedpackQueryResponse = WorkRedPackQueryResponse
