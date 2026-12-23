"""微信小店店铺管理的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class MmecApiBasicInfoInfo(BaseResponse):
    """店铺信息.

    Attributes:
        nickname: 店铺名称。
        head_img_url: 店铺头像 URL。协议字段为 headimg_url。
        subject_type: 店铺类型。
        status: 店铺状态。
        username: 店铺原始 ID。
        is_local_life: 是否本地生活小店。0=否，1=是。
        open_timestamp: 开店时间戳。
    """

    nickname: Optional[str] = Field(None, description="店铺名称")
    head_img_url: Optional[str] = Field(
        None, alias="headimg_url", description="店铺头像 URL"
    )
    subject_type: Optional[str] = Field(None, description="店铺类型")
    status: Optional[str] = Field(None, description="店铺状态")
    username: Optional[str] = Field(None, description="店铺原始 ID")
    is_local_life: Optional[JSONNumber] = Field(
        None, description="是否本地生活小店。0=否，1=是"
    )
    open_timestamp: Optional[int] = Field(None, description="开店时间戳")


class MmecApiBasicInfoResponse(BaseResponse):
    """获取店铺基本信息的响应数据.

    Attributes:
        info: 店铺信息。
    """

    info: Optional[MmecApiBasicInfoInfo] = Field(None, description="店铺信息")


class GetShopH5UrlResponse(BaseResponse):
    """获取店铺H5链接的响应数据.

    Attributes:
        shop_h5_url: 店铺h5链接。协议字段为 shop_h5url。
    """

    shop_h5_url: Optional[str] = Field(
        None, alias="shop_h5url", description="店铺h5链接"
    )


class GetShopQrCodeResponse(BaseResponse):
    """获取店铺二维码的响应数据.

    Attributes:
        shop_qr_code: 店铺二维码链接。协议字段为 shop_qrcode。
    """

    shop_qr_code: Optional[str] = Field(
        None, alias="shop_qrcode", description="店铺二维码链接"
    )


class GetShopTagLinkResponse(BaseResponse):
    """获取店铺口令的响应数据.

    Attributes:
        shop_tag_link: 店铺微信口令。协议字段为 shop_taglink。
    """

    shop_tag_link: Optional[str] = Field(
        None, alias="shop_taglink", description="店铺微信口令"
    )


class GetShopH5UrlRequest(BaseRequest):
    """获取店铺H5链接的请求参数.

    Attributes:
        wecom_corp_id: 小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。
        wecom_user_id: 小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。
    """

    wecom_corp_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。",
    )
    wecom_user_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。",
    )


class GetShopQrCodeRequest(BaseRequest):
    """获取店铺二维码的请求参数.

    Attributes:
        wecom_corp_id: 小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。
        wecom_user_id: 小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。
        qr_code_type: 二维码类型。协议字段为 qrcode_type。
    """

    wecom_corp_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。",
    )
    wecom_user_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。",
    )
    qr_code_type: int = Field(alias="qrcode_type", description="二维码类型。")


class GetShopTagLinkRequest(BaseRequest):
    """获取店铺口令的请求参数.

    Attributes:
        wecom_corp_id: 小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。
        wecom_user_id: 小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。
    """

    wecom_corp_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。",
    )
    wecom_user_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。",
    )
