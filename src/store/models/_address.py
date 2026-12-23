"""微信小店地址的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ...core.models import StatusResponse as StatusResponse
from ._shared import GetAddressAddressDetailAddressInfo


class AddressInfoFields(RequestFields, total=False):
    """地址的行政区划信息.

    Attributes:
        user_name: 用户名称。
        postal_code: 邮政编码。
        province_name: 省份名称。
        city_name: 城市名称。
        county_name: 区县名称。
        detail_info: 详情信息。
        national_code: 国家或地区代码。
        tel_number: 电话号码。
        lat: 纬度。
        lng: 经度。
        house_number: 门牌号。
    """

    user_name: Optional[str]
    postal_code: Optional[str]
    province_name: Optional[str]
    city_name: Optional[str]
    county_name: Optional[str]
    detail_info: Optional[str]
    national_code: Optional[str]
    tel_number: Optional[str]
    lat: Optional[JSONNumber]
    lng: Optional[JSONNumber]
    house_number: Optional[str]


class AddressTypeFields(RequestFields, total=False):
    """地址类型设置.

    Attributes:
        same_city: 同城信息。
        pickup: 取件信息。
    """

    same_city: Optional[JSONNumber]
    pickup: Optional[JSONNumber]


class AddressDetailFields(RequestFields, total=False):
    """地址信息.

    Attributes:
        address_id: 地址 ID。
        name: 联系人姓名。
        address_info: 地区信息。
        landline: 固定电话。
        send_addr: 是否用作发货地址。
        default_send: 是否为默认发货地址。
        recv_addr: 是否用作收货地址。
        default_recv: 是否为默认收货地址。
        create_time: 创建时间。
        update_time: 更新时间。
        address_type: 线下配送地址类型。
    """

    address_id: Optional[JSONNumber]
    name: Optional[str]
    address_info: Optional[AddressInfoFields]
    landline: Optional[str]
    send_addr: Optional[bool]
    default_send: Optional[bool]
    recv_addr: Optional[bool]
    default_recv: Optional[bool]
    create_time: Optional[JSONNumber]
    update_time: Optional[JSONNumber]
    address_type: Optional[AddressTypeFields]


class AddAddressResponse(BaseResponse):
    """添加地址的响应数据.

    Attributes:
        address_id: 新的地址id。
    """

    address_id: Optional[str] = Field(None, description="新的地址id")


class GetAddressListResponse(BaseResponse):
    """获取地址列表的响应数据.

    Attributes:
        address_id_list: 地址id列表。
    """

    address_id_list: Optional[list[str]] = Field(None, description="地址id列表")


class GetAddressAddressDetailAddressType(BaseResponse):
    """线下配送地址类型的字段.

    Attributes:
        same_city: 1:表示同城配送。
        pickup: 1:表示用户自提。
    """

    same_city: Optional[JSONNumber] = Field(None, description="1:表示同城配送")
    pickup: Optional[JSONNumber] = Field(None, description="1:表示用户自提")


class GetAddressAddressDetail(BaseResponse):
    """地址详情.

    Attributes:
        address_id: 地址id。
        name: 联系人姓名。
        address_info: 地区信息。
        landline: 座机。
        send_addr: 是否用作发货地址。
        default_send: 是否为默认发货地址。
        recv_addr: 是否用作收货地址。
        default_recv: 是否为默认收货地址。
        create_time: 创建时间戳（秒）。
        update_time: 更新时间戳（秒）。
        address_type: 线下配送地址类型。
        remark: 备注。
    """

    address_id: Optional[int] = Field(None, description="地址id")
    name: Optional[str] = Field(None, description="联系人姓名")
    address_info: Optional[GetAddressAddressDetailAddressInfo] = Field(
        None, description="地区信息"
    )
    landline: Optional[str] = Field(None, description="座机")
    send_addr: Optional[Union[bool, int]] = Field(None, description="是否为发货地址")
    default_send: Optional[Union[bool, int]] = Field(
        None, description="是否为默认发货地址"
    )
    recv_addr: Optional[Union[bool, int]] = Field(None, description="是否为收货地址")
    default_recv: Optional[Union[bool, int]] = Field(
        None, description="是否为默认收货地址"
    )
    create_time: Optional[int] = Field(None, description="创建时间戳（秒）")
    update_time: Optional[int] = Field(None, description="更新时间戳（秒）")
    address_type: Optional[GetAddressAddressDetailAddressType] = Field(
        None, description="线下配送地址类型"
    )
    remark: Optional[str] = Field(None, description="备注")


class GetAddressResponse(BaseResponse):
    """获取地址详情的响应数据.

    Attributes:
        address_detail: 地址详情。
    """

    address_detail: Optional[GetAddressAddressDetail] = Field(
        None, description="地址详情"
    )


class AddAddressRequest(BaseRequest):
    """添加地址的请求参数.

    Attributes:
        address_detail: 地址信息。
    """

    address_detail: RequestObject[AddressDetailFields] = Field(description="地址信息。")


class GetAddressListRequest(BaseRequest):
    """获取地址列表的请求参数.

    Attributes:
        offset: 获取的偏移量。
        limit: 获取的个数。
    """

    offset: int = Field(description="获取的偏移量。")
    limit: int = Field(description="获取的个数。")


class GetAddressRequest(BaseRequest):
    """获取地址详情的请求参数.

    Attributes:
        address_id: 地址id。
    """

    address_id: str = Field(description="地址id。")


class UpdateAddressRequest(BaseRequest):
    """更新地址的请求参数.

    Attributes:
        address_detail: 地址信息。
    """

    address_detail: RequestObject[AddressDetailFields] = Field(description="地址信息。")


class DeleteAddressRequest(BaseRequest):
    """删除地址的请求参数.

    Attributes:
        address_id: 地址id。
    """

    address_id: str = Field(description="地址id。")
