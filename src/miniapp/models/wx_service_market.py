from typing import Optional

from pydantic import ConfigDict, Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class InvokeServiceResponse(BaseResponse):
    data: Optional[str] = Field(None, description="回包信息")
    request_id: Optional[str] = Field(None, description="异步调用才会返回，唯一id")


class ServiceMarketRetrieveResponse(BaseResponse):
    data: Optional[str] = Field(None, description="回包信息")
    request_id: Optional[str] = Field(None, description="唯一id")


class InvokeServiceRequest(BaseRequest):
    model_config = ConfigDict(validate_by_name=True)

    service: str = Field(
        description="服务 ID，在每个接口详情页面中均可以找到服务id，请查看文档末尾截图。"
    )
    api: str = Field(description="接口名。")
    data: JSONObject = Field(
        description="服务提供方接口定义的 JSON 格式的数据，请看每个服务的接口文档详情。"
    )
    client_msg_id: str = Field(description="随机字符串 ID，调用方请求的唯一标识。")
    async_: Optional[bool] = Field(
        None, alias="async", description="是否是异步API，当是异步调用时，必须填true。"
    )


class ServiceMarketRetrieveRequest(BaseRequest):
    request_id: str = Field(description="调用接口invokeService接口返回的request_id。")
