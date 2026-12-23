"""企业微信服务商的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import AccessTokenResponse as AccessTokenResponse
from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse
from ..credentials import (
    ProviderTokenResponse as ProviderTokenResponse,
)
from ..credentials import (
    SuiteTokenResponse as SuiteTokenResponse,
)


class AddDeviceBody(TypedDict, total=False):
    """添加设备实例的 JSON 业务字段.

    Attributes:
        model_id: 设备型号 ID。
        device_sn: 设备序列号。
    """

    model_id: Required[str]
    device_sn: Required[str]


class AddDeviceResponse(StatusResponse):
    """添加设备实例的返回字段.

    Attributes:
        device_info: 设备信息。
    """

    device_info: JSONValue = Field(None, description="device_info")


class BatchAuthBody(TypedDict, total=False):
    """安装第三方应用的 JSON 业务字段.

    Attributes:
        auth_app: 授权应用。
    """

    auth_app: Required[list[JSONObject]]


class BatchAuthResponse(StatusResponse):
    """安装第三方应用的返回字段.

    Attributes:
        result: 结果。
    """

    result: JSONValue = Field(None, description="result")


class CorpIdToOpenCorpIdBody(TypedDict, total=False):
    """corpid转换的 JSON 业务字段.

    Attributes:
        corp_id: 企业 ID。协议字段为 corpid。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]


class DelDeviceBody(TypedDict, total=False):
    """删除设备实例的 JSON 业务字段.

    Attributes:
        device_sn: 设备序列号。
    """

    device_sn: Required[str]


class FetchDeviceLogBody(TypedDict, total=False):
    """上传设备日志的 JSON 业务字段.

    Attributes:
        device_sn: 设备序列号。
        hint: 提示信息。
    """

    device_sn: Required[str]
    hint: str


