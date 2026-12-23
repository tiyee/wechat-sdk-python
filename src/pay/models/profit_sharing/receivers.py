"""微信支付分账接收方的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse


class AddResponse(BaseResponse):
    """添加分账接收方的响应数据.

    Attributes:
        type: 接收方类型。
        account: 接收方账号。
        name: 分账接收方全称。
        relation_type: 与分账方的关系类型。
        custom_relation: 自定义的分账关系。
    """

    type: str = Field(description="接收方类型")
    account: str = Field(max_length=64, description="接收方账号")
    name: Optional[str] = Field(None, max_length=1024, description="分账接收方全称")
    relation_type: str = Field(description="与分账方的关系类型")
    custom_relation: Optional[str] = Field(
        None, max_length=10, description="自定义的分账关系"
    )


class DeleteResponse(BaseResponse):
    """删除分账接收方的响应数据.

    Attributes:
        type: 接收方类型。
        account: 接收方账号。
    """

    type: str = Field(description="接收方类型")
    account: str = Field(max_length=64, description="接收方账号")


class AddRequest(BaseRequest):
    """添加分账接收方的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        type: 接收方类型。
        account: 接收方账号。
        name: 分账接收方全称。
        relation_type: 与分账方的关系类型。
        custom_relation: 自定义的分账关系。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    type: str = Field(description="接收方类型。")
    account: str = Field(description="接收方账号。")
    name: Optional[str] = Field(None, description="分账接收方全称。")
    relation_type: str = Field(description="与分账方的关系类型。")
    custom_relation: Optional[str] = Field(None, description="自定义的分账关系。")


class DeleteRequest(BaseRequest):
    """删除分账接收方的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        type: 接收方类型。
        account: 接收方账号。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    type: str = Field(description="接收方类型。")
    account: str = Field(description="接收方账号。")
