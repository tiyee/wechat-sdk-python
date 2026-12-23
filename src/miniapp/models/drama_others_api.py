"""小程序短剧辅助服务的数据模型."""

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
    """短剧数组条目.

    Attributes:
        src_appid: 来源应用 ID。
        drama_id: 短剧 ID。
    """

    src_appid: Optional[str]
    drama_id: Optional[str]


class DeveloperPublishDramaListFields(RequestFields, total=False):
    """本次查询或设置的剧目信息条目.

    Attributes:
        src_appid: 来源应用 ID。
        drama_id: 短剧 ID。
        drama_name: 短剧名称。
        publish_time: 发布时间。
    """

    src_appid: Optional[str]
    drama_id: Optional[str]
    drama_name: Optional[str]
    publish_time: Optional[JSONNumber]


class DeveloperSetFlushDramaListFields(RequestFields, total=False):
    """本次查询或设置的剧目信息条目.

    Attributes:
        src_appid: 来源应用 ID。
        drama_id: 短剧 ID。
        drama_name: 短剧名称。
    """

    src_appid: Optional[str]
    drama_id: Optional[str]
    drama_name: Optional[str]


class DeveloperSetIaaDramaListFields(RequestFields, total=False):
    """本次查询或设置的剧目信息条目.

    Attributes:
        src_appid: 来源应用 ID。
        drama_id: 短剧 ID。
        iaa_type: 广告变现类型。
        vip_flag: 会员标志。
    """

    src_appid: Optional[str]
    drama_id: Optional[str]
    iaa_type: Optional[JSONNumber]
    vip_flag: Optional[JSONNumber]


class BatchProcessDramaPromotionList(BaseResponse):
    """短剧数组条目.

    Attributes:
        src_app_id: 提审方小程序的appid。协议字段为 src_appid。
        drama_id: 提审的剧目id。
        status: 短剧状态。 0-未加入计划；1-审核中；2-审核通过；3-审核拒绝；4-退出计划中；5-已被下架。
    """

    src_app_id: Optional[str] = Field(
        None, alias="src_appid", description="提审方小程序的appid"
    )
    drama_id: Optional[str] = Field(None, description="提审的剧目id")
    status: Optional[int] = Field(
        None,
        description="短剧状态。 0-未加入计划；1-审核中；2-审核通过；3-审核拒绝；4-退出计划中；5-已被下架",
    )


class BatchProcessDramaPromotionResponse(BaseResponse):
    """批处理短剧合作推广计划的响应数据.

    Attributes:
        list: 短剧数组。
    """

    list: Optional[List[BatchProcessDramaPromotionList]] = Field(
        None, description="短剧数组"
    )


class DeveloperGetIaaDramaList(BaseResponse):
    """结果条目.

    Attributes:
        src_app_id: 提审方小程序的appid。协议字段为 src_appid。
        drama_id: 提审的剧目id。
        iaa_type: 短剧变现类型。 1-纯IAA；2-纯IAP；3-IAAP混合变现。
        vip_flag: 是否存在会员功能。 1-有；2-无。
    """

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
    """获取短剧变现类型的响应数据.

    Attributes:
        list: 结果列表。
    """

    list: Optional[List[DeveloperGetIaaDramaList]] = Field(None, description="结果列表")


class DeveloperGetPublishedDramaList(BaseResponse):
    """结果条目.

    Attributes:
        src_app_id: 提审方小程序的appid。协议字段为 src_appid。
        drama_id: 提审的剧目id。
        publish_time: 上架时间戳（秒级别）。
    """

    src_app_id: Optional[str] = Field(
        None, alias="src_appid", description="提审方小程序的appid"
    )
    drama_id: Optional[str] = Field(None, description="提审的剧目id")
    publish_time: Optional[int] = Field(None, description="上架时间戳（秒级别）")


class DeveloperGetPublishedDramaResponse(BaseResponse):
    """获取已上架短剧的响应数据.

    Attributes:
        list: 结果列表。
    """

    list: Optional[List[DeveloperGetPublishedDramaList]] = Field(
        None, description="结果列表"
    )