class FinishOpenIdMigrationBody(TypedDict, total=False):
    """代开发应用设置迁移完成的 JSON 业务字段.

    Attributes:
        corp_id: 企业 ID。协议字段为 corpid。
        agent_id: 企业应用 ID。协议字段为 agentid。
        open_id_type: 用户标识类型。协议字段为 openid_type。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    agent_id: Annotated[int, Field(alias="agentid")]
    open_id_type: Required[Annotated[list[int], Field(alias="openid_type")]]


class GetAccountBalanceResponse(StatusResponse):
    """充值账户余额查询的返回字段.

    Attributes:
        balance: 充值账户余额，单位为分。
    """

    balance: JSONValue = Field(None, description="充值账户余额，单位为分")


class GetAdminListBody(TypedDict, total=False):
    """获取应用的管理员列表的 JSON 业务字段.

    Attributes:
        auth_corp_id: 授权企业 ID。协议字段为 auth_corpid。
        agent_id: 企业应用 ID。协议字段为 agentid。
    """

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    agent_id: Required[Annotated[int, Field(alias="agentid")]]


class GetAdminListResponse(StatusResponse):
    """获取应用的管理员列表的返回字段.

    Attributes:
        admin: 应用的管理员列表（不包括外部管理员），成员授权模式下，不返回管理员。
    """

    admin: JSONValue = Field(
        None,
        description="应用的管理员列表（不包括外部管理员），成员授权模式下，不返回管理员",
    )


class GetAppQrCodeBody(TypedDict, total=False):
    """获取应用二维码的 JSON 业务字段.

    Attributes:
        app_id: 应用 AppID。协议字段为 appid。
        state: 状态码。
        style: 样式。
        result_type: 结果类型。
    """

    app_id: Annotated[int, Field(alias="appid")]
    state: str
    style: int
    result_type: int


class GetAuthInfoResponse(StatusResponse):
    """查询授权企业的应用授权信息的返回字段.

    Attributes:
        dealer_corp_info: 代理服务商企业信息。
        auth_corp_info: 授权方企业信息。
        auth_info: 授权信息。
    """

    dealer_corp_info: JSONValue = Field(None, description="代理服务商企业信息")
    auth_corp_info: JSONValue = Field(None, description="授权方企业信息")
    auth_info: JSONValue = Field(None, description="授权信息")


class GetCustomizedAuthUrlBody(TypedDict, total=False):
    """获取带参授权链接的 JSON 业务字段.

    Attributes:
        state: 状态码。
        template_id_list: 模板 ID 列表。协议字段为 templateid_list。
    """

    state: Required[str]
    template_id_list: Required[Annotated[list[str], Field(alias="templateid_list")]]


class GetCustomizedAuthUrlResponse(StatusResponse):
    """获取带参授权链接的返回字段.

    Attributes:
        qr_code_url: 可用来生成二维码的授权url，需要开发者自行生成为二维码。协议字段为 qrcode_url。
        expires_in: 有效期（秒）。
    """

    qr_code_url: JSONValue = Field(
        None,
        alias="qrcode_url",
        description="可用来生成二维码的授权url，需要开发者自行生成为二维码",
    )
    expires_in: JSONValue = Field(None, description="有效期（秒）")


class GetDeviceAuthInfoBody(TypedDict, total=False):
    """查询设备绑定信息的 JSON 业务字段.

    Attributes:
        device_sn: 设备序列号。
    """

    device_sn: Required[str]


class GetDeviceAuthInfoResponse(StatusResponse):
    """查询设备绑定信息的返回字段.

    Attributes:
        auth_corp_info: 授权企业信息。
        device_info: 设备信息。
    """

    auth_corp_info: JSONValue = Field(None, description="auth_corp_info")
    device_info: JSONValue = Field(None, description="device_info")


class GetLoginInfoBody(TypedDict, total=False):
    """获取登录服务商网站的用户信息的 JSON 业务字段.

    Attributes:
        auth_code: 授权码。
    """

    auth_code: Required[str]


class GetLoginInfoResponse(StatusResponse):
    """获取登录服务商网站的用户信息的返回字段.

    Attributes:
        user_type: 登录用户的类型：1.创建者 2.内部系统管理员 3.外部系统管理员 4.分级管理员 5.成员。协议字段为 usertype。
        user_info: 登录用户的信息。
        corp_info: 授权方企业信息。
        agent: 该管理员在该提供商中能使用的应用列表，当登录用户为管理员时返回。
        auth_info: 该管理员拥有的通讯录权限，当登录用户为管理员时返回。
    """

    user_type: JSONValue = Field(
        None,
        alias="usertype",
        description="登录用户的类型：1.创建者 2.内部系统管理员 3.外部系统管理员 4.分级管理员 5.成员",
    )
    user_info: JSONValue = Field(None, description="登录用户的信息")
    corp_info: JSONValue = Field(None, description="授权方企业信息")
    agent: JSONValue = Field(
        None,
        description="该管理员在该提供商中能使用的应用列表，当登录用户为管理员时返回",
    )
    auth_info: JSONValue = Field(
        None, description="该管理员拥有的通讯录权限，当登录用户为管理员时返回"
    )


class GetOrderBody(TypedDict, total=False):
    """获取订单详情的 JSON 业务字段.

    Attributes:
        order_id: 订单 ID。协议字段为 orderid。
    """

    order_id: Required[Annotated[str, Field(alias="orderid")]]


class GetOrderListBody(TypedDict, total=False):
    """获取订单列表的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。
        end_time: 结束时间。
        test_mode: 测试模式。
    """

    start_time: Required[int]
    end_time: Required[int]
    test_mode: int


class GetOrderListResponse(StatusResponse):
    """获取订单列表的返回字段.

    Attributes:
        order_list: 订单列表。
    """

    order_list: JSONValue = Field(None, description="订单列表")


class GetOrderResponse(StatusResponse):
    """获取订单详情的返回字段.

    Attributes:
        order_id: 订单号。协议字段为 orderid。
        order_status: 订单状态。
        order_type: 订单类型。
        paid_corp_id: 客户企业的corpid。协议字段为 paid_corpid。
        operator_id: 下单操作人员userid。
        suite_id: 应用id。协议字段为 suiteid。
        app_id: 套件应用id（仅旧套件有该字段）。协议字段为 appid。
        edition_id: 购买版本ID。
        edition_name: 购买版本名字。
        price: 应付价格，单位分。
        user_count: 购买的人数。
        order_period: 购买的时长，单位为天。
        order_time: 下单时间（UNIX时间戳）。
        paid_time: 付款时间（UNIX时间戳）。
        begin_time: 购买生效期的开始时间（UNIX时间戳）。
        end_time: 购买生效期的结束时间（UNIX时间戳）。
        order_from: 下单来源。
        operator_corp_id: 下单方corpid。协议字段为 operator_corpid。
        service_share_amount: 服务商分成金额，单位分。
        platform_share_amount: 平台分成金额，单位分。
        dealer_share_amount: 代理商分成金额，单位分。
        dealer_corp_info: 渠道商信息（仅当有渠道商报备后才会有此字段）。
    """

    order_id: JSONValue = Field(None, alias="orderid", description="订单号")
    order_status: JSONValue = Field(None, description="订单状态")
    order_type: JSONValue = Field(None, description="订单类型")
    paid_corp_id: JSONValue = Field(
        None, alias="paid_corpid", description="客户企业的corpid"
    )
    operator_id: JSONValue = Field(None, description="下单操作人员userid")
    suite_id: JSONValue = Field(None, alias="suiteid", description="应用id")
    app_id: JSONValue = Field(
        None, alias="appid", description="套件应用id（仅旧套件有该字段）"
    )
    edition_id: JSONValue = Field(None, description="购买版本ID")
    edition_name: JSONValue = Field(None, description="购买版本名字")
    price: JSONValue = Field(None, description="应付价格，单位分")
    user_count: JSONValue = Field(None, description="购买的人数")
    order_period: JSONValue = Field(None, description="购买的时长，单位为天")
    order_time: JSONValue = Field(None, description="下单时间（UNIX时间戳）")
    paid_time: JSONValue = Field(None, description="付款时间（UNIX时间戳）")
    begin_time: JSONValue = Field(
        None, description="购买生效期的开始时间（UNIX时间戳）"
    )
    end_time: JSONValue = Field(None, description="购买生效期的结束时间（UNIX时间戳）")
    order_from: JSONValue = Field(None, description="下单来源")
    operator_corp_id: JSONValue = Field(
        None, alias="operator_corpid", description="下单方corpid"
    )
    service_share_amount: JSONValue = Field(None, description="服务商分成金额，单位分")
    platform_share_amount: JSONValue = Field(None, description="平台分成金额，单位分")
    dealer_share_amount: JSONValue = Field(None, description="代理商分成金额，单位分")
    dealer_corp_info: JSONValue = Field(
        None, description="渠道商信息（仅当有渠道商报备后才会有此字段）"
    )


class GetPermanentCodeResponse(StatusResponse):
    """获取企业永久授权码的返回字段.

    Attributes:
        access_token: 授权方（企业）access_token,最长为512字节。
        expires_in: 授权方（企业）access_token超时时间（秒）。
        permanent_code: 企业微信永久授权码,最长为512字节。
        dealer_corp_info: 代理服务商企业信息。
        auth_corp_info: 授权方企业信息。
        auth_info: 授权信息。
        auth_user_info: 授权管理员的信息，可能不返回。
        register_code_info: 推广二维码安装相关信息，扫推广二维码安装时返回。
        state: 安装应用时，扫码或者授权链接中带的state值。
    """

    access_token: JSONValue = Field(
        None, description="授权方（企业）access_token,最长为512字节"
    )
    expires_in: JSONValue = Field(
        None, description="授权方（企业）access_token超时时间（秒）"
    )
    permanent_code: JSONValue = Field(
        None, description="企业微信永久授权码,最长为512字节"
    )
    dealer_corp_info: JSONValue = Field(None, description="代理服务商企业信息")
    auth_corp_info: JSONValue = Field(None, description="授权方企业信息")
    auth_info: JSONValue = Field(None, description="授权信息")
    auth_user_info: JSONValue = Field(None, description="授权管理员的信息，可能不返回")
    register_code_info: JSONValue = Field(
        None, description="推广二维码安装相关信息，扫推广二维码安装时返回"
    )
    state: JSONValue = Field(
        None, description="安装应用时，扫码或者授权链接中带的state值"
    )


class GetPreAuthCodeResponse(StatusResponse):
    """获取预授权码的返回字段.

    Attributes:
        pre_auth_code: 预授权码,最长为512字节。
        expires_in: 有效期（秒）。
    """

    pre_auth_code: JSONValue = Field(None, description="预授权码,最长为512字节")
    expires_in: JSONValue = Field(None, description="有效期（秒）")


class GetRegisterCodeBody(TypedDict, total=False):
    """获取注册码的 JSON 业务字段.

    Attributes:
        template_id: 模板 ID。
        corp_name: 企业名称。
        admin_name: 管理员姓名。
        admin_mobile: 管理员手机号。
        state: 状态码。
        follow_user: 跟进成员。
    """

    template_id: Required[str]
    corp_name: str
    admin_name: str
    admin_mobile: str
    state: str
    follow_user: str


class GetRegisterCodeResponse(StatusResponse):
    """获取注册码的返回字段.

    Attributes:
        register_code: 注册码，只能消费一次。
        expires_in: register_code有效期，生成链接需要在有效期内点击跳转。
    """

    register_code: JSONValue = Field(None, description="注册码，只能消费一次")
    expires_in: JSONValue = Field(
        None, description="register_code有效期，生成链接需要在有效期内点击跳转"
    )


class GetRegisterInfoBody(TypedDict, total=False):
    """查询注册状态的 JSON 业务字段.

    Attributes:
        register_code: 注册码。
    """

    register_code: Required[str]


class GetRegisterInfoResponse(StatusResponse):
    """查询注册状态的返回字段.

    Attributes:
        corp_id: 企业的corpid。
        contact_sync: 通讯录迁移的凭证信息。
        auth_user_info: 授权管理员的信息。
        state: 用户自定义的状态值，参数值由接口 获取注册码 指定。
        template_id: 推广包ID。
    """

    corp_id: JSONValue = Field(None, alias="corpid", description="企业的corpid")
    contact_sync: JSONValue = Field(None, description="通讯录迁移的凭证信息")
    auth_user_info: JSONValue = Field(None, description="授权管理员的信息")
    state: JSONValue = Field(
        None, description="用户自定义的状态值，参数值由接口 获取注册码 指定"
    )
    template_id: JSONValue = Field(None, description="推广包ID")


class GetUserInfo3rdResponse(StatusResponse):
    """获取访问用户身份的返回字段.

    Attributes:
        corp_id: 用户所属企业的corpid。协议字段为 CorpId。
        user_id: 用户在企业内的UserID。协议字段为 UserId。
        device_id: 手机设备号(由企业微信在安装时随机生成，删除重装会改变，升级不受影响)。协议字段为 DeviceId。
    """

    corp_id: JSONValue = Field(None, alias="CorpId", description="用户所属企业的corpid")
    user_id: JSONValue = Field(None, alias="UserId", description="用户在企业内的UserID")
    device_id: JSONValue = Field(
        None,
        alias="DeviceId",
        description="手机设备号(由企业微信在安装时随机生成，删除重装会改变，升级不受影响)",
    )


class ListDeviceBody(TypedDict, total=False):
    """获取设备列表的 JSON 业务字段.

    Attributes:
        offset: 分页偏移量。
        limit: 每页返回数量上限。
    """

    offset: int
    limit: int


class ListDeviceResponse(StatusResponse):
    """获取设备列表的返回字段.

    Attributes:
        device_list: 设备信息列表。
    """

    device_list: JSONValue = Field(None, description="设备信息列表")


class ProlongTryBody(TypedDict, total=False):
    """延长试用期的 JSON 业务字段.

    Attributes:
        buyer_corp_id: 购买方企业 ID。协议字段为 buyer_corpid。
        prolong_days: 延长天数。
        app_id: 应用 AppID。协议字段为 appid。
    """

    buyer_corp_id: Required[Annotated[str, Field(alias="buyer_corpid")]]
    prolong_days: Required[int]
    app_id: Annotated[int, Field(alias="appid")]


class ProlongTryResponse(StatusResponse):
    """延长试用期的返回字段.

    Attributes:
        try_end_time: 延长后的试用到期时间（UNIX时间戳）。
    """

    try_end_time: JSONValue = Field(
        None, description="延长后的试用到期时间（UNIX时间戳）"
    )


class ResetSecretNoBody(TypedDict, total=False):
    """重置设备SecretNo的 JSON 业务字段.

    Attributes:
        device_sn: 设备序列号。
    """

    device_sn: Required[str]


class SetPrinterSupportStateBody(TypedDict, total=False):
    """设置打印机支持状态的 JSON 业务字段.

    Attributes:
        device_sn: 设备序列号。
        not_supported_printer: 不支持的打印机。
    """

    device_sn: Required[str]
    not_supported_printer: Required[bool]


class SetSchoolConfigBody(TypedDict, total=False):
    """设置企业相关配置的 JSON 业务字段.

    Attributes:
        follow_type: 跟进类型。
        auto_subscribe: 是否自动订阅。
        close_hongbao_invite: 是否关闭红包邀请。
        chat_create_mode: 会话创建方式。
        manual_edit: 是否手动编辑。
    """

    follow_type: int
    auto_subscribe: bool
    close_hongbao_invite: bool
    chat_create_mode: int
    manual_edit: bool


class SetSessionInfoBody(TypedDict, total=False):
    """设置授权配置的 JSON 业务字段.

    Attributes:
        pre_auth_code: 预授权码。
        session_info: 会话信息。
    """

    pre_auth_code: Required[str]
    session_info: Required[JSONObject]


CorpidToOpencorpidBody = CorpIdToOpenCorpIdBody
FinishOpenidMigrationBody = FinishOpenIdMigrationBody
GetAppQrcodeBody = GetAppQrCodeBody
Getuserinfo3rdResponse = GetUserInfo3rdResponse


class GetPermanentCodeRequestBody(TypedDict):
    """获取企业永久授权码的请求体.

    Attributes:
        auth_code: 授权码，最小长度为 1。
    """

    auth_code: Annotated[str, Field(min_length=1)]


class GetAppQrCodeRequestBody(GetAppQrCodeBody):
    """获取应用二维码的请求体.

    Attributes:
        suite_id: 第三方应用 ID。
    """

    suite_id: str
