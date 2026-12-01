from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class MmecApiBasicInfoInfo(BaseResponse):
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
    info: Optional[MmecApiBasicInfoInfo] = Field(None, description="店铺信息")


class GetShopH5UrlResponse(BaseResponse):
    shop_h5_url: Optional[str] = Field(
        None, alias="shop_h5url", description="店铺h5链接"
    )


class GetShopQrCodeResponse(BaseResponse):
    shop_qr_code: Optional[str] = Field(
        None, alias="shop_qrcode", description="店铺二维码链接"
    )


class GetShopTagLinkResponse(BaseResponse):
    shop_tag_link: Optional[str] = Field(
        None, alias="shop_taglink", description="店铺微信口令"
    )


class GetShopH5UrlRequest(BaseRequest):
    wecom_corp_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。",
    )
    wecom_user_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。",
    )


class GetShopQrCodeRequest(BaseRequest):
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
    wecom_corp_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信id，获取方式见获取关联账号企微id。",
    )
    wecom_user_id: Optional[str] = Field(
        None,
        description="小店通过关联账号绑定的企业微信下的成员id，获取方式见获取关联账号企微id。",
    )
