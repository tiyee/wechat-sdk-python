# Generated from src/miniapp/api/city_service/medical_assistant.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.city_service.medical_assistant import (
    CityServiceSendChannelMsgRequest,
    StatusResponse,
)


class MedicalAssistantAPI(MiniAppAPI):
    @validate_request
    async def city_service_send_channel_msg(
        self,
        status: int,
        open_id: str,
        order_id: str,
        msg_id: str,
        app_id: str,
        business_id: int,
        *,
        business_info: Optional[JSON] = None,
    ) -> StatusResponse:
        """接口英文名：cityservice_sendchannelmsg

        该接口用于消息推送接口。

        :param status: 消息子状态(如：1501001-预约挂号成功通知)。
        :type status: int
        :param open_id: 用户openid(公众号/小程序)。
        :type open_id: str
        :param order_id: 业务方生成的唯一订单ID。
        :type order_id: str
        :param msg_id: 消息唯一标识(需保证同用户同order_id下唯一)。
        :type msg_id: str
        :param app_id: 公众号appid(需开通就医助手)。
        :type app_id: str
        :param business_id: 固定值150。
        :type business_id: int
        :param business_info: 业务字段(不同status对应不同结构)。

            - pat_hospital_id（str，用户在该医院就诊卡号）
            - pat_name（str，用户姓名）
            - doc_name（str，医生姓名，如果暂无具体分配的医生，则填医生级别（如主治医生））
            - department_name（str，科室名称，含楼栋楼层（如果有））
            - department_location（str，科室位置）
            - appointment_time（str，预约时间）
            - memo（str，就医须知）
            - redirect_page（对象，医院跳转页面信息）
            - elder_redirect_page（对象，医院适老化页面的跳转信息）

        :type business_info: Optional[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/medicalassistant/api_cityservice_sendchannelmsg.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cityservice/medicalassistant/api_cityservice_sendchannelmsg.md
        """
        return await self._arequest(
            "POST",
            "/cityservice/sendchannelmsg",
            json=CityServiceSendChannelMsgRequest(
                status=status,
                open_id=open_id,
                order_id=order_id,
                msg_id=msg_id,
                app_id=app_id,
                business_id=business_id,
                business_info=business_info,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
