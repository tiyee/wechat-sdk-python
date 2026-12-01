from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class AddResponse(BaseResponse):
    type: str = Field(description="接收方类型")
    account: str = Field(max_length=64, description="接收方账号")
    name: Optional[str] = Field(None, max_length=1024, description="分账接收方全称")
    relation_type: str = Field(description="与分账方的关系类型")
    custom_relation: Optional[str] = Field(
        None, max_length=10, description="自定义的分账关系"
    )


class DeleteResponse(BaseResponse):
    type: str = Field(description="接收方类型")
    account: str = Field(max_length=64, description="接收方账号")


class AddRequest(BaseRequest):
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    type: str = Field(description="接收方类型。")
    account: str = Field(description="接收方账号。")
    name: Optional[str] = Field(None, description="分账接收方全称。")
    relation_type: str = Field(description="与分账方的关系类型。")
    custom_relation: Optional[str] = Field(None, description="自定义的分账关系。")


class DeleteRequest(BaseRequest):
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    type: str = Field(description="接收方类型。")
    account: str = Field(description="接收方账号。")
