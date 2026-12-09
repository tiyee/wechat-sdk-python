from typing import Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class SubmitBannerApplyBannerBannerBannerFields(RequestFields, total=False):
    img_url: Optional[str]
    title: Optional[str]
    description: Optional[str]


class ProductFields(RequestFields, total=False):
    product_id: Optional[JSONNumber]


class FinderFields(RequestFields, total=False):
    finder_user_name: Optional[str]
    feed_id: Optional[str]


class OfficialAccountFields(RequestFields, total=False):
    url: Optional[str]


class SubmitBannerApplyBannerBannerFields(RequestFields, total=False):
    banner: Optional[SubmitBannerApplyBannerBannerBannerFields]
    type: Optional[JSONNumber]
    product: Optional[ProductFields]
    finder: Optional[FinderFields]
    official_account: Optional[OfficialAccountFields]


class BannerFields(RequestFields, total=False):
    banner: Optional[list[SubmitBannerApplyBannerBannerFields]]
    scale: Optional[JSONNumber]
    title: Optional[str]


class SubmitBannerApplyResponse(BaseResponse):
    apply_id: Optional[int] = Field(None, description="申请编号")


class GetBannerBannerBannerBanner(BaseResponse):
    img_url: Optional[str] = Field(None, description="图片 url")
    title: Optional[str] = Field(None, description="标题")
    description: Optional[str] = Field(None, description="描述")


class GetBannerBannerBannerProduct(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品 ID")


class GetBannerBannerBannerFinder(BaseResponse):
    finder_user_name: Optional[str] = Field(None, description="视频号 ID")
    feed_id: Optional[str] = Field(None, description="视频号视频的唯一标识")


class GetBannerBannerBannerOfficialAccount(BaseResponse):
    url: Optional[str] = Field(None, description="公众号文章 url")


class GetBannerBannerBanner(BaseResponse):
    banner: Optional[GetBannerBannerBannerBanner] = Field(
        None, description="精选展示位"
    )
    type: Optional[int] = Field(
        None, description="展示位类型。1=商品，3=视频号，4=公众号"
    )
    product: Optional[GetBannerBannerBannerProduct] = Field(None, description="商品")
    finder: Optional[GetBannerBannerBannerFinder] = Field(
        None, description="视频号信息"
    )
    official_account: Optional[GetBannerBannerBannerOfficialAccount] = Field(
        None, description="公众号信息"
    )


class GetBannerBanner(BaseResponse):
    banner: Optional[list[GetBannerBannerBanner]] = Field(
        None, description="精选展示位"
    )
    scale: Optional[JSONNumber] = Field(
        None, description="当前生效的展示位的展示样式。1=小图模式，2=大图模式"
    )


class GetBannerApplyBanner(BaseResponse):
    banner: Optional[GetBannerBannerBanner] = Field(None, description="精选展示位")
    audit_state: Optional[JSONNumber] = Field(
        None, description="审核状态。1=审核中，2=审核驳回"
    )
    audit_desc: Optional[str] = Field(None, description="审核结果描述")


class GetBannerApply(BaseResponse):
    apply_id: Optional[int] = Field(None, description="申请编号")
    state: Optional[JSONNumber] = Field(
        None, description="申请状态。1=审核中，2=审核驳回"
    )
    banner: Optional[list[GetBannerApplyBanner]] = Field(
        None, description="精选展示位申请明细"
    )
    scale: Optional[JSONNumber] = Field(
        None, description="展示位的展示样式。1=小图模式，2=大图模式"
    )


class GetBannerResponse(BaseResponse):
    banner: Optional[GetBannerBanner] = Field(None, description="当前生效的展示位")
    apply: Optional[GetBannerApply] = Field(None, description="最近一次流程中的申请")


class SubmitBannerApplyRequest(BaseRequest):
    banner: RequestObject[BannerFields] = Field(description="精选展示位。")


class CancelBannerApplyRequest(BaseRequest):
    apply_id: int = Field(description="申请编号。")
