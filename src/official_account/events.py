"""公众号关注、扫码、位置上报和自定义菜单事件。"""

from typing import Optional

from pydantic import field_validator

from .messages import Message, PushFields


class EventMessage(Message):
    Event: str


class SubscribeEvent(EventMessage):
    EventKey: Optional[str] = None


class ScanSubscribeEvent(SubscribeEvent):
    EventKey: str
    Ticket: str

    @property
    def scene(self) -> str:
        return self.EventKey.removeprefix("qrscene_")


class UnsubscribeEvent(EventMessage):
    pass


class ScanEvent(EventMessage):
    EventKey: str
    Ticket: str


class LocationEvent(EventMessage):
    Latitude: float
    Longitude: float
    Precision: float


class MenuEvent(EventMessage):
    EventKey: str
    MenuId: Optional[str] = None


class ScanDetails(PushFields):
    ScanType: str
    ScanResult: str


class MenuScanEvent(MenuEvent):
    ScanCodeInfo: ScanDetails


class Picture(PushFields):
    PicMd5Sum: str


class PictureList(PushFields):
    item: list[Picture]

    @field_validator("item", mode="before")
    @classmethod
    def _items(cls, value):
        # 单个和多个 <item> 节点向调用方提供相同的集合类型。
        return [value] if isinstance(value, dict) else value


class PictureDetails(PushFields):
    Count: int
    PicList: PictureList


class MenuPictureEvent(MenuEvent):
    SendPicsInfo: PictureDetails


class SelectedLocation(PushFields):
    Location_X: float
    Location_Y: float
    Scale: int
    Label: str
    Poiname: Optional[str] = None


class MenuLocationEvent(MenuEvent):
    SendLocationInfo: SelectedLocation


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
