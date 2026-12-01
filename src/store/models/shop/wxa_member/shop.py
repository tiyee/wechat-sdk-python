from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class V3GetWxaInfoInfoPaths(BaseResponse):
    register_path: Optional[str] = Field(None, description="小程序会员注册页面路径")
    rights_path: Optional[str] = Field(None, description="小程序会员权益页面路径")


class V3GetWxaInfoInfoDisplayInfo(BaseResponse):
    order_page_display: Optional[int] = Field(
        None, description="下单页权益展示开关，1 为开，2 为关"
    )


class V3GetWxaInfoInfo(BaseResponse):
    paths: Optional[V3GetWxaInfoInfoPaths] = Field(None, description="小程序会员信息")
    whitelist_open_ids: Optional[list[str]] = Field(
        None, alias="whitelist_openids", description="小程序测试白名单用户 openid 列表"
    )
    display_info: Optional[V3GetWxaInfoInfoDisplayInfo] = Field(
        None, description="下单页权益"
    )


class V3GetWxaInfoResponse(BaseResponse):
    wxa_app_id: Optional[str] = Field(
        None, alias="wxa_appid", description="关联的小程序 appid"
    )
    info: Optional[V3GetWxaInfoInfo] = Field(None, description="关联小程序信息")
    state: Optional[JSONNumber] = Field(
        None, description="状态，1:上线,2:未上线,3:上线前测试状态"
    )
