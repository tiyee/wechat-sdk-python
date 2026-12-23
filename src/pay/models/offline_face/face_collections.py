"""微信支付线下刷脸收款的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse


class GetCollectionsParams(BaseRequest):
    """查询机构重采用户列表的查询参数.

    Attributes:
        organization_id: 机构ID。
        offset: 列表偏移。
        limit: 资源个数。
    """

    organization_id: str = Field(min_length=1, description="机构ID")
    offset: Optional[int] = Field(None, ge=0, description="列表偏移")
    limit: Optional[int] = Field(None, ge=0, description="资源个数")


class GetCollectionResponse(BaseResponse):
    """查询人脸重采请求的响应数据.

    Attributes:
        collection_id: 重采ID。
        user_id: 刷脸用户ID。
        organization_id: 机构ID。
        collection_state: 重采状态。
        register_photo_upload_time: 注册照上传时间。
        confirm_time: 支付用户确认时间。
    """

    collection_id: str = Field(description="重采ID")
    user_id: str = Field(description="刷脸用户ID")
    organization_id: str = Field(description="机构ID")
    collection_state: str = Field(description="重采状态")
    register_photo_upload_time: Optional[str] = Field(
        None, description="注册照上传时间"
    )
    confirm_time: Optional[str] = Field(None, description="支付用户确认时间")


class GetCollectionsFaceCollections(BaseResponse):
    """重采条目.

    Attributes:
        collection_id: 重采ID。
        user_id: 刷脸用户ID。
        organization_id: 机构ID。
        collection_state: 重采状态。
        register_photo_upload_time: 注册照上传时间。
        confirm_time: 支付用户确认时间。
    """

    collection_id: str = Field(description="重采ID")
    user_id: str = Field(description="刷脸用户ID")
    organization_id: str = Field(description="机构ID")
    collection_state: str = Field(description="重采状态")
    register_photo_upload_time: Optional[str] = Field(
        None, description="注册照上传时间"
    )
    confirm_time: Optional[str] = Field(None, description="支付用户确认时间")


class GetCollectionsResponse(BaseResponse):
    """查询机构重采用户列表的响应数据.

    Attributes:
        face_collections: 重采列表。
    """

    face_collections: list[GetCollectionsFaceCollections] = Field(
        description="重采列表"
    )
