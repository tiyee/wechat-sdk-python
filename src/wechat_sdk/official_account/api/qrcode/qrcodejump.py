"""微信公众号 qrcode/qrcodejump 接口。"""

from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.qrcode.qrcodejump import (
    QrcodeJumpAddRequest,
    QrcodeJumpDeleteRequest,
    QrcodeJumpGetRequest,
    QrCodeJumpGetResponse,
    QrcodeJumpPublishRequest,
    StatusResponse,
)

from ...base_api import OfficialAccountAPI


class QRCodeJumpAPI(OfficialAccountAPI):
    @validate_request
    def qrcodejumpadd(
        self,
        prefix: str,
        path: str,
        is_edit: int,
        *,
        appid: Optional[str] = None,
        open_version: Optional[int] = None,
        debug_url: Optional[list[str]] = None,
        permit_sub_rule: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：qrcodeJumpAdd

        该接口用于新增或修改普通二维码跳转小程序的匹配规则。

        :param prefix: 二维码规则。
        :type prefix: str
        :param path: 小程序功能页面。
        :type path: str
        :param is_edit: 编辑标志位，0 表示新增二维码规则，1 表示修改已有二维码规则（注意，已经发布的规则，不支持修改）。
        :type is_edit: int
        :param appid: 扫了服务号二维码之后要跳转的小程序的appid。
        :type appid: Optional[str]
        :param open_version: 测试范围。 1表示开发版（配置只对开发者生效）；2表示体验版（配置对管理员、体验者生效)；3表示正式版（配置对开发者、管理员和体验者生效）。 增加或修改“扫普通二维码打开小程序”的二维码规则才需要传这个参数。
        :type open_version: Optional[int]
        :param debug_url: 测试链接，至多 5 个用于测试的二维码完整链接，此链接必须符合已填写的二维码规则。
        :type debug_url: Optional[list[str]]
        :param permit_sub_rule: 是否独占符合二维码前缀匹配规则的所有子规 1 为不占用，2 为占用。
        :type permit_sub_rule: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        服务号需先关联目标小程序。
        官方页面：https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodejump/api_qrcodejumpadd.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodejump/api_qrcodejumpadd.md
        """
        return self._request(
            "POST",
            "/cgi-bin/wxopen/qrcodejumpadd",
            json=QrcodeJumpAddRequest(
                prefix=prefix,
                appid=appid,
                path=path,
                is_edit=is_edit,
                open_version=open_version,
                debug_url=debug_url,
                permit_sub_rule=permit_sub_rule,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def qrcodejumpdelete(
        self,
        prefix: str,
        *,
        appid: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：qrcodeJumpDelete

        该接口用于删除指定的二维码跳转小程序规则。

        :param prefix: 二维码规则。
        :type prefix: str
        :param appid: 小程序appid。
        :type appid: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        服务号需先关联目标小程序。
        官方页面：https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodejump/api_qrcodejumpdelete.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodejump/api_qrcodejumpdelete.md
        """
        return self._request(
            "POST",
            "/cgi-bin/wxopen/qrcodejumpdelete",
            json=QrcodeJumpDeleteRequest(prefix=prefix, appid=appid).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def qrcodejumpget(
        self,
        *,
        appid: Optional[str] = None,
        get_type: Optional[int] = 0,
        prefix_list: Optional[list[str]] = None,
        page_num: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> AccountResponse[QrCodeJumpGetResponse]:
        """接口英文名：qrcodeJumpGet

        该接口用于查询已配置的二维码跳转小程序规则。

        :param appid: 小程序的appid。
        :type appid: Optional[str]
        :param get_type: 默认值为0。 0：查询最近新增 10000 条（数量大建议用1或者2）；1：prefix查询；2：分页查询，按新增顺序返回。获取“扫服务号二维码打开小程序”已设置的二维码规则才需要传这个参数。
        :type get_type: Optional[int]
        :param prefix_list: prefix查询，get_type=1 必传，最多传 200 个前缀。
        :type prefix_list: Optional[list[str]]
        :param page_num: 页码，get_type=2 必传，从 1 开始。
        :type page_num: Optional[int]
        :param page_size: 每页数量，get_type=2 必传，最大为 200。
        :type page_size: Optional[int]
        :returns: QrCodeJumpGetResponse 对象，包含 rule_list、qrcodejump_open、list_size、qrcodejump_pub_quota 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QrCodeJumpGetResponse]

        适用账号：服务号（仅认证）。
        服务号需先关联目标小程序。
        官方页面：https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodejump/api_qrcodejumpget.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodejump/api_qrcodejumpget.md
        """
        return self._request(
            "POST",
            "/cgi-bin/wxopen/qrcodejumpget",
            json=QrcodeJumpGetRequest(
                appid=appid,
                get_type=get_type,
                prefix_list=prefix_list,
                page_num=page_num,
                page_size=page_size,
            ).to_payload(),
            result_processor=account_response_parser(QrCodeJumpGetResponse),
        )

    @validate_request
    def qrcodejumppublish(self, prefix: str) -> StatusResponse:
        """接口英文名：qrcodeJumpPublish

        该接口用于发布已配置的跳转规则，使匹配的二维码可以打开正式版小程序页面。

        :param prefix: 二维码规则。
        :type prefix: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        服务号需先关联目标小程序。
        官方页面：https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodejump/api_qrcodejumppublish.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodejump/api_qrcodejumppublish.md
        """
        return self._request(
            "POST",
            "/cgi-bin/wxopen/qrcodejumppublish",
            json=QrcodeJumpPublishRequest(prefix=prefix).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
