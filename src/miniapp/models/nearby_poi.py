"""小程序附近的小程序的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, TypeAdapter, field_validator

from ...core.models import BaseRequest, BaseResponse, RequestFields
from ...core.models import StatusResponse as StatusResponse


class AddNearbyPoiData(BaseResponse):
    """附近小程序的数据.

    Attributes:
        audit_id: 审核单 ID。
        poi_id: 附近地点 ID。
        related_credential: 经营资质证件号。
    """

    audit_id: Optional[int] = Field(None, description="审核单 ID")
    poi_id: Optional[int] = Field(None, description="附近地点 ID")
    related_credential: Optional[str] = Field(None, description="经营资质证件号")


class AddNearbyPoiResponse(BaseResponse):
    """在「附近的小程序」中添加门店地点，或更新指定地点的门店资料的响应数据.

    Attributes:
        data: 附近小程序的数据。
    """

    data: Optional[AddNearbyPoiData] = Field(None, description="附近小程序的数据")


class GetNearbyPoiListData(BaseResponse):
    """附近小程序的数据.

    Attributes:
        max_apply_num: 最大可添加地点个数。
        left_apply_num: 剩余可添加地点个数。
        data: 地址列表的 JSON 格式字符串。
    """

    max_apply_num: Optional[int] = Field(None, description="最大可添加地点个数")
    left_apply_num: Optional[int] = Field(None, description="剩余可添加地点个数")
    data: Optional[str] = Field(None, description="地址列表的 JSON 格式字符串")


class GetNearbyPoiListResponse(BaseResponse):
    """分页查询当前小程序的附近门店和剩余可添加地点数的响应数据.

    Attributes:
        data: 附近小程序的数据。
    """

    data: Optional[GetNearbyPoiListData] = Field(None, description="附近小程序的数据")


class NearbyPoiPictures(RequestFields):
    """附近地点的图片集合.

    Attributes:
        list: 列表内容，最小长度为 1，最大长度为 9。
    """

    list: Annotated[list[str], Field(min_length=1, max_length=9)]


class NearbyPoiService(RequestFields, total=False):
    """附近地点提供的服务.

    Attributes:
        desc: 说明，最大长度为 10。
    """

    desc: Annotated[str, Field(max_length=10)]


class NearbyPoiServices(RequestFields):
    """附近地点的服务列表.

    Attributes:
        service_infos: 服务信息列表。
    """

    service_infos: list[NearbyPoiService]


_picture_list = TypeAdapter(NearbyPoiPictures)
_service_list = TypeAdapter(NearbyPoiServices)


class AddNearbyPoiRequest(BaseRequest):
    """在「附近的小程序」中添加门店地点，或更新指定地点的门店资料的请求参数.

    Attributes:
        kf_info: 客服配置的 JSON 字符串，可省略。``open_kf`` 为布尔值。
        pic_list: 门店图片的 JSON 字符串，例如 ``'{"list":["https://example.com/store.jpg"]}'``。
        service_infos: 服务标签的 JSON 字符串。对象的 ``service_infos`` 字段是数组。
        store_name: 所选腾讯地图地点的门店名称，须与地图记录一致。
        contract_phone: 门店电话。
        hour: 每日营业时段，例如 ``09:00-18:00``。
        company_name: 门店经营主体名称。
        credential: 门店经营主体的资质证件号，例如 15 位营业执照注册号或 9 位组织机构代码。
        address: 门店的详细地址。
        qualification_list: 经营主体与小程序主体关系的证明材料标识。两者不一致时须提供证明材料。
        is_comm_nearby: 附近地点标记，传字符串 ``"1"``。
        poi_id: 微信附近地点 ID。新建时可省略，更新时传已有地点 ID 的字符串形式。
        map_poi_id: 腾讯地图搜索门店返回的 ``sosomap_poi_uid``。微信建议提交此值以匹配地图地点。
    """

    kf_info: Optional[str] = Field(
        None, description="客服配置的 JSON 字符串，可省略。``open_kf`` 为布尔值，"
    )
    pic_list: str = Field(
        description='门店图片的 JSON 字符串，例如 ``\'{"list":["https://example.com/store.jpg"]}\'``。'
    )
    service_infos: str = Field(
        description="服务标签的 JSON 字符串。对象的 ``service_infos`` 字段是数组，"
    )
    store_name: str = Field(
        description="所选腾讯地图地点的门店名称，须与地图记录一致。"
    )
    contract_phone: str = Field(description="门店电话。")
    hour: str = Field(description="每日营业时段，例如 ``09:00-18:00``。")
    company_name: str = Field(description="门店经营主体名称。")
    credential: str = Field(
        description="门店经营主体的资质证件号，例如 15 位营业执照注册号或 9 位组织机构代码。"
    )
    address: str = Field(description="门店的详细地址。")
    qualification_list: str = Field(
        description="经营主体与小程序主体关系的证明材料标识。两者不一致时须提供证明材料。"
    )
    is_comm_nearby: str = Field(description='附近地点标记，传字符串 ``"1"``。')
    poi_id: Optional[str] = Field(
        None,
        description="微信附近地点 ID。新建时可省略，更新时传已有地点 ID 的字符串形式。",
    )
    map_poi_id: Optional[str] = Field(
        None,
        description="腾讯地图搜索门店返回的 ``sosomap_poi_uid``。微信建议提交此值以匹配地图地点。",
    )

    @field_validator("pic_list")
    @classmethod
    def check_pictures(cls, value: str) -> str:
        """校验门店图片信息.

        Args:
            value (str): 门店图片信息的文本。

        Returns:
            str: 符合要求的图片数据。
        """
        _picture_list.validate_json(value)
        return value

    @field_validator("service_infos")
    @classmethod
    def check_services(cls, value: str) -> str:
        """校验门店服务信息.

        Args:
            value (str): 门店服务信息的文本。

        Returns:
            str: 符合要求的服务数据。
        """
        _service_list.validate_json(value)
        return value


class DeleteNearbyPoiRequest(BaseRequest):
    """按附近地点 ID 删除当前小程序已添加的门店地点的请求参数.

    Attributes:
        poi_id: 附近地点 ID。
    """

    poi_id: str = Field(description="附近地点 ID。")


class GetNearbyPoiListRequest(BaseRequest):
    """分页查询当前小程序的附近门店和剩余可添加地点数的请求参数.

    Attributes:
        page: 起始页id（从1开始计数）。
        page_rows: 每页展示个数（最多1000个）。
    """

    page: int = Field(ge=1, description="起始页id（从1开始计数）。")
    page_rows: int = Field(le=1000, description="每页展示个数（最多1000个）。")


class SetShowStatusRequest(BaseRequest):
    """显示或隐藏当前小程序在「附近的小程序」中的指定门店的请求参数.

    Attributes:
        poi_id: 附近地点 ID。
        status: 是否展示,0表示不展示，1表示展示。
    """

    poi_id: str = Field(description="附近地点 ID。")
    status: int = Field(description="是否展示,0表示不展示，1表示展示。")
