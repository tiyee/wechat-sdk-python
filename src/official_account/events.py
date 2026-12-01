"""公众号关注、扫码、位置上报和自定义菜单事件。"""

from typing import Optional

from pydantic import Field, field_validator

from .messages import Message, PushFields


class EventMessage(Message):
    event: str = Field(alias="Event")


class SubscribeEvent(EventMessage):
    event_key: Optional[str] = Field(None, alias="EventKey")


class ScanSubscribeEvent(SubscribeEvent):
    event_key: str = Field(alias="EventKey")
    ticket: str = Field(alias="Ticket")

    @property
    def scene(self) -> str:
        return self.event_key.removeprefix("qrscene_")


class UnsubscribeEvent(EventMessage):
    pass


class ScanEvent(EventMessage):
    event_key: str = Field(alias="EventKey")
    ticket: str = Field(alias="Ticket")


class LocationEvent(EventMessage):
    latitude: float = Field(alias="Latitude")
    longitude: float = Field(alias="Longitude")
    precision: float = Field(alias="Precision")


class MenuEvent(EventMessage):
    event_key: str = Field(alias="EventKey")
    menu_id: Optional[str] = Field(None, alias="MenuId")


class ScanDetails(PushFields):
    scan_type: str = Field(alias="ScanType")
    scan_result: str = Field(alias="ScanResult")


class MenuScanEvent(MenuEvent):
    scan_code_info: ScanDetails = Field(alias="ScanCodeInfo")


class Picture(PushFields):
    pic_md5_sum: str = Field(alias="PicMd5Sum")


class PictureList(PushFields):
    item: list[Picture]

    @field_validator("item", mode="before")
    @classmethod
    def _items(cls, value):
        # 单个和多个 <item> 节点向调用方提供相同的集合类型。
        return [value] if isinstance(value, dict) else value


class PictureDetails(PushFields):
    count: int = Field(alias="Count")
    pic_list: PictureList = Field(alias="PicList")


class MenuPictureEvent(MenuEvent):
    send_pics_info: PictureDetails = Field(alias="SendPicsInfo")


class SelectedLocation(PushFields):
    location_x: float = Field(alias="Location_X")
    location_y: float = Field(alias="Location_Y")
    scale: int = Field(alias="Scale")
    label: str = Field(alias="Label")
    poi_name: Optional[str] = Field(None, alias="Poiname")


class MenuLocationEvent(MenuEvent):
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
