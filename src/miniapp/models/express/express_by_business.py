"""小程序快递商家的数据模型."""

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
    """明细列表中的单条记录.

    Attributes:
        goods_name: 商品名称。
        goods_img_url: 商品图片地址。
        goods_desc: 商品描述。
    """

    goods_name: Optional[str]
    goods_img_url: Optional[str]
    goods_desc: Optional[str]


class ShopFields(RequestFields, total=False):
    """商品信息.

    Attributes:
        wxa_path: 小程序页面路径。
        img_url: 图片地址。
        goods_name: 商品名称。
        goods_count: 商品总数。
        detail_list: 明细列表。
    """

    wxa_path: Optional[str]
    img_url: Optional[str]
    goods_name: Optional[str]
    goods_count: Optional[JSONNumber]
    detail_list: Optional[DetailListFields]


class InsuredFields(RequestFields, total=False):
    """保价信息.

    Attributes:
        use_insured: 是否保价，0 表示不保价，1 表示保价。
        insured_value: 保价金额，单位为分。
    """

    use_insured: Optional[JSONNumber]
    insured_value: Optional[JSONNumber]


class ServiceFields(RequestFields, total=False):
    """服务类型的字段.

    Attributes:
        service_type: 服务类型。
        service_name: 服务名称。
    """

    service_type: Optional[JSONNumber]
    service_name: Optional[str]


class OrderListFields(RequestFields, total=False):
    """批量查询中的单个物流订单.

    Attributes:
        order_id: 订单 ID，需保证全局唯一。
        delivery_id: 配送服务商 ID。
        waybill_id: 运单号。
    """

    order_id: Optional[str]
    delivery_id: Optional[str]
    waybill_id: Optional[str]


class WaybillAddress(RequestFields, total=False):
    """发件人信息.

    Attributes:
        name: 名称，UTF-8 编码后最多 64 字节。
        tel: 电话，UTF-8 编码后最多 32 字节。
        mobile: 手机号，UTF-8 编码后最多 32 字节。
        company: 公司名称，UTF-8 编码后最多 64 字节。
        post_code: 邮政编码，UTF-8 编码后最多 10 字节。
        country: 国家或地区，UTF-8 编码后最多 64 字节。
    """

    name: Optional[Annotated[str, max_utf8_bytes(64)]]
    tel: Optional[Annotated[str, max_utf8_bytes(32)]]
    mobile: Optional[Annotated[str, max_utf8_bytes(32)]]
    company: Optional[Annotated[str, max_utf8_bytes(64)]]
    post_code: Optional[Annotated[str, max_utf8_bytes(10)]]
    country: Optional[Annotated[str, max_utf8_bytes(64)]]


class WaybillCargo(RequestFields, total=False):
    """包裹信息.

    Attributes:
        count: 数量。
    """

    count: Annotated[Optional[int], Field(default=1)]


class AddOrderWaybillData(BaseResponse):
    """运单信息条目.

    Attributes:
        key: 运单信息 key。
        value: 运单信息 value。
    """

    key: Optional[str] = Field(None, description="运单信息 key")
    value: Optional[str] = Field(None, description="运单信息 value")


class AddOrderResponse(BaseResponse):
    """生成运单的响应数据.

    Attributes:
        order_id: 订单ID，下单成功时返回。
        waybill_id: 运单ID，下单成功时返回。
        delivery_result_code: 快递侧错误码，下单失败时返回。协议字段为 delivery_resultcode。
        delivery_result_msg: 快递侧错误信息，下单失败时返回。协议字段为 delivery_resultmsg。
        waybill_data: 运单信息，下单成功时返回。
    """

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
    """运单条目.

    Attributes:
        err_code: 错误码。协议字段为 errcode。
        err_msg: 错误信息。协议字段为 errmsg。
        print_html: 运单 html 的 BASE64 结果。
        waybill_data: 运单信息。
        order_id: 订单ID。
        delivery_id: 快递公司ID。
        waybill_id: 运单号。
        order_status: 运单状态, 0正常，1取消。
    """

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
    """批量获取运单数据的响应数据.

    Attributes:
        order_list: 运单列表。
    """

    order_list: Optional[list[BatchGetOrderOrderList]] = Field(
        None, description="运单列表"
    )


