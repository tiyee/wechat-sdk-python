from typing import Annotated, List, Optional, Union

from pydantic import Field, model_validator

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
    max_utf8_bytes,
)
from ....core.models import StatusResponse as StatusResponse


class DetailListFields(RequestFields, total=False):
    goods_name: Optional[str]
    goods_img_url: Optional[str]
    goods_desc: Optional[str]


class ShopFields(RequestFields, total=False):
    wxa_path: Optional[str]
    img_url: Optional[str]
    goods_name: Optional[str]
    goods_count: Optional[JSONNumber]
    detail_list: Optional[DetailListFields]


class InsuredFields(RequestFields, total=False):
    use_insured: Optional[JSONNumber]
    insured_value: Optional[JSONNumber]


class ServiceFields(RequestFields, total=False):
    service_type: Optional[JSONNumber]
    service_name: Optional[str]


class OrderListFields(RequestFields, total=False):
    order_id: Optional[str]
    delivery_id: Optional[str]
    waybill_id: Optional[str]


class WaybillAddress(RequestFields, total=False):
    name: Optional[Annotated[str, max_utf8_bytes(64)]]
    tel: Optional[Annotated[str, max_utf8_bytes(32)]]
    mobile: Optional[Annotated[str, max_utf8_bytes(32)]]
    company: Optional[Annotated[str, max_utf8_bytes(64)]]
    post_code: Optional[Annotated[str, max_utf8_bytes(10)]]
    country: Optional[Annotated[str, max_utf8_bytes(64)]]


class WaybillCargo(RequestFields, total=False):
    count: Annotated[Optional[int], Field(default=1)]


class AddOrderWaybillData(BaseResponse):
    key: Optional[str] = Field(None, description="运单信息 key")
    value: Optional[str] = Field(None, description="运单信息 value")


class AddOrderResponse(BaseResponse):
    order_id: Optional[str] = Field(None, description="订单ID，下单成功时返回")
    waybill_id: Optional[str] = Field(None, description="运单ID，下单成功时返回")
    delivery_result_code: Optional[JSONNumber] = Field(
        None, alias="delivery_resultcode", description="快递侧错误码，下单失败时返回"
    )
    delivery_result_msg: Optional[str] = Field(
        None, alias="delivery_resultmsg", description="快递侧错误信息，下单失败时返回"
    )
    waybill_data: Optional[list[AddOrderWaybillData]] = Field(
        None, description="运单信息，下单成功时返回"
    )


class BatchGetOrderOrderList(BaseResponse):
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="错误码"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="错误信息")
    print_html: Optional[str] = Field(None, description="运单 html 的 BASE64 结果")
    waybill_data: Optional[list[AddOrderWaybillData]] = Field(
        None, description="运单信息"
    )
    order_id: Optional[str] = Field(None, description="订单ID")
    delivery_id: Optional[str] = Field(None, description="快递公司ID")
    waybill_id: Optional[str] = Field(None, description="运单号")
    order_status: Optional[int] = Field(None, description="运单状态, 0正常，1取消")


class BatchGetOrderResponse(BaseResponse):
    order_list: Optional[list[BatchGetOrderOrderList]] = Field(
        None, description="运单列表"
    )


class CancelOrderResponse(BaseResponse):
    delivery_result_code: Optional[JSONNumber] = Field(
        None, alias="delivery_resultcode", description="运力返回的错误码"
    )
    delivery_result_msg: Optional[str] = Field(
        None, alias="delivery_resultmsg", description="运力返回的错误信息"
    )


class GetAllAccountListServiceType(BaseResponse):
    service_type: Optional[int] = Field(None, description="服务类型")
    service_name: Optional[str] = Field(None, description="服务类型名称")


class GetAllAccountList(BaseResponse):
    biz_id: Optional[str] = Field(None, description="快递公司客户编码")
    delivery_id: Optional[str] = Field(None, description="快递公司ID")
    create_time: Optional[int] = Field(None, description="账号绑定时间")
    update_time: Optional[int] = Field(None, description="账号更新时间")
    status_code: Optional[int] = Field(None, description="绑定状态")
    alias: Optional[str] = Field(None, description="账号别名")
    remark_wrong_msg: Optional[str] = Field(
        None, description="账号绑定失败的错误信息（EMS审核结果）"
    )
    remark_content: Optional[str] = Field(
        None, description="账号绑定时的备注内容（提交EMS审核需要）"
    )
    quota_num: Optional[int] = Field(None, description="电子面单余额")
    quota_update_time: Optional[int] = Field(None, description="电子面单余额更新时间")
    service_type: Optional[list[GetAllAccountListServiceType]] = Field(
        None, description="该绑定帐号支持的服务类型"
    )


