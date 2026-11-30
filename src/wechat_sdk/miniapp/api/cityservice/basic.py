from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.cityservice.basic import (
    CheckRealNameInfoRequest,
    CheckRealNameInfoResponse,
    CityServiceSendMsgDataRequest,
    CityServiceSendMsgDataResponse,
    CityServiceServiceHomePathRequest,
    CityServiceServiceHomePathResponse,
    TransportCodeGetBusinessViewRequest,
    TransportCodeGetBusinessViewResponse,
)


class BasicAPI(MiniAppAPI):
    @validate_request
    def checkrealnameinfo(
        self,
        openid: str,
        real_name: str,
        cred_id: str,
        cred_type: str = "1",
        code: str = Field(default=None, validate_default=True),
    ) -> AccountResponse[CheckRealNameInfoResponse]:
        """接口英文名：checkrealnameinfo

        该接口用于校验实名信息。

        :param openid: 用户在业务方下的openid，与申请权限时提供的业务方的小程序appid保持一致。
        :type openid: str
        :param real_name: 需要校验的姓名。
        :type real_name: str
        :param cred_id: 需要校验的证件号。
        :type cred_id: str
        :param cred_type: 默认为1，即身份证，目前暂只支持身份证。
        :type cred_type: str
        :param code: 必填，通过小程序回跳获取的 code。
        :type code: str
        :returns: CheckRealNameInfoResponse 对象，包含 verify_openid、verify_real_name。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CheckRealNameInfoResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/basic/api_checkrealnameinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/basic/api_checkrealnameinfo.md
        """
        return self._request(
            "POST",
            "/intp/realname/checkrealnameinfo",
            json=CheckRealNameInfoRequest(
                openid=openid,
                real_name=real_name,
                cred_id=cred_id,
                cred_type=cred_type,
                code=code,
            ).to_payload(),
            result_processor=account_response_parser(CheckRealNameInfoResponse),
        )

    @validate_request
    def cityservice_sendmsgdata(
        self,
        openid: str,
        biz_template_id: str,
        order_no: str,
        data: JSON,
        *,
        result_page_style_id: Optional[str] = None,
        deal_msg_style_id: Optional[str] = None,
        card_style_id: Optional[str] = None,
        url: Optional[str] = None,
    ) -> AccountResponse[CityServiceSendMsgDataResponse]:
        """接口英文名：cityservice_sendmsgdata

        该接口用于向城市服务用户发送业务消息。

        :param openid: 用户唯一标识。
        :type openid: str
        :param biz_template_id: 城市服务分配给公众号的模板id。
        :type biz_template_id: str
        :param order_no: 订单号，同一订单号的办事记录会合并。
        :type order_no: str
        :param data: 模板json数据，对象信息请按照模板要求，其中color字段只对服务通知有效。
        :type data: JSON
        :param result_page_style_id: 结果页样式id，含结果页必填。
        :type result_page_style_id: Optional[str]
        :param deal_msg_style_id: 办事记录样式id，含办事记录必填。
        :type deal_msg_style_id: Optional[str]
        :param card_style_id: 页卡样式id，含页卡必填。
        :type card_style_id: Optional[str]
        :param url: 跳转链接，用于服务通知、结果页、待办提醒。
        :type url: Optional[str]
        :returns: CityServiceSendMsgDataResponse 对象中的 result_page_url 表示需跳转至该url，替代原有的服务结果页面。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CityServiceSendMsgDataResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/basic/api_cityservice_sendmsgdata.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/basic/api_cityservice_sendmsgdata.md
        """
        return self._request(
            "POST",
            "/cityservice/sendmsgdata",
            json=CityServiceSendMsgDataRequest(
                openid=openid,
                biz_template_id=biz_template_id,
                result_page_style_id=result_page_style_id,
                deal_msg_style_id=deal_msg_style_id,
                card_style_id=card_style_id,
                order_no=order_no,
                url=url,
                data=data,
            ).to_payload(),
            result_processor=account_response_parser(CityServiceSendMsgDataResponse),
        )

    @validate_request
    def cityserviceservicehomepath(
        self,
        page_type: int,
        src_channel: int,
        *,
        need_path_type: Optional[int] = None,
        device_type: Optional[int] = None,
        city_name: Optional[str] = None,
        content_name: Optional[str] = None,
        ext_params: Optional[List[JSON]] = None,
        service_id: Optional[int] = None,
        params: Optional[str] = None,
        city_id: Optional[str] = None,
    ) -> AccountResponse[CityServiceServiceHomePathResponse]:
        """接口英文名：cityserviceservicehomepath

        该接口用于获取城市服务限定页面链接。

        :param page_type: 获取城市服务路径类型。
        :type page_type: int
        :param src_channel: 跳转来源渠道。
        :type src_channel: int
        :param need_path_type: 获取h5 URL需填写1（OpenSDK不需要填写）。
        :type need_path_type: Optional[int]
        :param device_type: 获取h5 URL需填写2（OpenSDK不需要填写）。
        :type device_type: Optional[int]
        :param city_name: 城市名称，page_type为1、3、5时必填（城市名称以地级市为准）。
        :type city_name: Optional[str]
        :param content_name: 专题页名称，page_type为3时必填。
        :type content_name: Optional[str]
        :param ext_params: 附加参数，包括关键字等其他参数，page_type为5时必填。
            每个元素使用以下字段。

            - key（str，关键字的key名称置顶位keyword）
            - value（str，服务列表名称（以城市服务的标签名称为准））

        :type ext_params: Optional[List[JSON]]
        :param service_id: 服务id，page_type为0时必填。
        :type service_id: Optional[int]
        :param params: page_type=0 时必填。传 JSON 数组编码后的字符串，例如 ``'[{"key":"type","value":"11"}]'``，其中 key 为透传字段名，value 为对应值。
        :type params: Optional[str]
        :param city_id: 用户所在城市id(需与腾讯内部要是同一套编码)，page_type为0时可传。
        :type city_id: Optional[str]
        :returns: CityServiceServiceHomePathResponse 对象，包含 path、business_type、app_id、username 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CityServiceServiceHomePathResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/basic/api_cityserviceservicehomepath.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/basic/api_cityserviceservicehomepath.md
        """
        return self._request(
            "POST",
            "/cityservice/getservicepath",
            json=CityServiceServiceHomePathRequest(
                page_type=page_type,
                src_channel=src_channel,
                need_path_type=need_path_type,
                device_type=device_type,
                city_name=city_name,
                content_name=content_name,
                ext_params=ext_params,
                service_id=service_id,
                params=params,
                city_id=city_id,
            ).to_payload(),
            result_processor=account_response_parser(
                CityServiceServiceHomePathResponse
            ),
        )

    @validate_request
    def transportcode_getbusinessview(
        self, path_type: int
    ) -> AccountResponse[TransportCodeGetBusinessViewResponse]:
        """接口英文名：transportcode_getbusinessview

        该接口用于仿原生跳转。

        :param path_type: 需要跳转的页面。
        :type path_type: int
        :returns: TransportCodeGetBusinessViewResponse 对象，包含 business_type、query_string、expire_at。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[TransportCodeGetBusinessViewResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/basic/api_transportcode_getbusinessview.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/basic/api_transportcode_getbusinessview.md
        """
        return self._request(
            "POST",
            "/intp/transportcode/getbusinessview",
            json=TransportCodeGetBusinessViewRequest(path_type=path_type).to_payload(),
            result_processor=account_response_parser(
                TransportCodeGetBusinessViewResponse
            ),
        )