class CancelOrderResponse(BaseResponse):
    """取消运单的响应数据.

    Attributes:
        delivery_result_code: 运力返回的错误码。协议字段为 delivery_resultcode。
        delivery_result_msg: 运力返回的错误信息。协议字段为 delivery_resultmsg。
    """

    delivery_result_code: Optional[JSONNumber] = Field(
        None, alias="delivery_resultcode", description="运力返回的错误码"
    )
    delivery_result_msg: Optional[str] = Field(
        None, alias="delivery_resultmsg", description="运力返回的错误信息"
    )


class GetAllAccountListServiceType(BaseResponse):
    """账号的服务类型.

    Attributes:
        service_type: 服务类型。
        service_name: 服务类型名称。
    """

    service_type: Optional[int] = Field(None, description="服务类型")
    service_name: Optional[str] = Field(None, description="服务类型名称")


class GetAllAccountList(BaseResponse):
    """账号条目.

    Attributes:
        biz_id: 快递公司客户编码。
        delivery_id: 快递公司ID。
        create_time: 账号绑定时间。
        update_time: 账号更新时间。
        status_code: 绑定状态。
        alias: 账号别名。
        remark_wrong_msg: 账号绑定失败的错误信息（EMS审核结果）。
        remark_content: 账号绑定时的备注内容（提交EMS审核需要）。
        quota_num: 电子面单余额。
        quota_update_time: 电子面单余额更新时间。
        service_type: 该绑定帐号支持的服务类型。
    """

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
    """获取所有绑定的物流账号的响应数据.

    Attributes:
        count: 账号数量。
        list: 账号列表。
    """

    count: Optional[int] = Field(None, description="账号数量")
    list: Optional[List[GetAllAccountList]] = Field(None, description="账号列表")


class GetAllDeliveryData(BaseResponse):
    """快递公司信息条目.

    Attributes:
        delivery_id: 快递公司 ID。
        delivery_name: 快递公司名称。
        can_use_cash: 是否支持散单, 1表示支持。
        can_get_quota: 是否支持查询面单余额, 1表示支持。
        service_type: 支持的服务类型。
        cash_biz_id: 散单对应的bizid，当can_use_cash=1时有效。
    """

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
    """获取支持的快递公司列表的响应数据.

    Attributes:
        count: 快递公司数量。
        data: 快递公司信息列表。
    """

    count: Optional[int] = Field(None, description="快递公司数量")
    data: Optional[list[GetAllDeliveryData]] = Field(
        None, description="快递公司信息列表"
    )


class GetOrderResponse(BaseResponse):
    """获取运单数据的响应数据.

    Attributes:
        print_html: 运单 html 的 BASE64 结果。
        waybill_data: 运单信息。
        order_id: 订单ID。
        delivery_id: 快递公司ID。
        waybill_id: 运单号。
        order_status: 运单状态, 0正常，1取消。
    """

    print_html: Optional[str] = Field(None, description="运单 html 的 BASE64 结果")
    waybill_data: Optional[list[AddOrderWaybillData]] = Field(
        None, description="运单信息"
    )
    order_id: Optional[str] = Field(None, description="订单ID")
    delivery_id: Optional[str] = Field(None, description="快递公司ID")
    waybill_id: Optional[str] = Field(None, description="运单号")
    order_status: Optional[int] = Field(None, description="运单状态, 0正常，1取消")


class GetPathPathItemList(BaseResponse):
    """轨迹节点条目.

    Attributes:
        action_time: 轨迹节点 Unix 时间戳。
        action_type: 轨迹节点类型，详情见下文。
        action_msg: 轨迹节点详情。
    """

    action_time: Optional[int] = Field(None, description="轨迹节点 Unix 时间戳")
    action_type: Optional[int] = Field(None, description="轨迹节点类型，详情见下文")
    action_msg: Optional[str] = Field(None, description="轨迹节点详情")