class GetFinderEventFinderEventList(BaseResponse):
    """推广计划数组条目.

    Attributes:
        encrypted_event_id: 活动id。
        event_name: 活动名。
        event_url: 活动链接。
        src_app_id: 提审小程序id。协议字段为 src_appid。
        drama_id: 提审剧目id。
    """

    encrypted_event_id: Optional[str] = Field(None, description="活动id")
    event_name: Optional[str] = Field(None, description="活动名")
    event_url: Optional[str] = Field(None, description="活动链接")
    src_app_id: Optional[str] = Field(
        None, alias="src_appid", description="提审小程序id"
    )
    drama_id: Optional[str] = Field(None, description="提审剧目id")


class GetFinderEventResponse(BaseResponse):
    """获取短剧合作推广活动的响应数据.

    Attributes:
        finder_event_list: 推广计划数组。
    """

    finder_event_list: Optional[list[GetFinderEventFinderEventList]] = Field(
        None, description="推广计划数组"
    )


class BatchProcessDramaPromotionRequest(BaseRequest):
    """批处理短剧合作推广计划的请求参数.

    Attributes:
        action_type: 操作类型。1-加入计划；2-查询计划；3-退出计划。
        list: 短剧数组。
    """

    action_type: int = Field(
        description="操作类型。1-加入计划；2-查询计划；3-退出计划。"
    )
    list: List[RequestObject[ListFields]] = Field(description="短剧数组。")


class DeveloperGetIaaDramaRequest(BaseRequest):
    """获取短剧变现类型的请求参数.

    Attributes:
        list: 本次查询或设置的剧目信息列表。
    """

    list: List[RequestObject[ListFields]] = Field(
        description="本次查询或设置的剧目信息列表。"
    )


class DeveloperPublishDramaRequest(BaseRequest):
    """短剧上架的请求参数.

    Attributes:
        list: 本次查询或设置的剧目信息列表。
    """

    list: List[RequestObject[DeveloperPublishDramaListFields]] = Field(
        description="本次查询或设置的剧目信息列表。"
    )


class DeveloperSetFlushDramaRequest(BaseRequest):
    """刷剧剧目设置的请求参数.

    Attributes:
        list: 本次查询或设置的剧目信息列表。
    """

    list: List[RequestObject[DeveloperSetFlushDramaListFields]] = Field(
        description="本次查询或设置的剧目信息列表。"
    )


class DeveloperSetIaaDramaRequest(BaseRequest):
    """设置短剧变现类型的请求参数.

    Attributes:
        list: 本次查询或设置的剧目信息列表。
    """

    list: List[RequestObject[DeveloperSetIaaDramaListFields]] = Field(
        description="本次查询或设置的剧目信息列表。"
    )


class DeveloperSetRecmdDramaRequest(BaseRequest):
    """推荐剧目的请求参数.

    Attributes:
        entry_type: 1-剧结束 2-选集最右侧推荐 3-剧集profile页相关推荐。
        src_app_id: 提审方小程序的appid。协议字段为 src_appid。
        drama_id: 提审的剧目id。
        list: 本次查询或设置的剧目信息列表。
    """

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
    """获取短剧合作推广活动的请求参数.

    Attributes:
        event_id_list: 筛选短剧合作推广活动。
    """

    event_id_list: Optional[List[JSONValue]] = Field(
        None, description="筛选短剧合作推广活动。"
    )


class SetPlayerDramaRecmdSwitchRequest(BaseRequest):
    """设置短剧原始视频播放或指定推荐位的开关的请求参数.

    Attributes:
        entry_type: 此处填2002（当需要控制推荐位时，可选值为：1-剧结束 2-选集最右侧推荐 3-剧集profile页相关推荐）。
        switch_status: 传 True 打开推荐、False 关闭。未开启过时默认关闭；单独控制推荐位时，剧结束页（1）和剧集资料页（3）默认开启。
    """

    entry_type: int = Field(
        description="此处填2002（当需要控制推荐位时，可选值为：1-剧结束 2-选集最右侧推荐 3-剧集profile页相关推荐）。"
    )
    switch_status: bool = Field(
        description="传 True 打开推荐、False 关闭。未开启过时默认关闭；单独控制推荐位时，剧结束页（1）和剧集资料页（3）默认开启。"
    )
