from typing import List, Optional

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ...core.models import StatusResponse as StatusResponse


class ListFields(RequestFields, total=False):
    src_appid: Optional[str]
    drama_id: Optional[str]


class DeveloperPublishDramaListFields(RequestFields, total=False):
    src_appid: Optional[str]
    drama_id: Optional[str]
    drama_name: Optional[str]
    publish_time: Optional[JSONNumber]


class DeveloperSetFlushDramaListFields(RequestFields, total=False):
    src_appid: Optional[str]
    drama_id: Optional[str]
    drama_name: Optional[str]


class DeveloperSetIaaDramaListFields(RequestFields, total=False):
    src_appid: Optional[str]
    drama_id: Optional[str]
    iaa_type: Optional[JSONNumber]
    vip_flag: Optional[JSONNumber]


class BatchProcessDramaPromotionList(BaseResponse):
    src_app_id: Optional[str] = Field(
        None, alias="src_appid", description="提审方小程序的appid"
    )
    drama_id: Optional[str] = Field(None, description="提审的剧目id")
    status: Optional[int] = Field(
        None,
        description="短剧状态。 0-未加入计划；1-审核中；2-审核通过；3-审核拒绝；4-退出计划中；5-已被下架",
    )


class BatchProcessDramaPromotionResponse(BaseResponse):
    list: Optional[List[BatchProcessDramaPromotionList]] = Field(
        None, description="短剧数组"
    )


class DeveloperGetIaaDramaList(BaseResponse):
    src_app_id: Optional[str] = Field(
        None, alias="src_appid", description="提审方小程序的appid"
    )
    drama_id: Optional[str] = Field(None, description="提审的剧目id")
    iaa_type: Optional[int] = Field(
        None, description="短剧变现类型。 1-纯IAA；2-纯IAP；3-IAAP混合变现"
    )
    vip_flag: Optional[JSONNumber] = Field(
        None, description="是否存在会员功能。 1-有；2-无"
    )


class DeveloperGetIaaDramaResponse(BaseResponse):
    list: Optional[List[DeveloperGetIaaDramaList]] = Field(None, description="结果列表")


class DeveloperGetPublishedDramaList(BaseResponse):
    src_app_id: Optional[str] = Field(
        None, alias="src_appid", description="提审方小程序的appid"
    )
    drama_id: Optional[str] = Field(None, description="提审的剧目id")
    publish_time: Optional[int] = Field(None, description="上架时间戳（秒级别）")


class DeveloperGetPublishedDramaResponse(BaseResponse):
    list: Optional[List[DeveloperGetPublishedDramaList]] = Field(
        None, description="结果列表"
    )


class GetFinderEventFinderEventList(BaseResponse):
    encrypted_event_id: Optional[str] = Field(None, description="活动id")
    event_name: Optional[str] = Field(None, description="活动名")
    event_url: Optional[str] = Field(None, description="活动链接")
    src_app_id: Optional[str] = Field(
        None, alias="src_appid", description="提审小程序id"
    )
    drama_id: Optional[str] = Field(None, description="提审剧目id")


class GetFinderEventResponse(BaseResponse):
    finder_event_list: Optional[list[GetFinderEventFinderEventList]] = Field(
        None, description="推广计划数组"
    )


class BatchProcessDramaPromotionRequest(BaseRequest):
    action_type: int = Field(
        description="操作类型。1-加入计划；2-查询计划；3-退出计划。"
    )
    list: List[RequestObject[ListFields]] = Field(description="短剧数组。")


class DeveloperGetIaaDramaRequest(BaseRequest):
    list: List[RequestObject[ListFields]] = Field(
        description="本次查询或设置的剧目信息列表。"
    )


class DeveloperPublishDramaRequest(BaseRequest):
    list: List[RequestObject[DeveloperPublishDramaListFields]] = Field(
        description="本次查询或设置的剧目信息列表。"
    )


class DeveloperSetFlushDramaRequest(BaseRequest):
    list: List[RequestObject[DeveloperSetFlushDramaListFields]] = Field(
        description="本次查询或设置的剧目信息列表。"
    )


class DeveloperSetIaaDramaRequest(BaseRequest):
    list: List[RequestObject[DeveloperSetIaaDramaListFields]] = Field(
        description="本次查询或设置的剧目信息列表。"
    )


class DeveloperSetRecmdDramaRequest(BaseRequest):
    entry_type: int = Field(
        description="1-剧结束 2-选集最右侧推荐 3-剧集profile页相关推荐。"
    )
    src_app_id: Optional[str] = Field(
        None, alias="src_appid", description="提审方小程序的appid。"
    )
    drama_id: Optional[str] = Field(None, description="提审的剧目id。")
    list: Optional[List[RequestObject[ListFields]]] = Field(
        None, description="本次查询或设置的剧目信息列表。"
    )


class GetFinderEventRequest(BaseRequest):
    event_id_list: Optional[List[JSONValue]] = Field(
        None, description="筛选短剧合作推广活动。"
    )


class SetPlayerDramaRecmdSwitchRequest(BaseRequest):
    entry_type: int = Field(
        description="此处填2002（当需要控制推荐位时，可选值为：1-剧结束 2-选集最右侧推荐 3-剧集profile页相关推荐）。"
    )
    switch_status: bool = Field(
        description="传 True 打开推荐、False 关闭。未开启过时默认关闭；单独控制推荐位时，剧结束页（1）和剧集资料页（3）默认开启。"
    )
