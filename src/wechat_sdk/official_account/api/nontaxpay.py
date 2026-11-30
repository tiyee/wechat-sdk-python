"""微信公众号 nontaxpay 接口。"""

from typing import Optional, Union

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    media_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.nontaxpay import (
    NontaxdownloadbillRequest,
    NontaxgetorderlistRequest,
    NontaxgetorderlistResponse,
    NontaxgetorderRequest,
    NontaxgetorderResponse,
    NontaxmicropayRequest,
    NontaxmicropayResponse,
    NontaxmocknotificationRequest,
    NontaxmockqueryfeeRequest,
    NontaxnotifyinconsistentorderRequest,
    NontaxqueryfeeRequest,
    NontaxqueryfeeResponse,
    NontaxrefundRequest,
    NontaxrefundResponse,
    NontaxunifiedorderRequest,
    NontaxunifiedorderResponse,
    StatusResponse,
)

from ...core.request import JSON
from ..base_api import OfficialAccountAPI


class NonTaxPayAPI(OfficialAccountAPI):
    @validate_request
    def nontaxdownloadbill(
        self,
        bill_date: str,
        *,
        bill_type: Optional[str] = "ALL",
    ) -> Union[bytes, StatusResponse]:
        """接口英文名：nontaxdownloadbill

        该接口用于下载指定日期的非税缴费对账单。

        :param bill_date: 对账单日期，格式：20170903。
        :type bill_date: str
        :param bill_type: ALL，返回当日所有订单信息，默认值。
        :type bill_type: Optional[str]
        :returns: 成功下载时返回文件字节。若微信返回 JSON，则返回通过错误码校验的 StatusResponse 对象。
        :rtype: Union[bytes, StatusResponse]

        适用账号：服务号（仅认证）。
        每日 6 点后获取对账单，成功时返回原始 CSV 字节。
        官方页面：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxdownloadbill.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxdownloadbill.md
        """
        return self._request(
            "POST",
            "/nontax/downloadbill",
            json=NontaxdownloadbillRequest(
                appid=self.client._require_credential("app_id"),
                mch_id=self.client._require_credential("mch_id"),
                bill_date=bill_date,
                bill_type=bill_type,
            ).to_payload(),
            response_decoder=self.client.response_decoder.csv,
            result_processor=media_response_parser(StatusResponse),
        )

    @validate_request
    def nontaxgetorder(
        self,
        order_id: str,
        *,
        service_id: Optional[int] = None,
    ) -> AccountResponse[NontaxgetorderResponse]:
        """接口英文名：nontaxgetorder

        该接口用于查询一笔非税缴费订单的详情。

        :param order_id: 订单id。
        :type order_id: str
        :param service_id: 服务id。
        :type service_id: Optional[int]
        :returns: NontaxgetorderResponse 对象，包含 openid、order_id、create_time、pay_finish_time 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[NontaxgetorderResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxgetorder.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxgetorder.md
        """
        return self._request(
            "POST",
            "/nontax/getorder",
            json=NontaxgetorderRequest(
                appid=self.client._require_credential("app_id"),
                service_id=service_id,
                order_id=order_id,
            ).to_payload(),
            result_processor=account_response_parser(NontaxgetorderResponse),
        )

    @validate_request
    def nontaxgetorderlist(
        self,
        region_code: str,
        department_code: str,
        *,
        payment_notice_no: Optional[str] = None,
    ) -> AccountResponse[NontaxgetorderlistResponse]:
        """接口英文名：nontaxgetorderlist

        该接口用于按条件查询非税缴费订单列表。

        :param region_code: 行政区划代码。
        :type region_code: str
        :param department_code: 执收单位编码。
        :type department_code: str
        :param payment_notice_no: 按缴费通知书编号筛选。本方法仅提供 payment_notice_no 作为单据筛选参数。
        :type payment_notice_no: Optional[str]
        :returns: NontaxgetorderlistResponse 对象，包含 order_id_list、paid_order_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[NontaxgetorderlistResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxgetorderlist.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxgetorderlist.md
        """
        return self._request(
            "POST",
            "/nontax/getorderlist",
            json=NontaxgetorderlistRequest(
                appid=self.client._require_credential("app_id"),
                region_code=region_code,
                department_code=department_code,
                payment_notice_no=payment_notice_no,
            ).to_payload(),
            result_processor=account_response_parser(NontaxgetorderlistResponse),
        )

    @validate_request
    def nontaxmicropay(
        self,
        desc: str,
        fee: int,
        items: list[JSON],
        payment_notice_create_time: int,
        department_code: str,
        department_name: str,
        region_code: str,
        auth_code: str,
        *,
        bank_id: Optional[str] = None,
        bank_account: Optional[str] = None,
        user_name: Optional[str] = None,
        payment_expire_date: Optional[str] = None,
        payment_notice_no: Optional[str] = None,
        order_no: Optional[str] = None,
        payment_notice_type: Optional[int] = None,
        order_id: Optional[str] = None,
    ) -> AccountResponse[NontaxmicropayResponse]:
        """接口英文名：nontaxmicropay

        该接口用于使用付款码提交非税缴费刷卡支付，并获取支付结果。

        :param desc: 描述（服务名称）。
        :type desc: str
        :param fee: 总金额（单位是分）。
        :type fee: int
        :param items: 缴费子项目详情。

            - no（数值，项目号，如1，2，3）
            - item_id（str，项目编码）
            - item_name（str，项目名称）
            - overdue（数值，滞纳金（单位是分））
            - penalty（数值，加罚金额（单位是分））
            - fee（数值，金额（包含滞纳金和加罚金额，单位是分））

        :type items: list[JSON]
        :param payment_notice_create_time: 缴款通知书创建时间（时间戳，单位是秒）。
        :type payment_notice_create_time: int
        :param department_code: 执收单位编码。
        :type department_code: str
        :param department_name: 执收单位名称。
        :type department_name: str
        :param region_code: 行政区划代码。
        :type region_code: str
        :param auth_code: 扫码支付授权码，设备读取用户微信中的条码或者二维码信息（注：用户刷卡条形码规则：18位纯数字，以10、11、12、13、14、15开头）。
        :type auth_code: str
        :param bank_id: 银行id（由微信非税平台分配的全局唯一id），不指定时在已配置的银行列表中随机选择。
        :type bank_id: Optional[str]
        :param bank_account: 清分银行账号（不使用清分机制的不用填）。
        :type bank_account: Optional[str]
        :param user_name: 用户姓名。
        :type user_name: Optional[str]
        :param payment_expire_date: 限缴日期，格式YYYYMMDD。
        :type payment_expire_date: Optional[str]
        :param payment_notice_no: 缴费通知书编号，与 order_no 二选一。
        :type payment_notice_no: Optional[str]
        :param order_no: 订单号。
        :type order_no: Optional[str]
        :param payment_notice_type: 通知书类型。
        :type payment_notice_type: Optional[int]
        :param order_id: 订单号（之前请求有返回订单号则填上）。
        :type order_id: Optional[str]
        :returns: NontaxmicropayResponse 对象中的 order_id 表示订单号。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[NontaxmicropayResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxmicropay.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxmicropay.md
        """
        return self._request(
            "POST",
            "/nontax/micropay",
            json=NontaxmicropayRequest(
                appid=self.client._require_credential("app_id"),
                bank_id=bank_id,
                bank_account=bank_account,
                mch_id=self.client.mch_id,
                desc=desc,
                fee=fee,
                user_name=user_name,
                items=items,
                payment_notice_create_time=payment_notice_create_time,
                payment_expire_date=payment_expire_date,
                payment_notice_no=payment_notice_no,
                order_no=order_no,
                department_code=department_code,
                department_name=department_name,
                payment_notice_type=payment_notice_type,
                region_code=region_code,
                auth_code=auth_code,
                order_id=order_id,
            ).to_payload(),
            result_processor=account_response_parser(NontaxmicropayResponse),
        )

    @validate_request
    def nontaxmocknotification(self, url: str, version: int = 1) -> StatusResponse:
        """接口英文名：nontaxmocknotification

        该接口用于向接入方发送模拟支付通知，供联调时验证通知处理逻辑。

        :param url: 接收通知的url。
        :type url: str
        :param version: 协议版本号，默认为1。
        :type version: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxmocknotification.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxmocknotification.md
        """
        return self._request(
            "POST",
            "/nontax/mocknotification",
            json=NontaxmocknotificationRequest(
                appid=self.client._require_credential("app_id"),
                url=url,
                version=version,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def nontaxmockqueryfee(self, url: str, version: int = 1) -> StatusResponse:
        """接口英文名：nontaxmockqueryfee

        该接口用于模拟微信查询应收信息的请求，供接入方调试回调接口。

        :param url: 接收通知的url。
        :type url: str
        :param version: 协议版本号，默认为1。
        :type version: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxmockqueryfee.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxmockqueryfee.md
        """
        return self._request(
            "POST",
            "/nontax/mockqueryfee",
            json=NontaxmockqueryfeeRequest(
                appid=self.client._require_credential("app_id"),
                url=url,
                version=version,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def nontaxnotifyinconsistentorder(self, order_id: str) -> StatusResponse:
        """接口英文名：nontaxnotifyinconsistentorder

        该接口用于针对状态不一致且尚未通知成功的订单，再次触发支付通知。

        :param order_id: 订单号。
        :type order_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxnotifyinconsistentorder.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxnotifyinconsistentorder.md
        """
        return self._request(
            "POST",
            "/nontax/notifyinconsistentorder",
            json=NontaxnotifyinconsistentorderRequest(
                appid=self.client._require_credential("app_id"), order_id=order_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def nontaxqueryfee(
        self,
        service_id: int,
        payment_notice_no: str,
        department_code: str,
        region_code: str,
        *,
        bank_id: Optional[str] = None,
        payment_notice_type: Optional[int] = None,
    ) -> AccountResponse[NontaxqueryfeeResponse]:
        """接口英文名：nontaxqueryfee

        该接口用于查询非税缴费业务的应收信息。

        :param service_id: 服务id。
        :type service_id: int
        :param payment_notice_no: 缴费通知书编号。
        :type payment_notice_no: str
        :param department_code: 执收单位编码。
        :type department_code: str
        :param region_code: 行政区划代码。
        :type region_code: str
        :param bank_id: 银行id（由微信非税平台分配的全局唯一id），不指定时在已配置的银行列表中随机选择。
        :type bank_id: Optional[str]
        :param payment_notice_type: 通知书类型，1：普通通知书类型；2：处罚通知书类型。
        :type payment_notice_type: Optional[int]
        :returns: NontaxqueryfeeResponse 对象，包含 user_name、fee、items、payment_notice_no 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[NontaxqueryfeeResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxqueryfee.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxqueryfee.md
        """
        return self._request(
            "POST",
            "/nontax/queryfee",
            json=NontaxqueryfeeRequest(
                appid=self.client._require_credential("app_id"),
                service_id=service_id,
                bank_id=bank_id,
                payment_notice_no=payment_notice_no,
                department_code=department_code,
                payment_notice_type=payment_notice_type,
                region_code=region_code,
            ).to_payload(),
            result_processor=account_response_parser(NontaxqueryfeeResponse),
        )

    @validate_request
    def nontaxrefund(
        self,
        order_id: str,
        reason: str,
        *,
        refund_fee: Optional[int] = None,
        refund_out_id: Optional[str] = None,
    ) -> AccountResponse[NontaxrefundResponse]:
        """接口英文名：nontaxrefund

        该接口用于为指定的非税缴费订单发起退款。

        :param order_id: 订单号。
        :type order_id: str
        :param reason: 退款原因。
        :type reason: str
        :param refund_fee: 退款金额（单位是分），部分退款时必填。
        :type refund_fee: Optional[int]
        :param refund_out_id: 退款单号（每笔部分退款唯一），部分退款时必填。
        :type refund_out_id: Optional[str]
        :returns: NontaxrefundResponse 对象中的 refund_order_id 表示退款订单号。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[NontaxrefundResponse]

        适用账号：服务号（仅认证）。
        部分退款须同时提供 refund_fee 和唯一的 refund_out_id。
        官方页面：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxrefund.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxrefund.md
        """
        return self._request(
            "POST",
            "/nontax/refund",
            json=NontaxrefundRequest(
                appid=self.client._require_credential("app_id"),
                order_id=order_id,
                reason=reason,
                refund_fee=refund_fee,
                refund_out_id=refund_out_id,
            ).to_payload(),
            result_processor=account_response_parser(NontaxrefundResponse),
        )

    @validate_request
    def nontaxunifiedorder(
        self,
        desc: str,
        fee: int,
        ip: str,
        department_code: str,
        department_name: str,
        region_code: str,
        items: list[JSON],
        payment_notice_create_time: int,
        scene: str,
        *,
        service_id: Optional[int] = None,
        bank_id: Optional[str] = None,
        bank_account: Optional[str] = None,
        openid: Optional[str] = None,
        return_url: Optional[str] = None,
        order_no: Optional[str] = None,
        payment_notice_no: Optional[str] = None,
        payment_notice_type: Optional[int] = None,
        user_name: Optional[str] = None,
        payment_expire_date: Optional[str] = None,
        app_appid: Optional[str] = None,
        trade_type: Optional[str] = "JSAPI",
        auto_call_pay: Optional[bool] = None,
    ) -> AccountResponse[NontaxunifiedorderResponse]:
        """接口英文名：nontaxunifiedorder

        该接口用于为非税缴费业务创建支付订单。

        :param desc: 描述（服务名称）。
        :type desc: str
        :param fee: 总金额（单位是分）。
        :type fee: int
        :param ip: 用户端ip。
        :type ip: str
        :param department_code: 执收单位编码。
        :type department_code: str
        :param department_name: 执收单位名称。
        :type department_name: str
        :param region_code: 行政区划代码。
        :type region_code: str
        :param items: 缴费子项目详情。

            - no（数值，项目号，如1，2，3）
            - item_id（str，项目编码）
            - item_name（str，项目名称）
            - overdue（数值，滞纳金（单位是分））
            - penalty（数值，加罚金额（单位是分））
            - fee（数值，金额（包含滞纳金和加罚金额，单位是分））

        :type items: list[JSON]
        :param payment_notice_create_time: 缴款通知书创建时间（时间戳，单位是秒）。
        :type payment_notice_create_time: int
        :param scene: 场景。
        :type scene: str
        :param service_id: 服务id。
        :type service_id: Optional[int]
        :param bank_id: 银行id（由微信非税平台分配的全局唯一id），不指定时在已配置的银行列表中随机选择。
        :type bank_id: Optional[str]
        :param bank_account: 清分银行账号（不使用清分机制的不用填）。
        :type bank_account: Optional[str]
        :param openid: 用户标识。
        :type openid: Optional[str]
        :param return_url: 支付中间页支付完成后跳转的页面（小程序下单非必填，其他必填）。
        :type return_url: Optional[str]
        :param order_no: 订单号。
        :type order_no: Optional[str]
        :param payment_notice_no: 缴费通知书编号，与 order_no 二选一。
        :type payment_notice_no: Optional[str]
        :param payment_notice_type: 通知书类型。
        :type payment_notice_type: Optional[int]
        :param user_name: 用户姓名。
        :type user_name: Optional[str]
        :param payment_expire_date: 限缴日期，格式YYYYMMDD。
        :type payment_expire_date: Optional[str]
        :param app_appid: app的appid，app下单时必填。
        :type app_appid: Optional[str]
        :param trade_type: 默认是JSAPI类型，非微信浏览器的H5下单请填MWEB。
        :type trade_type: Optional[str]
        :param auto_call_pay: 支付中间页/小程序是否自动调起支付。
        :type auto_call_pay: Optional[bool]
        :returns: NontaxunifiedorderResponse 对象，包含 user_name、fee、items、payment_notice_no 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[NontaxunifiedorderResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxunifiedorder.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxunifiedorder.md
        """
        return self._request(
            "POST",
            "/nontax/unifiedorder",
            json=NontaxunifiedorderRequest(
                appid=self.client._require_credential("app_id"),
                service_id=service_id,
                bank_id=bank_id,
                bank_account=bank_account,
                mch_id=self.client.mch_id,
                openid=openid,
                desc=desc,
                fee=fee,
                return_url=return_url,
                ip=ip,
                order_no=order_no,
                payment_notice_no=payment_notice_no,
                department_code=department_code,
                department_name=department_name,
                payment_notice_type=payment_notice_type,
                region_code=region_code,
                user_name=user_name,
                items=items,
                payment_notice_create_time=payment_notice_create_time,
                payment_expire_date=payment_expire_date,
                scene=scene,
                app_appid=app_appid,
                trade_type=trade_type,
                auto_call_pay=auto_call_pay,
            ).to_payload(),
            result_processor=account_response_parser(NontaxunifiedorderResponse),
        )
