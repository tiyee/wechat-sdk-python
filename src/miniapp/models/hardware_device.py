"""小程序硬件设备的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    RequestFields,
    RequestObject,
)
from ...core.models import StatusResponse as StatusResponse


class DeviceListFields(RequestFields, total=False):
    """待激活的设备条目.

    Attributes:
        model_id: 设备型号 ID。
        sn: 设备唯一序列号。
        active_number: 激活数量。
    """

    model_id: Optional[str]
    sn: Optional[str]
    active_number: Optional[JSONNumber]


class AddIotGroupDeviceDeviceListFields(RequestFields, total=False):
    """设备条目.

    Attributes:
        model_id: 设备型号 ID。
        sn: 设备唯一序列号。
    """

    model_id: Optional[str]
    sn: Optional[str]


class ActiveLicenseDeviceDeviceList(BaseResponse):
    """设备条目.

    Attributes:
        model_id: 设备型号唯一标识。
        sn: 设备的唯一标识。
        expire_time: 设备的过期时间。
        err_code: 错误码。协议字段为 errcode。
    """

    model_id: Optional[str] = Field(None, description="设备型号唯一标识")
    sn: Optional[str] = Field(None, description="设备的唯一标识")
    expire_time: Optional[int] = Field(None, description="设备的过期时间")
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="错误码"
    )


class ActiveLicenseDeviceResponse(BaseResponse):
    """激活设备license的响应数据.

    Attributes:
        device_list: 设备列表。
    """

    device_list: Optional[list[ActiveLicenseDeviceDeviceList]] = Field(
        None, description="设备列表"
    )


class AddIotGroupDeviceDeviceList(BaseResponse):
    """设备条目.

    Attributes:
        model_id: 设备型号 id。
        sn: 设备唯一序列号。
        err_code: 错误码。协议字段为 errcode。
    """

    model_id: Optional[str] = Field(None, description="设备型号 id")
    sn: Optional[str] = Field(None, description="设备唯一序列号")
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="错误码"
    )


class AddIotGroupDeviceResponse(BaseResponse):
    """设备组添加设备的响应数据.

    Attributes:
        device_list: 设备列表。
    """

    device_list: Optional[list[AddIotGroupDeviceDeviceList]] = Field(
        None, description="设备列表"
    )


class CreateIotGroupIdResponse(BaseResponse):
    """创建设备组的响应数据.

    Attributes:
        group_id: 设备组的唯一标识。
    """

    group_id: Optional[str] = Field(None, description="设备组的唯一标识")


class GetIotGroupInfoDeviceList(BaseResponse):
    """设备条目.

    Attributes:
        model_id: 设备型号 id。
        sn: 设备唯一序列号。
    """

    model_id: Optional[str] = Field(None, description="设备型号 id")
    sn: Optional[str] = Field(None, description="设备唯一序列号")


class GetIotGroupInfoResponse(BaseResponse):
    """查询设备组信息的响应数据.

    Attributes:
        group_name: 设备名称。
        device_list: 设备列表。
        model_id: 设备型号的唯一标识。
        model_type: 设备类型。
    """

    group_name: Optional[str] = Field(None, description="设备名称")
    device_list: Optional[list[GetIotGroupInfoDeviceList]] = Field(
        None, description="设备列表"
    )
    model_id: Optional[str] = Field(None, description="设备型号的唯一标识")
    model_type: Optional[str] = Field(None, description="设备类型")


class GetLicenseDeviceInfoDeviceList(BaseResponse):
    """设备条目.

    Attributes:
        model_id: 设备型号唯一标识。
        sn: 设备的唯一标识。
        expire_time: 设备的过期时间。
    """

    model_id: Optional[str] = Field(None, description="设备型号唯一标识")
    sn: Optional[str] = Field(None, description="设备的唯一标识")
    expire_time: Optional[int] = Field(None, description="设备的过期时间")


class GetLicenseDeviceInfoResponse(BaseResponse):
    """查询设备激活详情的响应数据.

    Attributes:
        device_list: 设备列表。
    """

    device_list: Optional[list[GetLicenseDeviceInfoDeviceList]] = Field(
        None, description="设备列表"
    )


class GetLicensePkgListPkgList(BaseResponse):
    """资源包条目.

    Attributes:
        pkg_id: 资源包 ID。
        pkg_type: 资源包类型。
        start_time: 资源包下单时间。
        end_time: 资源包过期时间。
        pkg_status: 资源包状态，1为已生效，2为未生效，3为已过期。
        used: 已使用额度。
        all: 资源包总量。
    """

    pkg_id: Optional[str] = Field(None, description="资源包 ID")
    pkg_type: Optional[int] = Field(None, description="资源包类型")
    start_time: Optional[int] = Field(None, description="资源包下单时间")
    end_time: Optional[int] = Field(None, description="资源包过期时间")
    pkg_status: Optional[int] = Field(
        None, description="资源包状态，1为已生效，2为未生效，3为已过期"
    )
    used: Optional[JSONNumber] = Field(None, description="已使用额度")
    all: Optional[JSONNumber] = Field(None, description="资源包总量")


class GetLicensePkgListResponse(BaseResponse):
    """查询license资源包列表的响应数据.

    Attributes:
        pkg_list: 资源包列表。
        max_active_number: 最大激活码序号，已废弃。
    """

    pkg_list: Optional[list[GetLicensePkgListPkgList]] = Field(
        None, description="资源包列表"
    )
    max_active_number: Optional[JSONNumber] = Field(
        None, description="最大激活码序号，已废弃"
    )


class GetSnTicketResponse(BaseResponse):
    """获取设备票据的响应数据.

    Attributes:
        sn_ticket: 设备票据，5分钟内有效。
    """

    sn_ticket: Optional[str] = Field(None, description="设备票据，5分钟内有效")


class RemoveIotGroupDeviceResponse(BaseResponse):
    """设备组删除设备的响应数据.

    Attributes:
        device_list: 设备列表。
    """

    device_list: Optional[list[AddIotGroupDeviceDeviceList]] = Field(
        None, description="设备列表"
    )


class ActiveLicenseDeviceRequest(BaseRequest):
    """激活设备license的请求参数.

    Attributes:
        device_list: 待激活的设备列表。
        pkg_type: 资源包类型，0：测试体验包（默认），1：A 类设备，2：B 类设备，3：C 类设备，4：D 类设备，5：E类设备。
    """

    device_list: List[RequestObject[DeviceListFields]] = Field(
        description="待激活的设备列表。"
    )
    pkg_type: int = Field(
        0,
        description="资源包类型，0：测试体验包（默认），1：A 类设备，2：B 类设备，3：C 类设备，4：D 类设备，5：E类设备。",
    )


class AddIotGroupDeviceRequest(BaseRequest):
    """设备组添加设备的请求参数.

    Attributes:
        group_id: 设备组的唯一标识。
        device_list: 设备列表。
        force_add: 是否强制更新设备列表，等于 true 时将已存在其它设备组中的设备移除并添加到当前设备组，慎用。
    """

    group_id: str = Field(description="设备组的唯一标识。")
    device_list: List[RequestObject[AddIotGroupDeviceDeviceListFields]] = Field(
        description="设备列表。"
    )
    force_add: Optional[bool] = Field(
        None,
        description="是否强制更新设备列表，等于 true 时将已存在其它设备组中的设备移除并添加到当前设备组，慎用。",
    )


class CreateIotGroupIdRequest(BaseRequest):
    """创建设备组的请求参数.

    Attributes:
        model_id: 设备型号的唯一标识。
        group_name: 设备组的名称（创建时时决定，无法修改）。
    """

    model_id: str = Field(description="设备型号的唯一标识。")
    group_name: str = Field(description="设备组的名称（创建时时决定，无法修改）。")


class GetIotGroupInfoRequest(BaseRequest):
    """查询设备组信息的请求参数.

    Attributes:
        group_id: 设备组的唯一标识。
    """

    group_id: str = Field(description="设备组的唯一标识。")


class GetLicenseDeviceInfoRequest(BaseRequest):
    """查询设备激活详情的请求参数.

    Attributes:
        device_list: 设备列表。
    """

    device_list: List[RequestObject[AddIotGroupDeviceDeviceListFields]] = Field(
        description="设备列表。"
    )


class GetLicensePkgListRequest(BaseRequest):
    """查询license资源包列表的请求参数.

    Attributes:
        pkg_type: 资源包类型，0：测试体验包，1：A 类设备，2：B 类设备，3：C 类设备，4：D 类设备，5：E类设备。
    """

    pkg_type: int = Field(
        description="资源包类型，0：测试体验包，1：A 类设备，2：B 类设备，3：C 类设备，4：D 类设备，5：E类设备。"
    )


class GetSnTicketRequest(BaseRequest):
    """获取设备票据的请求参数.

    Attributes:
        sn: sn 设备唯一序列号。
        model_id: 设备型号 id ，通过注册设备获得。
    """

    sn: str = Field(description="sn 设备唯一序列号。")
    model_id: str = Field(description="设备型号 id ，通过注册设备获得。")


class RemoveIotGroupDeviceRequest(BaseRequest):
    """设备组删除设备的请求参数.

    Attributes:
        group_id: 设备组的唯一标识。
        device_list: 设备列表。
    """

    group_id: str = Field(description="设备组的唯一标识。")
    device_list: List[RequestObject[AddIotGroupDeviceDeviceListFields]] = Field(
        description="设备列表。"
    )


class SendHardwareDeviceMessageRequest(BaseRequest):
    """发送设备消息的请求参数.

    Attributes:
        template_id: 所需下发的订阅模板id。
        sn: 设备唯一序列号。
        page: 点击模板卡片后的跳转页面，仅限本小程序内的页面。
        to_open_id_list: 接收者（用户）的 openid 列表。协议字段为 to_openid_list。
        mini_program_state: 跳转小程序类型：developer为开发版。协议字段为 miniprogram_state。
        model_id: 设备型号 id ，通过注册设备获得。协议字段为 modelId。
        data: 这是个object，不是string。
        lang: 进入小程序查看”的语言类型，支持zh_CN(简体中文)、en_US(英文)、zh_HK(繁体中文)、zh_TW(繁体中文)，默认为zh_CN。
    """

    template_id: str = Field(description="所需下发的订阅模板id。")
    sn: str = Field(description="设备唯一序列号。")
    page: Optional[str] = Field(
        None, description="点击模板卡片后的跳转页面，仅限本小程序内的页面。"
    )
    to_open_id_list: list[str] = Field(
        alias="to_openid_list", description="接收者（用户）的 openid 列表。"
    )
    mini_program_state: Optional[str] = Field(
        None,
        alias="miniprogram_state",
        description="跳转小程序类型：developer为开发版。",
    )
    model_id: str = Field(
        alias="modelId", description="设备型号 id ，通过注册设备获得。"
    )
    data: JSONObject = Field(description="这是个object，不是string。")
    lang: Optional[str] = Field(
        "zh_CN",
        description="进入小程序查看”的语言类型，支持zh_CN(简体中文)、en_US(英文)、zh_HK(繁体中文)、zh_TW(繁体中文)，默认为zh_CN。",
    )
