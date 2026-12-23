"""微信小店首页横幅的数据模型."""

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
    """首页横幅的展示内容.

    Attributes:
        img_url: 图片地址。
        title: 标题。
        description: 描述。
    """

    img_url: Optional[str]
    title: Optional[str]
    description: Optional[str]


class ProductFields(RequestFields, total=False):
    """活动商品信息.

    Attributes:
        product_id: 商品 ID。
    """

    product_id: Optional[JSONNumber]


class FinderFields(RequestFields, total=False):
    """关联的视频号.

    Attributes:
        finder_user_name: 视频号账号。
        feed_id: 动态 ID。
    """

    finder_user_name: Optional[str]
    feed_id: Optional[str]


class OfficialAccountFields(RequestFields, total=False):
    """关联的公众号.

    Attributes:
        url: 链接地址。
    """

    url: Optional[str]


class SubmitBannerApplyBannerBannerFields(RequestFields, total=False):
    """提交审核的横幅配置.

    Attributes:
        banner: 横幅信息。
        type: 类型。
        product: 商品信息。
        finder: 视频号信息。
        official_account: 公众号信息。
    """

    banner: Optional[SubmitBannerApplyBannerBannerBannerFields]
    type: Optional[JSONNumber]
    product: Optional[ProductFields]
    finder: Optional[FinderFields]
    official_account: Optional[OfficialAccountFields]


class BannerFields(RequestFields, total=False):
    """精选展示位的字段.

    Attributes:
        banner: 横幅信息。
        scale: 缩放比例。
        title: 标题。
    """

    banner: Optional[list[SubmitBannerApplyBannerBannerFields]]
    scale: Optional[JSONNumber]
    title: Optional[str]


class SubmitBannerApplyResponse(BaseResponse):
    """提交精选展示位申请的响应数据.

    Attributes:
        apply_id: 申请编号。
    """

    apply_id: Optional[int] = Field(None, description="申请编号")


class GetBannerBannerBannerBanner(BaseResponse):
    """精选展示位的字段.

    Attributes:
        img_url: 图片 url。
        title: 标题。
        description: 描述。
    """

    img_url: Optional[str] = Field(None, description="图片 url")
    title: Optional[str] = Field(None, description="标题")
    description: Optional[str] = Field(None, description="描述")


class GetBannerBannerBannerProduct(BaseResponse):
    """商品的字段.

    Attributes:
        product_id: 商品 ID。
    """

    product_id: Optional[int] = Field(None, description="商品 ID")


class GetBannerBannerBannerFinder(BaseResponse):
    """视频号信息.

    Attributes:
        finder_user_name: 视频号 ID。
        feed_id: 视频号视频的唯一标识。
    """

    finder_user_name: Optional[str] = Field(None, description="视频号 ID")
    feed_id: Optional[str] = Field(None, description="视频号视频的唯一标识")


class GetBannerBannerBannerOfficialAccount(BaseResponse):
    """公众号信息.

    Attributes:
        url: 公众号文章 url。
    """

    url: Optional[str] = Field(None, description="公众号文章 url")


class GetBannerBannerBanner(BaseResponse):
    """精选展示位条目.

    Attributes:
        banner: 精选展示位。
        type: 展示位类型。1=商品，3=视频号，4=公众号。
        product: 商品。
        finder: 视频号信息。
        official_account: 公众号信息。
    """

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
    """店铺首页横幅.

    Attributes:
        banner: 精选展示位。
        scale: 当前生效的展示位的展示样式。1=小图模式，2=大图模式。
    """

    banner: Optional[list[GetBannerBannerBanner]] = Field(
        None, description="精选展示位"
    )
    scale: Optional[JSONNumber] = Field(
        None, description="当前生效的展示位的展示样式。1=小图模式，2=大图模式"
    )


class GetBannerApplyBanner(BaseResponse):
    """精选展示位申请明细条目.

    Attributes:
        banner: 精选展示位。
        audit_state: 审核状态。1=审核中，2=审核驳回。
        audit_desc: 审核结果描述。
    """

    banner: Optional[GetBannerBannerBanner] = Field(None, description="精选展示位")
    audit_state: Optional[JSONNumber] = Field(
        None, description="审核状态。1=审核中，2=审核驳回"
    )
    audit_desc: Optional[str] = Field(None, description="审核结果描述")


class GetBannerApply(BaseResponse):
    """最近一次流程中的申请的字段.

    Attributes:
        apply_id: 申请编号。
        state: 申请状态。1=审核中，2=审核驳回。
        banner: 精选展示位申请明细。
        scale: 展示位的展示样式。1=小图模式，2=大图模式。
    """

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
    """查询精选展示位的响应数据.

    Attributes:
        banner: 当前生效的展示位。
        apply: 最近一次流程中的申请。
    """

    banner: Optional[GetBannerBanner] = Field(None, description="当前生效的展示位")
    apply: Optional[GetBannerApply] = Field(None, description="最近一次流程中的申请")


class SubmitBannerApplyRequest(BaseRequest):
    """提交精选展示位申请的请求参数.

    Attributes:
        banner: 精选展示位。
    """

    banner: RequestObject[BannerFields] = Field(description="精选展示位。")


class CancelBannerApplyRequest(BaseRequest):
    """撤销精选展示位申请的请求参数.

    Attributes:
        apply_id: 申请编号。
    """

    apply_id: int = Field(description="申请编号。")
