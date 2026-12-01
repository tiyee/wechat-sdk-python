from typing import Annotated, Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
    max_utf8_bytes,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class PreviewOrder(RequestFields, total=False):
    order_id: Optional[Annotated[str, max_utf8_bytes(512)]]
    custom_remark: Optional[Annotated[str, max_utf8_bytes(1024)]]


class GetContactSender(BaseResponse):
    name: Optional[str] = Field(None, description="用户姓名")
    tel: Optional[str] = Field(None, description="座机号码")
    mobile: Optional[str] = Field(None, description="手机号码")
    address: Optional[str] = Field(None, description="地址，已经将省市区信息合并")


class GetContactReceiver(BaseResponse):
    name: Optional[str] = Field(None, description="用户姓名")
    tel: Optional[str] = Field(None, description="座机号码")
    mobile: Optional[str] = Field(None, description="手机号码")
    address: Optional[str] = Field(None, description="地址，已经将省市区信息合并")


class GetContactResponse(BaseResponse):
    waybill_id: Optional[str] = Field(None, description="运单 ID")
    sender: Optional[GetContactSender] = Field(None, description="发件人信息")
    receiver: Optional[GetContactReceiver] = Field(None, description="收件人信息")


class PreviewTemplateResponse(BaseResponse):
    waybill_id: Optional[str] = Field(None, description="运单 ID")
    rendered_waybill_template: Optional[str] = Field(
        None, description="渲染后的面单 HTML 文件（已经过 Base64 编码）"
    )


class GetContactRequest(BaseRequest):
    token: str = Field(description="商户侧下单事件中推送的 Token 字段。")
    waybill_id: str = Field(description="运单 ID。")


class PreviewTemplateRequest(BaseRequest):
    waybill_id: str = Field(description="运单 ID。")
    waybill_template: str = Field(
        description="面单 HTML 模板内容（需经 Base64 编码）。"
    )
    waybill_data: str = Field(description="面单数据。")
    custom: RequestObject[PreviewOrder] = Field(
        description="商户下单数据，格式是商户侧下单addOrder 接口中的请求体。"
    )


class ScatterGetBillRequest(BaseRequest):
    date: str = Field(description="下载对账单的时间，格式为YYYYMMDD。")
    type: str = Field(
        description="下载对账单的类型 ALL-所以账单 SUCCESS-成功支付账单 REFUND-退款账单。"
    )


class ScatterDeliveryCancelRequest(BaseRequest):
    token: str = Field(description="商户侧下单事件中推送的 Token 字段。")
    reason: str = Field(description="取消的原因。")


class ScatterDeliveryRefundRequest(BaseRequest):
    token: str = Field(description="下单时的Token字段。")
    fee: int = Field(description="退款金额，单位分。")


class ScatterUpdateComplainResultRequest(BaseRequest):
    token: str = Field(description="商户侧下单事件中推送的 Token 字段。")
    waybill_id: str = Field(description="运单 ID。")
    result: str = Field(description="处理结果。")
    desc: str = Field(description="处理结果说明。")


class ScatterUpdateOrderFeeRequest(BaseRequest):
    token: str = Field(description="商户侧下单事件中推送的 Token 字段。")
    waybill_id: str = Field(description="运单 ID。")
    need_pay: int = Field(
        description="是否需要用户在线支付， 0不需要，1需要，2需要(支付分)。"
    )
    fee: int = Field(
        description="需要支付的金额（一般等于original_fee，如有优惠则填最终需要支付的金额），单位分。"
    )
    original_fee: int = Field(
        description="原价（base_fee+insured_fee+other_fee），单位分。"
    )
    base_fee: int = Field(description="运费，单位分。")
    insured_fee: Optional[int] = Field(None, description="保价费，单位分。")
    other_fee: Optional[int] = Field(None, description="其他费用，单位分。")
    remark: Optional[int] = Field(None, description="其他费用备注。")
    pay_goods_name: Optional[str] = Field(
        None, description="商品名称（对应微信支付商品详情页上的商品名称）。"
    )


class ScatterUpdateOrderStatusRequest(BaseRequest):
    token: str = Field(description="商户侧下单事件中推送的Token字段。")
    waybill_id: Optional[str] = Field(None, description="运单ID。")
    action_time: int = Field(description="轨迹变化Unix时间戳。")
    action_type: int = Field(
        description="轨迹变化类型，与普通单保持一致，参见附录action_type定义。"
    )
    action_msg: str = Field(
        description="轨迹变化具体信息说明，展示在快递轨迹详情页中。"
    )
    pickup_courier_name: str = Field(description="取件员姓名。")
    pickup_courier_phone: str = Field(description="取件员电话。")
    delivery_courier_name: str = Field(description="派件员姓名。")
    delivery_courier_phone: str = Field(description="派件员电话。")


class UpdateBusinessRequest(BaseRequest):
    shop_app_id: str = Field(
        description="商户的小程序AppID，即审核商户事件中的 ShopAppID。"
    )
    biz_id: str = Field(description="商户账户。")
    result_code: int = Field(description="审核结果，0 表示审核通过，其他表示审核失败。")
    result_msg: Optional[str] = Field(
        None, description="审核错误原因，仅 result_code 不等于 0 时需要设置。"
    )


class UpdatePathRequest(BaseRequest):
    token: str = Field(description="商户侧下单事件中推送的 Token 字段。")
    waybill_id: str = Field(description="运单 ID。")
    action_time: int = Field(description="轨迹变化 Unix 时间戳。")
    action_type: int = Field(description="轨迹变化类型，详情见下文。")
    action_msg: str = Field(
        description="轨迹变化具体信息说明，展示在快递轨迹详情页中。"
    )