class GetPathResponse(BaseResponse):
    """查询运单轨迹的响应数据.

    Attributes:
        open_id: 用户openid。
        delivery_id: 快递公司 ID。
        waybill_id: 运单 ID。
        path_item_num: 轨迹节点数量。
        path_item_list: 轨迹节点列表。
    """

    open_id: Optional[str] = Field(None, alias="openid", description="用户openid")
    delivery_id: Optional[str] = Field(None, description="快递公司 ID")
    waybill_id: Optional[str] = Field(None, description="运单 ID")
    path_item_num: Optional[int] = Field(None, description="轨迹节点数量")
    path_item_list: Optional[list[GetPathPathItemList]] = Field(
        None, description="轨迹节点列表"
    )


class GetPrinterResponse(BaseResponse):
    """获取打印员的响应数据.

    Attributes:
        count: 打印员数量。
        open_id: 打印员openid。
        tag_id_list: tagid列表。协议字段为 tagid_list。
    """

    count: Optional[int] = Field(None, description="打印员数量")
    open_id: Optional[list[str]] = Field(
        None, alias="openid", description="打印员openid"
    )
    tag_id_list: Optional[list[str]] = Field(
        None, alias="tagid_list", description="tagid列表"
    )


class GetQuotaResponse(BaseResponse):
    """获取电子面单余额的响应数据.

    Attributes:
        quota_num: 电子面单余额。
    """

    quota_num: Optional[int] = Field(None, description="电子面单余额")


class AddOrderRequest(BaseRequest):
    """生成运单的请求参数.

    Attributes:
        order_id: 订单ID，须保证全局唯一，不超过512字节。
        open_id: 用户openid，当add_source=2时无需填写（不发送物流服务通知）。
        delivery_id: 快递公司ID，参见getAllDelivery。
        biz_id: 快递客户编码或者现付编码。
        custom_remark: 快递备注信息，比如"易碎物品"，不超过1024字节。
        tag_id: 订单标签id，用于平台型小程序区分平台上的入驻方，tagid须与入驻方账号一一对应，非平台型小程序无需填写该字段。
        add_source: 订单来源，0为小程序订单，2为App或H5订单，填2则不发送物流服务通知。
        wx_app_id: App或H5的appid，add_source=2时必填，需和开通了物流助手的小程序绑定同一open帐号。协议字段为 wx_appid。
        sender: 发件人信息。
        receiver: 收件人信息。
        cargo: 包裹信息，将传递给快递公司。
        shop: 商品信息，会展示到物流服务通知和电子面单中。
        insured: 保价信息。
        service: 服务类型。
        expect_time: Unix 时间戳, 单位秒，顺丰必须传。
        take_mode: 分单策略，【0：线下网点签约，1：总部签约结算】，不传默认线下网点签约。
    """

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
        """检查当前请求所需的用户标识.

        Returns:
            通过校验的 AddOrderRequest 实例。
        """
        if self.add_source != 2 and self.open_id is None:
            raise ValueError("open_id is required unless add_source is 2")
        return self


class BatchGetOrderRequest(BaseRequest):
    """批量获取运单数据的请求参数.

    Attributes:
        order_list: 订单列表, 最多不能超过100个。
    """

    order_list: List[RequestObject[OrderListFields]] = Field(
        max_length=100, description="订单列表, 最多不能超过100个。"
    )


class BindAccountRequest(BaseRequest):
    """绑定/解绑物流账号的请求参数.

    Attributes:
        type: bind表示绑定，unbind表示解除绑定。
        biz_id: 快递公司客户编码。
        delivery_id: 快递公司ID。
        password: 快递公司客户密码。
        remark_content: 备注内容（提交EMS审核需要） 格式要求： 电话：xxxxx 联系人：xxxxx 服务类型：xxxxx 发货地址：xxxx。
    """

    type: str = Field(description="bind表示绑定，unbind表示解除绑定。")
    biz_id: str = Field(description="快递公司客户编码。")
    delivery_id: str = Field(description="快递公司ID。")
    password: Optional[str] = Field(None, description="快递公司客户密码。")
    remark_content: Optional[str] = Field(
        None,
        description="备注内容（提交EMS审核需要） 格式要求： 电话：xxxxx 联系人：xxxxx 服务类型：xxxxx 发货地址：xxxx。",
    )


