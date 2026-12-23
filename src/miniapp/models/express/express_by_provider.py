"""小程序快递服务商的数据模型."""

from typing import Annotated, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
    max_utf8_bytes,
)
from ....core.models import StatusResponse as StatusResponse


class PreviewOrder(RequestFields, total=False):
    """商户下单数据.

    Attributes:
        order_id: 订单 ID，UTF-8 编码后最多 512 字节。
        custom_remark: 自定义备注，UTF-8 编码后最多 1024 字节。
    """

    order_id: Optional[Annotated[str, max_utf8_bytes(512)]]
    custom_remark: Optional[Annotated[str, max_utf8_bytes(1024)]]


class GetContactSender(BaseResponse):
    """发件人信息.

    Attributes:
        name: 用户姓名。
        tel: 座机号码。
        mobile: 手机号码。
        address: 地址，已经将省市区信息合并。
    """

    name: Optional[str] = Field(None, description="用户姓名")
    tel: Optional[str] = Field(None, description="座机号码")
    mobile: Optional[str] = Field(None, description="手机号码")
    address: Optional[str] = Field(None, description="地址，已经将省市区信息合并")


class GetContactReceiver(BaseResponse):
    """收件人信息.

    Attributes:
        name: 用户姓名。
        tel: 座机号码。
        mobile: 手机号码。
        address: 地址，已经将省市区信息合并。
    """

    name: Optional[str] = Field(None, description="用户姓名")
    tel: Optional[str] = Field(None, description="座机号码")
    mobile: Optional[str] = Field(None, description="手机号码")
    address: Optional[str] = Field(None, description="地址，已经将省市区信息合并")


class GetContactResponse(BaseResponse):
    """获取面单联系人信息的响应数据.

    Attributes:
        waybill_id: 运单 ID。
        sender: 发件人信息。
        receiver: 收件人信息。
    """

    waybill_id: Optional[str] = Field(None, description="运单 ID")
    sender: Optional[GetContactSender] = Field(None, description="发件人信息")
    receiver: Optional[GetContactReceiver] = Field(None, description="收件人信息")


class PreviewTemplateResponse(BaseResponse):
    """预览面单模板的响应数据.

    Attributes:
        waybill_id: 运单 ID。
        rendered_waybill_template: 渲染后的面单 HTML 文件（已经过 Base64 编码）。
    """

    waybill_id: Optional[str] = Field(None, description="运单 ID")
    rendered_waybill_template: Optional[str] = Field(
        None, description="渲染后的面单 HTML 文件（已经过 Base64 编码）"
    )


class GetContactRequest(BaseRequest):
    """获取面单联系人信息的请求参数.

    Attributes:
        token: 商户侧下单事件中推送的 Token 字段。
        waybill_id: 运单 ID。
    """

    token: str = Field(description="商户侧下单事件中推送的 Token 字段。")
    waybill_id: str = Field(description="运单 ID。")


class PreviewTemplateRequest(BaseRequest):
    """预览面单模板的请求参数.

    Attributes:
        waybill_id: 运单 ID。
        waybill_template: 面单 HTML 模板内容（需经 Base64 编码）。
        waybill_data: 面单数据。
        custom: 商户下单数据，格式是商户侧下单addOrder 接口中的请求体。
    """

    waybill_id: str = Field(description="运单 ID。")
    waybill_template: str = Field(
        description="面单 HTML 模板内容（需经 Base64 编码）。"
    )
    waybill_data: str = Field(description="面单数据。")
    custom: RequestObject[PreviewOrder] = Field(
        description="商户下单数据，格式是商户侧下单addOrder 接口中的请求体。"
    )


class ScatterGetBillRequest(BaseRequest):
    """对账单下载的请求参数.

    Attributes:
        date: 下载对账单的时间，格式为YYYYMMDD。
        type: 下载对账单的类型 ALL-所以账单 SUCCESS-成功支付账单 REFUND-退款账单。
    """

    date: str = Field(description="下载对账单的时间，格式为YYYYMMDD。")
    type: str = Field(
        description="下载对账单的类型 ALL-所以账单 SUCCESS-成功支付账单 REFUND-退款账单。"
    )


