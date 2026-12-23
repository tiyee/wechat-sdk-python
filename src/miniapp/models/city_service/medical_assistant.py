"""小程序城市服务就医助手的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, JSONObject, RequestFields, RequestObject
from ....core.models import StatusResponse as StatusResponse


class RedirectPageFields(RequestFields, total=False):
    """跳转页面设置.

    Attributes:
        page_type: 页面类型。
        url: 链接地址。
        app_id: 应用 AppID。
        fullpath: 完整路径。
    """

    page_type: Optional[str]
    url: Optional[str]
    app_id: Optional[str]
    fullpath: Optional[str]


class BusinessInfoFields(RequestFields, total=False):
    """业务字段.

    Attributes:
        pat_hospital_id: 用户在该医院就诊卡号。
        pat_name: 用户姓名。
        doc_name: 文档名称。
        department_name: 部门名称。
        department_location: 科室位置。
        appointment_time: 预约时间。
        memo: 就医须知。
        redirect_page: 医院跳转页面信息。
        elder_redirect_page: 医院适老化页面的跳转信息。
    """

    pat_hospital_id: Optional[str]
    pat_name: Optional[str]
    doc_name: Optional[str]
    department_name: Optional[str]
    department_location: Optional[str]
    appointment_time: Optional[str]
    memo: Optional[str]
    redirect_page: Optional[RedirectPageFields]
    elder_redirect_page: Optional[JSONObject]


class CityServiceSendChannelMsgRequest(BaseRequest):
    """根据就医业务状态向指定用户推送就医助手消息的请求参数.

    Attributes:
        status: 消息子状态(如：1501001-预约挂号成功通知)。
        open_id: 用户openid(公众号/小程序)。
        order_id: 业务方生成的唯一订单ID。
        msg_id: 消息唯一标识(需保证同用户同order_id下唯一)。
        app_id: 公众号appid(需开通就医助手)。
        business_id: 固定值150。
        business_info: 业务字段(不同status对应不同结构)。
    """

    status: int = Field(description="消息子状态(如：1501001-预约挂号成功通知)。")
    open_id: str = Field(description="用户openid(公众号/小程序)。")
    order_id: str = Field(description="业务方生成的唯一订单ID。")
    msg_id: str = Field(description="消息唯一标识(需保证同用户同order_id下唯一)。")
    app_id: str = Field(description="公众号appid(需开通就医助手)。")
    business_id: int = Field(description="固定值150。")
    business_info: Optional[RequestObject[BusinessInfoFields]] = Field(
        None, description="业务字段(不同status对应不同结构)。"
    )
