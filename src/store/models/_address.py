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
    same_city: Optional[JSONNumber]
    pickup: Optional[JSONNumber]


class AddressDetailFields(RequestFields, total=False):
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
    address_id: Optional[str] = Field(None, description="新的地址id")


class GetAddressListResponse(BaseResponse):
    address_id_list: Optional[list[str]] = Field(None, description="地址id列表")


class GetAddressAddressDetailAddressType(BaseResponse):
    same_city: Optional[JSONNumber] = Field(None, description="1:表示同城配送")
    pickup: Optional[JSONNumber] = Field(None, description="1:表示用户自提")


class GetAddressAddressDetail(BaseResponse):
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
    address_detail: Optional[GetAddressAddressDetail] = Field(
        None, description="地址详情"
    )


class AddAddressRequest(BaseRequest):
    address_detail: RequestObject[AddressDetailFields] = Field(description="地址信息。")


class GetAddressListRequest(BaseRequest):
    offset: int = Field(description="获取的偏移量。")
    limit: int = Field(description="获取的个数。")


class GetAddressRequest(BaseRequest):
    address_id: str = Field(description="地址id。")


class UpdateAddressRequest(BaseRequest):
    address_detail: RequestObject[AddressDetailFields] = Field(description="地址信息。")


class DeleteAddressRequest(BaseRequest):
    address_id: str = Field(description="地址id。")