class ScatterDeliveryCancelRequest(BaseRequest):
    """运力取消订单的请求参数.

    Attributes:
        token: 商户侧下单事件中推送的 Token 字段。
        reason: 取消的原因。
    """

    token: str = Field(description="商户侧下单事件中推送的 Token 字段。")
    reason: str = Field(description="取消的原因。")


class ScatterDeliveryRefundRequest(BaseRequest):
    """运力公司退款的请求参数.

    Attributes:
        token: 下单时的Token字段。
        fee: 退款金额，单位分。
    """

    token: str = Field(description="下单时的Token字段。")
    fee: int = Field(description="退款金额，单位分。")


class ScatterUpdateComplainResultRequest(BaseRequest):
    """运力返回用户投诉处理结果的请求参数.

    Attributes:
        token: 商户侧下单事件中推送的 Token 字段。
        waybill_id: 运单 ID。
        result: 处理结果。
        desc: 处理结果说明。
    """

    token: str = Field(description="商户侧下单事件中推送的 Token 字段。")
    waybill_id: str = Field(description="运单 ID。")
    result: str = Field(description="处理结果。")
    desc: str = Field(description="处理结果说明。")


class ScatterUpdateOrderFeeRequest(BaseRequest):
    """运力更新需支付的运费的请求参数.

    Attributes:
        token: 商户侧下单事件中推送的 Token 字段。
        waybill_id: 运单 ID。
        need_pay: 是否需要用户在线支付， 0不需要，1需要，2需要(支付分)。
        fee: 需要支付的金额（一般等于original_fee，如有优惠则填最终需要支付的金额），单位分。
        original_fee: 原价（base_fee+insured_fee+other_fee），单位分。
        base_fee: 运费，单位分。
        insured_fee: 保价费，单位分。
        other_fee: 其他费用，单位分。
        remark: 其他费用备注。
        pay_goods_name: 商品名称（对应微信支付商品详情页上的商品名称）。
    """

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
    """运力更新订单状态的请求参数.

    Attributes:
        token: 商户侧下单事件中推送的Token字段。
        waybill_id: 运单ID。
        action_time: 轨迹变化Unix时间戳。
        action_type: 轨迹变化类型，与普通单保持一致，参见附录action_type定义。
        action_msg: 轨迹变化具体信息说明，展示在快递轨迹详情页中。
        pickup_courier_name: 取件员姓名。
        pickup_courier_phone: 取件员电话。
        delivery_courier_name: 派件员姓名。
        delivery_courier_phone: 派件员电话。
    """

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
    """更新商户审核结果的请求参数.

    Attributes:
        shop_app_id: 商户的小程序AppID，即审核商户事件中的 ShopAppID。
        biz_id: 商户账户。
        result_code: 审核结果，0 表示审核通过，其他表示审核失败。
        result_msg: 审核错误原因，仅 result_code 不等于 0 时需要设置。
    """

    shop_app_id: str = Field(
        description="商户的小程序AppID，即审核商户事件中的 ShopAppID。"
    )
    biz_id: str = Field(description="商户账户。")
    result_code: int = Field(description="审核结果，0 表示审核通过，其他表示审核失败。")
    result_msg: Optional[str] = Field(
        None, description="审核错误原因，仅 result_code 不等于 0 时需要设置。"
    )


class UpdatePathRequest(BaseRequest):
    """更新运单轨迹的请求参数.

    Attributes:
        token: 商户侧下单事件中推送的 Token 字段。
        waybill_id: 运单 ID。
        action_time: 轨迹变化 Unix 时间戳。
        action_type: 轨迹变化类型，详情见下文。
        action_msg: 轨迹变化具体信息说明，展示在快递轨迹详情页中。
    """

    token: str = Field(description="商户侧下单事件中推送的 Token 字段。")
    waybill_id: str = Field(description="运单 ID。")
    action_time: int = Field(description="轨迹变化 Unix 时间戳。")
    action_type: int = Field(description="轨迹变化类型，详情见下文。")
    action_msg: str = Field(
        description="轨迹变化具体信息说明，展示在快递轨迹详情页中。"
    )
