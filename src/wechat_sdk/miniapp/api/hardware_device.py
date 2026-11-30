from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.hardware_device import (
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


class HardwareDeviceAPI(MiniAppAPI):
    @validate_request
    def activelicensedevice(
        self, device_list: List[JSON], pkg_type: int = 0
    ) -> AccountResponse[ActiveLicenseDeviceResponse]:
        """接口英文名：activeLicenseDevice

        该接口用于激活设备license。

        :param device_list: 待激活的设备列表。
            每个元素使用以下字段。

            - model_id（str，设备型号 id）
            - sn（str，设备唯一序列号）
            - active_number（数值，激活码序号，任意 uint32 整数（需与之前使用过的不重复））

        :type device_list: List[JSON]
        :param pkg_type: 资源包类型，0：测试体验包（默认），1：A 类设备，2：B 类设备，3：C 类设备，4：D 类设备，5：E类设备。
        :type pkg_type: int
        :returns: ActiveLicenseDeviceResponse 对象中的 device_list 表示设备列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ActiveLicenseDeviceResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_activelicensedevice.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_activelicensedevice.md
        """
        return self._request(
            "POST",
            "/wxa/business/license/activedevice",
            json=ActiveLicenseDeviceRequest(
                device_list=device_list, pkg_type=pkg_type
            ).to_payload(),
            result_processor=account_response_parser(ActiveLicenseDeviceResponse),
        )

    @validate_request
    def addiotgroupdevice(
        self,
        group_id: str,
        device_list: List[JSON],
        *,
        force_add: Optional[bool] = None,
    ) -> AccountResponse[AddIotGroupDeviceResponse]:
        """接口英文名：addIotGroupDevice

        该接口用于设备组添加设备。

        :param group_id: 设备组的唯一标识。
        :type group_id: str
        :param device_list: 设备列表。
            每个元素使用以下字段。

            - model_id（str，设备型号 id）
            - sn（str，设备唯一序列号）

        :type device_list: List[JSON]
        :param force_add: 是否强制更新设备列表，等于 true 时将已存在其它设备组中的设备移除并添加到当前设备组，慎用。
        :type force_add: Optional[bool]
        :returns: AddIotGroupDeviceResponse 对象中的 device_list 表示设备列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddIotGroupDeviceResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_addiotgroupdevice.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_addiotgroupdevice.md
        """
        return self._request(
            "POST",
            "/wxa/business/group/adddevice",
            json=AddIotGroupDeviceRequest(
                group_id=group_id, device_list=device_list, force_add=force_add
            ).to_payload(),
            result_processor=account_response_parser(AddIotGroupDeviceResponse),
        )

    @validate_request
    def createiotgroupid(
        self, model_id: str, group_name: str
    ) -> AccountResponse[CreateIotGroupIdResponse]:
        """接口英文名：createIotGroupId

        该接口用于创建设备组。

        :param model_id: 设备型号的唯一标识。
        :type model_id: str
        :param group_name: 设备组的名称（创建时时决定，无法修改）。
        :type group_name: str
        :returns: CreateIotGroupIdResponse 对象中的 group_id 表示设备组的唯一标识。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreateIotGroupIdResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_createiotgroupid.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_createiotgroupid.md
        """
        return self._request(
            "POST",
            "/wxa/business/group/createid",
            json=CreateIotGroupIdRequest(
                model_id=model_id, group_name=group_name
            ).to_payload(),
            result_processor=account_response_parser(CreateIotGroupIdResponse),
        )

    @validate_request
    def getiotgroupinfo(
        self, group_id: str
    ) -> AccountResponse[GetIotGroupInfoResponse]:
        """接口英文名：getIotGroupInfo

        该接口用于查询设备组信息。

        :param group_id: 设备组的唯一标识。
        :type group_id: str
        :returns: GetIotGroupInfoResponse 对象，包含 group_name、device_list、model_id、model_type。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetIotGroupInfoResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getiotgroupinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getiotgroupinfo.md
        """
        return self._request(
            "POST",
            "/wxa/business/group/getinfo",
            json=GetIotGroupInfoRequest(group_id=group_id).to_payload(),
            result_processor=account_response_parser(GetIotGroupInfoResponse),
        )

    @validate_request
    def getlicensedeviceinfo(
        self, device_list: List[JSON]
    ) -> AccountResponse[GetLicenseDeviceInfoResponse]:
        """接口英文名：getLicenseDeviceInfo

        该接口用于查询设备激活详情。

        :param device_list: 设备列表。
            每个元素使用以下字段。

            - model_id（str，设备型号 id）
            - sn（str，设备唯一序列号）

        :type device_list: List[JSON]
        :returns: GetLicenseDeviceInfoResponse 对象中的 device_list 表示设备列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLicenseDeviceInfoResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getlicensedeviceinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getlicensedeviceinfo.md
        """
        return self._request(
            "POST",
            "/wxa/business/license/getdeviceinfo",
            json=GetLicenseDeviceInfoRequest(device_list=device_list).to_payload(),
            result_processor=account_response_parser(GetLicenseDeviceInfoResponse),
        )

    @validate_request
    def getlicensepkglist(
        self, pkg_type: int
    ) -> AccountResponse[GetLicensePkgListResponse]:
        """接口英文名：getLicensePkgList

        该接口用于查询license资源包列表。

        :param pkg_type: 资源包类型，0：测试体验包，1：A 类设备，2：B 类设备，3：C 类设备，4：D 类设备，5：E类设备。
        :type pkg_type: int
        :returns: GetLicensePkgListResponse 对象，包含 pkg_list、max_active_number。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLicensePkgListResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getlicensepkglist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getlicensepkglist.md
        """
        return self._request(
            "POST",
            "/wxa/business/license/getpkglist",
            json=GetLicensePkgListRequest(pkg_type=pkg_type).to_payload(),
            result_processor=account_response_parser(GetLicensePkgListResponse),
        )

    @validate_request
    def getsnticket(
        self, sn: str, model_id: str
    ) -> AccountResponse[GetSnTicketResponse]:
        """接口英文名：getSnTicket

        该接口用于获取设备票据。

        :param sn: sn 设备唯一序列号。
        :type sn: str
        :param model_id: 设备型号 id ，通过注册设备获得。
        :type model_id: str
        :returns: GetSnTicketResponse 对象中的 sn_ticket 表示设备票据，5分钟内有效。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetSnTicketResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getsnticket.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_getsnticket.md
        """
        return self._request(
            "POST",
            "/wxa/getsnticket",
            json=GetSnTicketRequest(sn=sn, model_id=model_id).to_payload(),
            result_processor=account_response_parser(GetSnTicketResponse),
        )

    @validate_request
    def removeiotgroupdevice(
        self, group_id: str, device_list: List[JSON]
    ) -> AccountResponse[RemoveIotGroupDeviceResponse]:
        """接口英文名：removeIotGroupDevice

        该接口用于设备组删除设备。

        :param group_id: 设备组的唯一标识。
        :type group_id: str
        :param device_list: 设备列表。
            每个元素使用以下字段。

            - model_id（str，设备型号 id）
            - sn（str，设备唯一序列号）

        :type device_list: List[JSON]
        :returns: RemoveIotGroupDeviceResponse 对象中的 device_list 表示设备列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[RemoveIotGroupDeviceResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_removeiotgroupdevice.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_removeiotgroupdevice.md
        """
        return self._request(
            "POST",
            "/wxa/business/group/removedevice",
            json=RemoveIotGroupDeviceRequest(
                group_id=group_id, device_list=device_list
            ).to_payload(),
            result_processor=account_response_parser(RemoveIotGroupDeviceResponse),
        )

    @validate_request
    def sendhardwaredevicemessage(
        self,
        template_id: str,
        sn: str,
        to_openid_list: List[Any],
        modelId: str,
        data: JSON,
        *,
        page: Optional[str] = None,
        lang: Optional[str] = "zh_CN",
        miniprogram_state: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：sendHardwareDeviceMessage

        该接口用于发送设备消息。

        :param template_id: 所需下发的订阅模板id。
        :type template_id: str
        :param sn: 设备唯一序列号。
        :type sn: str
        :param to_openid_list: 接收者（用户）的 openid 列表。
        :type to_openid_list: List[Any]
        :param modelId: 设备型号 id ，通过注册设备获得。
        :type modelId: str
        :param data: 这是个object，不是string。
        :type data: JSON
        :param page: 点击模板卡片后的跳转页面，仅限本小程序内的页面。
        :type page: Optional[str]
        :param lang: 进入小程序查看”的语言类型，支持zh_CN(简体中文)、en_US(英文)、zh_HK(繁体中文)、zh_TW(繁体中文)，默认为zh_CN。
        :type lang: Optional[str]
        :param miniprogram_state: 跳转小程序类型：developer为开发版。
        :type miniprogram_state: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_sendhardwaredevicemessage.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/hardware-device/api_sendhardwaredevicemessage.md
        """
        return self._request(
            "POST",
            "/cgi-bin/message/device/subscribe/send",
            json=SendHardwareDeviceMessageRequest(
                template_id=template_id,
                sn=sn,
                page=page,
                to_openid_list=to_openid_list,
                miniprogram_state=miniprogram_state,
                modelId=modelId,
                data=data,
                lang=lang,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
