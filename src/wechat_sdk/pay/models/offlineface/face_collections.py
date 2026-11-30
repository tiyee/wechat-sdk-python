from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class GetCollectionsParams(BaseRequest):
    organization_id: str = Field(min_length=1, description="机构ID")
    offset: Optional[int] = Field(None, ge=0, description="列表偏移")
    limit: Optional[int] = Field(None, ge=0, description="资源个数")


class GetCollectionResponse(BaseResponse):
    collection_id: str = Field(description="重采ID")
    user_id: str = Field(description="刷脸用户ID")
    organization_id: str = Field(description="机构ID")
    collection_state: str = Field(description="重采状态")
    register_photo_upload_time: Optional[str] = Field(
        None, description="注册照上传时间"
    )
    confirm_time: Optional[str] = Field(None, description="支付用户确认时间")


class GetCollectionsFaceCollections(BaseResponse):
    collection_id: str = Field(description="重采ID")
    user_id: str = Field(description="刷脸用户ID")
    organization_id: str = Field(description="机构ID")
    collection_state: str = Field(description="重采状态")
    register_photo_upload_time: Optional[str] = Field(
        None, description="注册照上传时间"
    )
    confirm_time: Optional[str] = Field(None, description="支付用户确认时间")


class GetCollectionsResponse(BaseResponse):
    face_collections: list[GetCollectionsFaceCollections] = Field(
        description="重采列表"
    )