class GetAllAccountResponse(BaseResponse):
    count: Optional[int] = Field(None, description="账号数量")
    list: Optional[List[GetAllAccountList]] = Field(None, description="账号列表")


class GetAllDeliveryData(BaseResponse):
    delivery_id: Optional[str] = Field(None, description="快递公司 ID")
    delivery_name: Optional[str] = Field(None, description="快递公司名称")
    can_use_cash: Optional[JSONNumber] = Field(
        None, description="是否支持散单, 1表示支持"
    )
    can_get_quota: Optional[JSONNumber] = Field(
        None, description="是否支持查询面单余额, 1表示支持"
    )
    service_type: Optional[list[GetAllAccountListServiceType]] = Field(
        None, description="支持的服务类型"
    )
    cash_biz_id: Optional[str] = Field(
        None, description="散单对应的bizid，当can_use_cash=1时有效"
    )


class GetAllDeliveryResponse(BaseResponse):
    count: Optional[int] = Field(None, description="快递公司数量")
    data: Optional[list[GetAllDeliveryData]] = Field(
        None, description="快递公司信息列表"
    )


class GetOrderResponse(BaseResponse):
    print_html: Optional[str] = Field(None, description="运单 html 的 BASE64 结果")
    waybill_data: Optional[list[AddOrderWaybillData]] = Field(
        None, description="运单信息"
    )
    order_id: Optional[str] = Field(None, description="订单ID")
    delivery_id: Optional[str] = Field(None, description="快递公司ID")
    waybill_id: Optional[str] = Field(None, description="运单号")
    order_status: Optional[int] = Field(None, description="运单状态, 0正常，1取消")


class GetPathPathItemList(BaseResponse):
    action_time: Optional[int] = Field(None, description="轨迹节点 Unix 时间戳")
    action_type: Optional[int] = Field(None, description="轨迹节点类型，详情见下文")
    action_msg: Optional[str] = Field(None, description="轨迹节点详情")


class GetPathResponse(BaseResponse):
    open_id: Optional[str] = Field(None, alias="openid", description="用户openid")
    delivery_id: Optional[str] = Field(None, description="快递公司 ID")
    waybill_id: Optional[str] = Field(None, description="运单 ID")
    path_item_num: Optional[int] = Field(None, description="轨迹节点数量")
    path_item_list: Optional[list[GetPathPathItemList]] = Field(
        None, description="轨迹节点列表"
    )


class GetPrinterResponse(BaseResponse):
    count: Optional[int] = Field(None, description="打印员数量")
    open_id: Optional[list[str]] = Field(
        None, alias="openid", description="打印员openid"
    )
    tag_id_list: Optional[list[str]] = Field(
        None, alias="tagid_list", description="tagid列表"
    )


class GetQuotaResponse(BaseResponse):
    quota_num: Optional[int] = Field(None, description="电子面单余额")


