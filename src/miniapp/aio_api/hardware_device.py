# Generated from src/miniapp/api/hardware_device.py by tools/generate_aio_api.py.
"""小程序硬件设备接口."""

from typing import List, Optional

from ...core.request import JSON, renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.hardware_device import (
    ActiveLicenseDeviceRequest,
    ActiveLicenseDeviceResponse,
    AddIotGroupDeviceRequest,
    AddIotGroupDeviceResponse,
    CreateIotGroupIdRequest,
    CreateIotGroupIdResponse,
    GetIotGroupInfoRequest,
    GetIotGroupInfoResponse,
    GetLicenseDeviceInfoRequest,
    GetLicenseDeviceInfoResponse,
    GetLicensePkgListRequest,
    GetLicensePkgListResponse,
    GetSnTicketRequest,
    GetSnTicketResponse,
    RemoveIotGroupDeviceRequest,
    RemoveIotGroupDeviceResponse,
    SendHardwareDeviceMessageRequest,
    StatusResponse,
)
from ._base import MiniAppAPI


class HardwareDeviceAPI(MiniAppAPI):
    """小程序硬件设备接口."""

    @validate_request
    async def active_license_device(
        self, device_list: List[JSON], pkg_type: int = 0
    ) -> ActiveLicenseDeviceResponse:
        """接口英文名：activeLicenseDevice.

        该接口用于激活设备license。

        Args:
            device_list (List[JSON]): 待激活的设备列表。
                每个元素使用以下字段。

                - model_id（str，设备型号 id）
                - sn（str，设备唯一序列号）
                - active_number（数值，激活码序号，任意 uint32 整数（需与之前使用过的不重复））
            pkg_type (int): 资源包类型，0：测试体验包（默认），1：A 类设备，2：B 类设备，3：C 类设备，4：D 类设备，5：E类设备。

        Returns:
            ActiveLicenseDeviceResponse: device_list 表示设备列表。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_activelicensedevice.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_activelicensedevice.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/license/activedevice",
            json=ActiveLicenseDeviceRequest(
                device_list=device_list, pkg_type=pkg_type
            ).to_payload(),
            result_processor=response_parser(ActiveLicenseDeviceResponse),
        )

    @validate_request
    async def add_iot_group_device(
        self,
        group_id: str,
        device_list: List[JSON],
        *,
        force_add: Optional[bool] = None,
    ) -> AddIotGroupDeviceResponse:
        """接口英文名：addIotGroupDevice.

        该接口用于设备组添加设备。

        Args:
            group_id (str): 设备组的唯一标识。
            device_list (List[JSON]): 设备列表。
                每个元素使用以下字段。

                - model_id（str，设备型号 id）
                - sn（str，设备唯一序列号）
            force_add (Optional[bool]): 是否强制更新设备列表，等于 true 时将已存在其它设备组中的设备移除并添加到当前设备组，慎用。

        Returns:
            AddIotGroupDeviceResponse: device_list 表示设备列表。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_addiotgroupdevice.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_addiotgroupdevice.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/group/adddevice",
            json=AddIotGroupDeviceRequest(
                group_id=group_id, device_list=device_list, force_add=force_add
            ).to_payload(),
            result_processor=response_parser(AddIotGroupDeviceResponse),
        )

    @validate_request
    async def create_iot_group_id(
        self, model_id: str, group_name: str
    ) -> CreateIotGroupIdResponse:
        """接口英文名：createIotGroupId.

        该接口用于创建设备组。

        Args:
            model_id (str): 设备型号的唯一标识。
            group_name (str): 设备组的名称（创建时时决定，无法修改）。

        Returns:
            CreateIotGroupIdResponse: group_id 表示设备组的唯一标识。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_createiotgroupid.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_createiotgroupid.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/group/createid",
            json=CreateIotGroupIdRequest(
                model_id=model_id, group_name=group_name
            ).to_payload(),
            result_processor=response_parser(CreateIotGroupIdResponse),
        )

    @validate_request
    async def get_iot_group_info(self, group_id: str) -> GetIotGroupInfoResponse:
        """接口英文名：getIotGroupInfo.

        该接口用于查询设备组信息。

        Args:
            group_id (str): 设备组的唯一标识。

        Returns:
            GetIotGroupInfoResponse: 包含 group_name、device_list、model_id、model_type。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getiotgroupinfo.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getiotgroupinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/group/getinfo",
            json=GetIotGroupInfoRequest(group_id=group_id).to_payload(),
            result_processor=response_parser(GetIotGroupInfoResponse),
        )

    @validate_request
    async def get_license_device_info(
        self, device_list: List[JSON]
    ) -> GetLicenseDeviceInfoResponse:
        """接口英文名：getLicenseDeviceInfo.

        该接口用于查询设备激活详情。

        Args:
            device_list (List[JSON]): 设备列表。
                每个元素使用以下字段。

                - model_id（str，设备型号 id）
                - sn（str，设备唯一序列号）

        Returns:
            GetLicenseDeviceInfoResponse: device_list 表示设备列表。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getlicensedeviceinfo.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getlicensedeviceinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/license/getdeviceinfo",
            json=GetLicenseDeviceInfoRequest(device_list=device_list).to_payload(),
            result_processor=response_parser(GetLicenseDeviceInfoResponse),
        )

    @validate_request
    async def get_license_pkg_list(self, pkg_type: int) -> GetLicensePkgListResponse:
        """接口英文名：getLicensePkgList.

        该接口用于查询license资源包列表。

        Args:
            pkg_type (int): 资源包类型，0：测试体验包，1：A 类设备，2：B 类设备，3：C 类设备，4：D 类设备，5：E类设备。

        Returns:
            GetLicensePkgListResponse: 包含 pkg_list、max_active_number。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getlicensepkglist.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getlicensepkglist.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/license/getpkglist",
            json=GetLicensePkgListRequest(pkg_type=pkg_type).to_payload(),
            result_processor=response_parser(GetLicensePkgListResponse),
        )

    @validate_request
    async def get_sn_ticket(self, sn: str, model_id: str) -> GetSnTicketResponse:
        """接口英文名：getSnTicket.

        该接口用于获取设备票据。

        Args:
            sn (str): sn 设备唯一序列号。
            model_id (str): 设备型号 id ，通过注册设备获得。

        Returns:
            GetSnTicketResponse: sn_ticket 表示设备票据，5分钟内有效。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getsnticket.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getsnticket.md
        """
        return await self._arequest(
            "POST",
            "/wxa/getsnticket",
            json=GetSnTicketRequest(sn=sn, model_id=model_id).to_payload(),
            result_processor=response_parser(GetSnTicketResponse),
        )

    @validate_request
    async def remove_iot_group_device(
        self, group_id: str, device_list: List[JSON]
    ) -> RemoveIotGroupDeviceResponse:
        """接口英文名：removeIotGroupDevice.

        该接口用于设备组删除设备。

        Args:
            group_id (str): 设备组的唯一标识。
            device_list (List[JSON]): 设备列表。
                每个元素使用以下字段。

                - model_id（str，设备型号 id）
                - sn（str，设备唯一序列号）

        Returns:
            RemoveIotGroupDeviceResponse: device_list 表示设备列表。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_removeiotgroupdevice.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_removeiotgroupdevice.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/group/removedevice",
            json=RemoveIotGroupDeviceRequest(
                group_id=group_id, device_list=device_list
            ).to_payload(),
            result_processor=response_parser(RemoveIotGroupDeviceResponse),
        )

    @renamed_keywords(
        modelId="model_id",
        to_openid_list="to_open_id_list",
        miniprogram_state="mini_program_state",
    )
    @validate_request
    async def send_hardware_device_message(
        self,
        template_id: str,
        sn: str,
        to_open_id_list: List[str],
        model_id: str,
        data: JSON,
        *,
        page: Optional[str] = None,
        lang: Optional[str] = "zh_CN",
        mini_program_state: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：sendHardwareDeviceMessage.

        该接口用于发送设备消息。

        Args:
            template_id (str): 所需下发的订阅模板id。
            sn (str): 设备唯一序列号。
            to_open_id_list (List[str]): 接收者（用户）的 openid 列表。
            model_id (str): 设备型号 id ，通过注册设备获得。
            data (JSON): 这是个object，不是string。
            page (Optional[str]): 点击模板卡片后的跳转页面，仅限本小程序内的页面。
            lang (Optional[str]): 进入小程序查看”的语言类型，支持zh_CN(简体中文)、en_US(英文)、zh_HK(繁体中文)、zh_TW(繁体中文)，默认为zh_CN。
            mini_program_state (Optional[str]): 跳转小程序类型：developer为开发版。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_sendhardwaredevicemessage.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_sendhardwaredevicemessage.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/device/subscribe/send",
            json=SendHardwareDeviceMessageRequest(
                template_id=template_id,
                sn=sn,
                page=page,
                to_openid_list=to_open_id_list,
                mini_program_state=mini_program_state,
                modelId=model_id,
                data=data,
                lang=lang,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
