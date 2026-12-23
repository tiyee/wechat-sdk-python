"""微信小店公共字段的数据模型."""

from typing import Annotated, Optional

from pydantic import Field

from ...core.models import (
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
)


class WaybillTemplateInfo(RequestFields, total=False):
    """电子面单模板信息.

    Attributes:
        template_desc: 模板描述。
        template_type: 模板类型。
    """

    template_desc: Annotated[Optional[str], Field(default="一联单标准模板")]
    template_type: Annotated[Optional[str], Field(default="single")]


class CategoryApplicationInfo(RequestFields, total=False):
    """类目申请资料.

    Attributes:
        baobeihan: 报备函，最大长度为 10。
        jingyingzhengming: 经营证明，最大长度为 10。
        daihuokoubei: 带货口碑，最大长度为 10。
        ruzhuzhizhi: 入驻资质，最大长度为 10。
        jingyingliushui: 经营流水，最大长度为 10。
        buchongcailiao: 补充材料，最大长度为 10。
    """

    baobeihan: Optional[Annotated[list[JSONValue], Field(max_length=10)]]
    jingyingzhengming: Optional[Annotated[list[JSONValue], Field(max_length=10)]]
    daihuokoubei: Optional[Annotated[list[JSONValue], Field(max_length=10)]]
    ruzhuzhizhi: Optional[Annotated[list[JSONValue], Field(max_length=10)]]
    jingyingliushui: Optional[Annotated[list[JSONValue], Field(max_length=10)]]
    buchongcailiao: Optional[Annotated[list[JSONValue], Field(max_length=10)]]


class ProductSkuFields(RequestFields, total=False):
    """商品的 SKU 信息.

    Attributes:
        sale_price: 销售价格，最大值为 1000000000。
        sku_code: SKU 编码，最大长度为 100。
    """

    sale_price: Optional[Annotated[JSONNumber, Field(le=1000000000)]]
    sku_code: Optional[Annotated[str, Field(max_length=100)]]


class GetAddressAddressDetailAddressInfo(BaseResponse):
    """收发货地址详情.

    Attributes:
        user_name: 收货人姓名。
        postal_code: 邮编。
        province_name: 国标收货地址第一级地址，可调用获取地址编码获取。
        city_name: 国标收货地址第二级地址，可调用获取地址编码获取。
        county_name: 国标收货地址第三级地址，可调用获取地址编码获取。
        detail_info: 详细收货地址信息。
        national_code: 收货地址国家码。
        tel_number: 收货人手机号码。
        lat: 纬度。
        lng: 经度。
        house_number: 门牌号。
    """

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
