from typing import Annotated, Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
)


class WaybillTemplateInfo(RequestFields, total=False):
    template_desc: Annotated[Optional[str], Field(default="一联单标准模板")]
    template_type: Annotated[Optional[str], Field(default="single")]


class CategoryApplicationInfo(RequestFields, total=False):
    baobeihan: Optional[Annotated[list[JSONValue], Field(max_length=10)]]
    jingyingzhengming: Optional[Annotated[list[JSONValue], Field(max_length=10)]]
    daihuokoubei: Optional[Annotated[list[JSONValue], Field(max_length=10)]]
    ruzhuzhizhi: Optional[Annotated[list[JSONValue], Field(max_length=10)]]
    jingyingliushui: Optional[Annotated[list[JSONValue], Field(max_length=10)]]
    buchongcailiao: Optional[Annotated[list[JSONValue], Field(max_length=10)]]


class ProductSkuFields(RequestFields, total=False):
    sale_price: Optional[Annotated[JSONNumber, Field(le=1000000000)]]
    sku_code: Optional[Annotated[str, Field(max_length=100)]]


class GetAddressAddressDetailAddressInfo(BaseResponse):
    user_name: Optional[str] = Field(None, description="收货人姓名")
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(
        None, description="国标收货地址第一级地址，可调用获取地址编码获取"
    )
    city_name: Optional[str] = Field(
        None, description="国标收货地址第二级地址，可调用获取地址编码获取"
    )
    county_name: Optional[str] = Field(
        None, description="国标收货地址第三级地址，可调用获取地址编码获取"
    )
    detail_info: Optional[str] = Field(None, description="详细收货地址信息")
    national_code: Optional[str] = Field(None, description="收货地址国家码")
    tel_number: Optional[str] = Field(None, description="收货人手机号码")
    lat: Optional[JSONNumber] = Field(None, description="纬度")
    lng: Optional[JSONNumber] = Field(None, description="经度")
    house_number: Optional[str] = Field(None, description="门牌号")
