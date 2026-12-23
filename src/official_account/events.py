"""公众号关注、扫码、位置上报和自定义菜单事件."""

from typing import Optional

from pydantic import Field, field_validator

from .messages import Message, PushFields


class EventMessage(Message):
    """公众号事件推送的公共字段.

    Attributes:
        event: 事件类型。协议字段为 Event。
    """

    event: str = Field(alias="Event")


class SubscribeEvent(EventMessage):
    """用户关注公众号的事件.

    Attributes:
        event_key: 事件键。协议字段为 EventKey。
    """

    event_key: Optional[str] = Field(None, alias="EventKey")


class ScanSubscribeEvent(SubscribeEvent):
    """用户扫码关注公众号的事件.

    Attributes:
        event_key: 事件键。协议字段为 EventKey。
        ticket: 票据。协议字段为 Ticket。
        scene: 业务场景。
    """

    event_key: str = Field(alias="EventKey")
    ticket: str = Field(alias="Ticket")

    @property
    def scene(self) -> str:
        """提取关注事件中的场景值.

        Returns:
            str: 关注事件携带的场景标识。
        """
        return self.event_key.removeprefix("qrscene_")


class UnsubscribeEvent(EventMessage):
    """用户取消关注公众号的事件."""

    pass


class ScanEvent(EventMessage):
    """已关注用户扫码触发的事件.

    Attributes:
        event_key: 事件键。协议字段为 EventKey。
        ticket: 票据。协议字段为 Ticket。
    """

    event_key: str = Field(alias="EventKey")
    ticket: str = Field(alias="Ticket")


class LocationEvent(EventMessage):
    """用户上报地理位置的事件.

    Attributes:
        latitude: 纬度。协议字段为 Latitude。
        longitude: 经度。协议字段为 Longitude。
        precision: 精度。协议字段为 Precision。
    """

    latitude: float = Field(alias="Latitude")
    longitude: float = Field(alias="Longitude")
    precision: float = Field(alias="Precision")


class MenuEvent(EventMessage):
    """用户点击自定义菜单的事件.

    Attributes:
        event_key: 事件键。协议字段为 EventKey。
        menu_id: 菜单 ID。协议字段为 MenuId。
    """

    event_key: str = Field(alias="EventKey")
    menu_id: Optional[str] = Field(None, alias="MenuId")


class ScanDetails(PushFields):
    """菜单扫码的类型和结果.

    Attributes:
        scan_type: 扫码类型。协议字段为 ScanType。
        scan_result: 扫码结果。协议字段为 ScanResult。
    """

    scan_type: str = Field(alias="ScanType")
    scan_result: str = Field(alias="ScanResult")


class MenuScanEvent(MenuEvent):
    """通过菜单扫码的事件.

    Attributes:
        scan_code_info: 扫码信息。协议字段为 ScanCodeInfo。
    """

    scan_code_info: ScanDetails = Field(alias="ScanCodeInfo")


class Picture(PushFields):
    """菜单发图事件中的图片摘要.

    Attributes:
        pic_md5_sum: 图片 MD5 摘要。协议字段为 PicMd5Sum。
    """

    pic_md5_sum: str = Field(alias="PicMd5Sum")


class PictureList(PushFields):
    """用户在菜单中选择的图片集合.

    Attributes:
        item: 条目。
    """

    item: list[Picture]

    @field_validator("item", mode="before")
    @classmethod
    def _items(cls, value):
        """将单个对象和对象列表统一为列表.

        Args:
            value: 单个图片节点或节点列表。

        Returns:
            标准化的对象列表。
        """
        # 单个和多个 <item> 节点向调用方提供相同的集合类型。
        return [value] if isinstance(value, dict) else value


class PictureDetails(PushFields):
    """菜单发图事件的张数和图片列表.

    Attributes:
        count: 数量。协议字段为 Count。
        pic_list: 图片列表。协议字段为 PicList。
    """

    count: int = Field(alias="Count")
    pic_list: PictureList = Field(alias="PicList")


class MenuPictureEvent(MenuEvent):
    """用户通过菜单发送图片的事件.

    Attributes:
        send_pics_info: 发图详情。协议字段为 SendPicsInfo。
    """

    send_pics_info: PictureDetails = Field(alias="SendPicsInfo")


class SelectedLocation(PushFields):
    """用户在地图中选择的位置.

    Attributes:
        location_x: 纬度。协议字段为 Location_X。
        location_y: 经度。协议字段为 Location_Y。
        scale: 缩放比例。协议字段为 Scale。
        label: 标签。协议字段为 Label。
        poi_name: 地点名称。协议字段为 Poiname。
    """

    location_x: float = Field(alias="Location_X")
    location_y: float = Field(alias="Location_Y")
    scale: int = Field(alias="Scale")
    label: str = Field(alias="Label")
    poi_name: Optional[str] = Field(None, alias="Poiname")


class MenuLocationEvent(MenuEvent):
    """用户通过菜单分享位置的事件.

    Attributes:
        send_location_info: 地理位置详情。协议字段为 SendLocationInfo。
    """

    send_location_info: SelectedLocation = Field(alias="SendLocationInfo")


_EVENT_TYPES = {
    "subscribe": SubscribeEvent,
    "unsubscribe": UnsubscribeEvent,
    "SCAN": ScanEvent,
    "LOCATION": LocationEvent,
    "CLICK": MenuEvent,
    "VIEW": MenuEvent,
    "scancode_push": MenuScanEvent,
    "scancode_waitmsg": MenuScanEvent,
    "pic_sysphoto": MenuPictureEvent,
    "pic_photo_or_album": MenuPictureEvent,
    "pic_weixin": MenuPictureEvent,
    "location_select": MenuLocationEvent,
    "view_miniprogram": MenuEvent,
}
