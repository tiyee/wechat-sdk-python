"""小程序城市服务基础服务的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONObject,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class ExtParamsFields(RequestFields, total=False):
    """附加参数条目.

    Attributes:
        key: 字段键名。
        value: 字段值。
    """

    key: Optional[str]
    value: Optional[str]


class CheckRealNameInfoResponse(BaseResponse):
    """校验实名信息的响应数据.

    Attributes:
        verify_open_id: openid 验证结果，有多个结果时用分号;连接。协议字段为 verify_openid。
        verify_real_name: real_name 校验结果，当verify_openid 为V_OP_NM_MA 时返回。
    """

    verify_open_id: Optional[str] = Field(
        None,
        alias="verify_openid",
        description="openid 验证结果，有多个结果时用分号;连接",
    )
    verify_real_name: Optional[str] = Field(
        None, description="real_name 校验结果，当verify_openid 为V_OP_NM_MA 时返回"
    )


class CityServiceSendMsgDataResponse(BaseResponse):
    """向城市服务用户发送业务消息的响应数据.

    Attributes:
        result_page_url: 需跳转至该url，替代原有的服务结果页面。
    """

    result_page_url: Optional[str] = Field(
        None, description="需跳转至该url，替代原有的服务结果页面"
    )


class CityServiceServiceHomePathResponse(BaseResponse):
    """获取城市服务限定页面链接的响应数据.

    Attributes:
        path: 结果路径。
        business_type: 类型。
        app_id: 小程序 id，page_type为5时返回。
        username: 原始id，page_type为5时返回。
        query_string: path的参数，page_type为0时返回。
        bussiness_type: 业务类型。
    """

    path: Optional[str] = Field(None, description="结果路径")
    business_type: Optional[str] = Field(None, description="类型")
    app_id: Optional[str] = Field(None, description="小程序 id，page_type为5时返回")
    username: Optional[str] = Field(None, description="原始id，page_type为5时返回")
    query_string: Optional[str] = Field(
        None, description="path的参数，page_type为0时返回"
    )
    bussiness_type: Optional[str] = Field(None, description="业务类型")


class TransportCodeGetBusinessViewResponse(BaseResponse):
    """仿原生跳转的响应数据.

    Attributes:
        business_type: 业务类型。
        query_string: 调用仿原生小程序时使用的参数。
        expire_at: 返回 query_string 的到期时间（uinx时间戳）。
    """

    business_type: Optional[str] = Field(None, description="业务类型")
    query_string: Optional[str] = Field(
        None, description="调用仿原生小程序时使用的参数"
    )
    expire_at: Optional[int] = Field(
        None, description="返回 query_string 的到期时间（uinx时间戳）"
    )


class CheckRealNameInfoRequest(BaseRequest):
    """校验实名信息的请求参数.

    Attributes:
        open_id: 用户在业务方下的openid，与申请权限时提供的业务方的小程序appid保持一致。
        real_name: 需要校验的姓名。
        cred_id: 需要校验的证件号。
        cred_type: 默认为1，即身份证，目前暂只支持身份证。
        code: 通过小程序回跳获取的code参数。
    """

    open_id: str = Field(
        alias="openid",
        description="用户在业务方下的openid，与申请权限时提供的业务方的小程序appid保持一致。",
    )
    real_name: str = Field(description="需要校验的姓名。")
    cred_id: str = Field(description="需要校验的证件号。")
    cred_type: str = Field("1", description="默认为1，即身份证，目前暂只支持身份证。")
    code: str = Field(description="通过小程序回跳获取的code参数。")


class CityServiceSendMsgDataRequest(BaseRequest):
    """向城市服务用户发送业务消息的请求参数.

    Attributes:
        open_id: 用户唯一标识。协议字段为 openid。
        biz_template_id: 城市服务分配给公众号的模板id。
        result_page_style_id: 结果页样式id，含结果页必填。
        deal_msg_style_id: 办事记录样式id，含办事记录必填。
        card_style_id: 页卡样式id，含页卡必填。
        order_no: 订单号，同一订单号的办事记录会合并。
        url: 跳转链接，用于服务通知、结果页、待办提醒。
        data: 模板json数据，对象信息请按照模板要求，其中color字段只对服务通知有效。
    """

    open_id: str = Field(alias="openid", description="用户唯一标识。")
    biz_template_id: str = Field(description="城市服务分配给公众号的模板id。")
    result_page_style_id: Optional[str] = Field(
        None, description="结果页样式id，含结果页必填。"
    )
    deal_msg_style_id: Optional[str] = Field(
        None, description="办事记录样式id，含办事记录必填。"
    )
    card_style_id: Optional[str] = Field(None, description="页卡样式id，含页卡必填。")
    order_no: str = Field(description="订单号，同一订单号的办事记录会合并。")
    url: Optional[str] = Field(
        None, description="跳转链接，用于服务通知、结果页、待办提醒。"
    )
    data: JSONObject = Field(
        description="模板json数据，对象信息请按照模板要求，其中color字段只对服务通知有效。"
    )


class CityServiceServiceHomePathRequest(BaseRequest):
    """获取城市服务限定页面链接的请求参数.

    Attributes:
        page_type: 获取城市服务路径类型。
        src_channel: 跳转来源渠道。
        need_path_type: 获取h5 URL需填写1（OpenSDK不需要填写）。
        device_type: 获取h5 URL需填写2（OpenSDK不需要填写）。
        city_name: 城市名称，page_type为1、3、5时必填（城市名称以地级市为准）。
        content_name: 专题页名称，page_type为3时必填。
        ext_params: 附加参数，包括关键字等其他参数，page_type为5时必填。
        service_id: 服务id，page_type为0时必填。
        params: page_type=0 时必填。传 JSON 数组编码后的字符串，例如 ``'[{"key":"type","value":"11"}]'``，其中 key 为透传字段名，value 为对应值。
        city_id: 用户所在城市id(需与腾讯内部要是同一套编码)，page_type为0时可传。
    """

    page_type: int = Field(description="获取城市服务路径类型。")
    src_channel: int = Field(description="跳转来源渠道。")
    need_path_type: Optional[int] = Field(
        None, description="获取h5 URL需填写1（OpenSDK不需要填写）。"
    )
    device_type: Optional[int] = Field(
        None, description="获取h5 URL需填写2（OpenSDK不需要填写）。"
    )
    city_name: Optional[str] = Field(
        None, description="城市名称，page_type为1、3、5时必填（城市名称以地级市为准）。"
    )
    content_name: Optional[str] = Field(
        None, description="专题页名称，page_type为3时必填。"
    )
    ext_params: Optional[List[RequestObject[ExtParamsFields]]] = Field(
        None, description="附加参数，包括关键字等其他参数，page_type为5时必填。"
    )
    service_id: Optional[int] = Field(None, description="服务id，page_type为0时必填。")
    params: Optional[str] = Field(
        None,
        description='page_type=0 时必填。传 JSON 数组编码后的字符串，例如 ``\'[{"key":"type","value":"11"}]\'``，其中 key 为透传字段名，value 为对应值。',
    )
    city_id: Optional[str] = Field(
        None,
        description="用户所在城市id(需与腾讯内部要是同一套编码)，page_type为0时可传。",
    )


class TransportCodeGetBusinessViewRequest(BaseRequest):
    """仿原生跳转的请求参数.

    Attributes:
        path_type: 需要跳转的页面。
    """

    path_type: int = Field(description="需要跳转的页面。")