class AddOrderRequest(BaseRequest):
    order_id: Annotated[str, max_utf8_bytes(512)] = Field(
        description="订单ID，须保证全局唯一，不超过512字节。"
    )
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="用户openid，当add_source=2时无需填写（不发送物流服务通知）。",
    )
    delivery_id: str = Field(description="快递公司ID，参见getAllDelivery。")
    biz_id: str = Field(description="快递客户编码或者现付编码。")
    custom_remark: Optional[Annotated[str, max_utf8_bytes(1024)]] = Field(
        None, description='快递备注信息，比如"易碎物品"，不超过1024字节。'
    )
    tag_id: Optional[int] = Field(
        None,
        alias="tagid",
        description="订单标签id，用于平台型小程序区分平台上的入驻方，tagid须与入驻方账号一一对应，非平台型小程序无需填写该字段。",
    )
    add_source: int = Field(
        description="订单来源，0为小程序订单，2为App或H5订单，填2则不发送物流服务通知。"
    )
    wx_app_id: Optional[str] = Field(
        None,
        alias="wx_appid",
        description="App或H5的appid，add_source=2时必填，需和开通了物流助手的小程序绑定同一open帐号。",
    )
    sender: RequestObject[WaybillAddress] = Field(description="发件人信息。")
    receiver: RequestObject[WaybillAddress] = Field(description="收件人信息。")
    cargo: RequestObject[WaybillCargo] = Field(
        description="包裹信息，将传递给快递公司。"
    )
    shop: RequestObject[ShopFields] = Field(
        description="商品信息，会展示到物流服务通知和电子面单中。"
    )
    insured: RequestObject[InsuredFields] = Field(description="保价信息。")
    service: RequestObject[ServiceFields] = Field(description="服务类型。")
    expect_time: Optional[int] = Field(
        None, description="Unix 时间戳, 单位秒，顺丰必须传。"
    )
    take_mode: Optional[int] = Field(
        0,
        description="分单策略，【0：线下网点签约，1：总部签约结算】，不传默认线下网点签约。",
    )

    @model_validator(mode="after")
    def _require_open_id(self):
        if self.add_source != 2 and self.open_id is None:
            raise ValueError("open_id is required unless add_source is 2")
        return self


class BatchGetOrderRequest(BaseRequest):
    order_list: List[RequestObject[OrderListFields]] = Field(
        max_length=100, description="订单列表, 最多不能超过100个。"
    )


class BindAccountRequest(BaseRequest):
    type: str = Field(description="bind表示绑定，unbind表示解除绑定。")
    biz_id: str = Field(description="快递公司客户编码。")
    delivery_id: str = Field(description="快递公司ID。")
    password: Optional[str] = Field(None, description="快递公司客户密码。")
    remark_content: Optional[str] = Field(
        None,
        description="备注内容（提交EMS审核需要） 格式要求： 电话：xxxxx 联系人：xxxxx 服务类型：xxxxx 发货地址：xxxx。",
    )


class CancelOrderRequest(BaseRequest):
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="用户openid，当add_source=2时无需填写（不发送物流服务通知）。",
    )
    delivery_id: str = Field(description="快递公司ID，参见getAllDelivery。")
    waybill_id: str = Field(description="运单ID。")
    order_id: str = Field(description="订单 ID，需保证全局唯一。")


class GetOrderRequest(BaseRequest):
    order_id: str = Field(description="订单 ID，需保证全局唯一。")
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="该参数仅在getOrder接口生效，batchGetOrder接口不生效。",
    )
    delivery_id: str = Field(
        description="快递公司ID，参见getAllDelivery, 必须和waybill_id对应。"
    )
    waybill_id: Optional[str] = Field(None, description="运单ID。")
    print_type: Optional[int] = Field(
        0, description="本次获取的打印面单类型：0 二联单（默认），1 一联单。"
    )


class GetPathRequest(BaseRequest):
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="用户openid，当add_source=2时无需填写（不发送物流服务通知）。",
    )
    delivery_id: str = Field(description="快递公司ID，参见getAllDelivery。")
    waybill_id: str = Field(description="运单ID。")
    order_id: Optional[str] = Field(None, description="订单标识。")


class GetQuotaRequest(BaseRequest):
    delivery_id: str = Field(description="快递公司ID，参见getAllDelivery。")
    biz_id: str = Field(description="快递公司客户编码。")


class TestUpdateOrderRequest(BaseRequest):
    biz_id: str = Field(description="商户id,需填test_biz_id。")
    order_id: str = Field(description="订单号。")
    delivery_id: str = Field(description="快递公司id,需填TEST。")
    waybill_id: str = Field(description="运单号。")
    action_time: int = Field(description="轨迹变化 Unix 时间戳。")
    action_type: int = Field(description="轨迹变化类型,详情查看下方其他说明。")
    action_msg: str = Field(description="轨迹变化具体信息说明,使用UTF-8编码。")


class UpdatePrinterRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="打印员 openid。")
    update_type: str = Field(description="更新类型。")
    tag_id_list: Optional[str] = Field(
        None,
        alias="tagid_list",
        description="用于平台型小程序设置入驻方的打印员面单打印权限。",
    )
