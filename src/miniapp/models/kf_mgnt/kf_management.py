from typing import Annotated, List, Optional, Union

from pydantic import Field, model_validator

from wechat_sdk.core.models import BaseRequest, BaseResponse, text_width
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetBusinessBusinessInfo(BaseResponse):
    business_id: Optional[Union[str, int]] = Field(None, description="商户ID")
    account_name: Optional[str] = Field(None, description="商户账号名称")
    nickname: Optional[str] = Field(None, description="商户昵称，会在客户端会话里展示")
    icon_media_id: Optional[str] = Field(None, description="商户头像")
    icon_url: Optional[str] = Field(None, description="图标链接")


class GetBusinessResponse(BaseResponse):
    business_info: Optional[GetBusinessBusinessInfo] = Field(
        None, description="商户信息"
    )


class ListBusinessList(BaseResponse):
    business_id: Optional[Union[str, int]] = Field(None, description="商户ID")
    account_name: Optional[str] = Field(None, description="商户账号名称")
    nickname: Optional[str] = Field(None, description="商户昵称，会在客户端会话里展示")
    icon_media_id: Optional[str] = Field(None, description="商户头像")
    icon_url: Optional[str] = Field(None, description="图标链接")


class ListBusinessResponse(BaseResponse):
    list: Optional[List[ListBusinessList]] = Field(None, description="商户信息列表")


class RegisterBusinessResponse(BaseResponse):
    business_id: Optional[Union[str, int]] = Field(None, description="商户ID")


class GetBusinessRequest(BaseRequest):
    business_id: Optional[str] = Field(
        None,
        min_length=1,
        description="创建商户时得到的商户id,与account_name选填一个。",
    )
    account_name: Optional[str] = Field(
        None,
        min_length=1,
        description="创建商户时用到的account_name,与business_id选填一个。",
    )

    @model_validator(mode="after")
    def validate_identifier(self):
        if (self.business_id is None) == (self.account_name is None):
            raise ValueError("Provide exactly one of business_id and account_name")
        return self


class ListBusinessRequest(BaseRequest):
    offset: int = Field(ge=0, description="用于分页拉取，从0开始。")
    count: int = Field(le=200, description="一次拉取的商户个数，最多为200。")


class RegisterBusinessRequest(BaseRequest):
    account_name: str = Field(
        min_length=6,
        max_length=30,
        description="创建商户时用到，一个account_name只能创建一次，account_name为6-30字符，必须为英文、数字、或者下划线，区分大小写。",
    )
    nickname: Annotated[str, text_width(4, 30)] = Field(
        description="商户昵称，会在客户端会话里展示，4-30字符(中文视为2字符)，由中文、英文、数字组成。"
    )
    icon_media_id: str = Field(
        description="头像，图片类型，需要用临时素材接口得到，使用新增临时素材，为空则不更新头像。"
    )
    transfer_to_comm_kf: Optional[bool] = Field(
        None, alias="transfer_to_commkf", description="是否将消息转发到通用客服。"
    )


class UpdateBusinessRequest(BaseRequest):
    business_id: str = Field(description="创建商户时得到的商户id。")
    nickname: Optional[Annotated[str, text_width(4, 30)]] = Field(
        None,
        description="商户昵称，会在客户端会话里展示，4-30字符(中文视为2字符)，由中文、英文、数字组成。",
    )
    icon_media_id: Optional[str] = Field(
        None,
        description="头像，图片类型，需要用临时素材接口得到，使用新增临时素材，为空则不更新头像。",
    )