class CancelOrderRequest(BaseRequest):
    """取消运单的请求参数.

    Attributes:
        open_id: 用户openid，当add_source=2时无需填写（不发送物流服务通知）。
        delivery_id: 快递公司ID，参见getAllDelivery。
        waybill_id: 运单ID。
        order_id: 订单 ID，需保证全局唯一。
    """

    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="用户openid，当add_source=2时无需填写（不发送物流服务通知）。",
    )
    delivery_id: str = Field(description="快递公司ID，参见getAllDelivery。")
    waybill_id: str = Field(description="运单ID。")
    order_id: str = Field(description="订单 ID，需保证全局唯一。")


class GetOrderRequest(BaseRequest):
    """获取运单数据的请求参数.

    Attributes:
        order_id: 订单 ID，需保证全局唯一。
        open_id: 该参数仅在getOrder接口生效，batchGetOrder接口不生效。协议字段为 openid。
        delivery_id: 快递公司ID，参见getAllDelivery, 必须和waybill_id对应。
        waybill_id: 运单ID。
        print_type: 本次获取的打印面单类型：0 二联单（默认），1 一联单。
    """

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
    """查询运单轨迹的请求参数.

    Attributes:
        open_id: 用户openid，当add_source=2时无需填写（不发送物流服务通知）。
        delivery_id: 快递公司ID，参见getAllDelivery。
        waybill_id: 运单ID。
        order_id: 订单标识。
    """

    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="用户openid，当add_source=2时无需填写（不发送物流服务通知）。",
    )
    delivery_id: str = Field(description="快递公司ID，参见getAllDelivery。")
    waybill_id: str = Field(description="运单ID。")
    order_id: Optional[str] = Field(None, description="订单标识。")


class GetQuotaRequest(BaseRequest):
    """获取电子面单余额的请求参数.

    Attributes:
        delivery_id: 快递公司ID，参见getAllDelivery。
        biz_id: 快递公司客户编码。
    """

    delivery_id: str = Field(description="快递公司ID，参见getAllDelivery。")
    biz_id: str = Field(description="快递公司客户编码。")


class TestUpdateOrderRequest(BaseRequest):
    """模拟更新订单状态的请求参数.

    Attributes:
        biz_id: 商户id,需填test_biz_id。
        order_id: 订单号。
        delivery_id: 快递公司id,需填TEST。
        waybill_id: 运单号。
        action_time: 轨迹变化 Unix 时间戳。
        action_type: 轨迹变化类型,详情查看下方其他说明。
        action_msg: 轨迹变化具体信息说明,使用UTF-8编码。
    """

    biz_id: str = Field(description="商户id,需填test_biz_id。")
    order_id: str = Field(description="订单号。")
    delivery_id: str = Field(description="快递公司id,需填TEST。")
    waybill_id: str = Field(description="运单号。")
    action_time: int = Field(description="轨迹变化 Unix 时间戳。")
    action_type: int = Field(description="轨迹变化类型,详情查看下方其他说明。")
    action_msg: str = Field(description="轨迹变化具体信息说明,使用UTF-8编码。")


class UpdatePrinterRequest(BaseRequest):
    """配置面单打印员的请求参数.

    Attributes:
        open_id: 打印员 openid。
        update_type: 更新类型。
        tag_id_list: 用于平台型小程序设置入驻方的打印员面单打印权限。协议字段为 tagid_list。
    """

    open_id: str = Field(alias="openid", description="打印员 openid。")
    update_type: str = Field(description="更新类型。")
    tag_id_list: Optional[str] = Field(
        None,
        alias="tagid_list",
        description="用于平台型小程序设置入驻方的打印员面单打印权限。",
    )
