from typing import List, Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetArticleReadListDetailReadUserSource(BaseResponse):
    user_count: Optional[int] = Field(None, description="阅读人数")
    scene_desc: Optional[str] = Field(None, description="阅读场景来源")


class GetArticleReadListDetail(BaseResponse):
    read_user: Optional[JSONNumber] = Field(
        None, description="阅读人数（即read_user_source里面来源为全部的阅读人数）"
    )
    read_user_source: Optional[list[GetArticleReadListDetailReadUserSource]] = Field(
        None, description="阅读数据（包含来源）"
    )


class GetArticleReadList(BaseResponse):
    ref_date: Optional[str] = Field(None, description="统计日期")
    msg_id: Optional[str] = Field(
        None,
        alias="msgid",
        description="请注意：这里的msgid实际上是由msgid（图文消息id",
    )
    detail: Optional[GetArticleReadListDetail] = Field(
        None, description="每篇文章的详细数据"
    )


class GetArticleReadResponse(BaseResponse):
    list: Optional[List[GetArticleReadList]] = Field(
        None, description="日期内文章数据列表"
    )
    is_delay: Optional[Union[bool, str]] = Field(
        None, description="数据是否有延迟，is_delay=false表示数据是最新的"
    )


class GetArticleShareListDetail(BaseResponse):
    share_user: Optional[JSONNumber] = Field(None, description="分享人数")


class GetArticleShareList(BaseResponse):
    ref_date: Optional[str] = Field(None, description="统计日期")
    msg_id: Optional[str] = Field(
        None,
        alias="msgid",
        description="请注意：这里的msgid实际上是由msgid（图文消息id",
    )
    detail: Optional[GetArticleShareListDetail] = Field(
        None, description="每篇文章的详细数据"
    )


class GetArticleShareResponse(BaseResponse):
    list: Optional[List[GetArticleShareList]] = Field(
        None, description="日期内文章数据列表"
    )
    is_delay: Optional[Union[bool, str]] = Field(
        None, description="数据是否有延迟，is_delay=false表示数据是最新的"
    )


class GetArticleSummaryList(BaseResponse):
    ref_date: Optional[str] = Field(
        None, description="数据的日期，需在begin_date和end_date之间"
    )
    msg_id: Optional[str] = Field(
        None,
        alias="msgid",
        description="请注意：这里的msgid实际上是由msgid（图文消息id",
    )
    title: Optional[str] = Field(None, description="图文消息的标题")
    int_page_read_user: Optional[int] = Field(
        None, description="图文页（点击群发图文卡片进入的页面）的阅读人数"
    )
    int_page_read_count: Optional[int] = Field(None, description="图文页的阅读次数")
    ori_page_read_user: Optional[int] = Field(
        None,
        description="原文页（点击图文页“阅读原文”进入的页面）的阅读人数，无原文页时此处数据为0",
    )
    ori_page_read_count: Optional[int] = Field(None, description="原文页的阅读次数")
    share_user: Optional[JSONNumber] = Field(None, description="分享的人数")
    share_count: Optional[int] = Field(None, description="分享的次数")
    add_to_fav_user: Optional[JSONNumber] = Field(None, description="收藏的人数")
    add_to_fav_count: Optional[int] = Field(None, description="收藏的次数")


class GetArticleSummaryResponse(BaseResponse):
    list: Optional[List[GetArticleSummaryList]] = Field(
        None, description="该日期内所有被阅读过的文章（仅包括群发的文章）数据"
    )


class GetArticleTotalList(BaseResponse):
    stat_date: Optional[str] = Field(
        None,
        description="统计的日期，在getarticletotal接口中，ref_date指的是文章群发出日期， 而stat_date是数据统计日期",
    )
    target_user: Optional[JSONNumber] = Field(
        None,
        description="送达人数，一般约等于总粉丝数（需排除黑名单或其他异常情况下无法收到消息的粉丝）",
    )
    int_page_read_user: Optional[int] = Field(
        None, description="图文页（点击群发图文卡片进入的页面）的阅读人数"
    )
    int_page_read_count: Optional[int] = Field(None, description="图文页的阅读次数")
    ori_page_read_user: Optional[int] = Field(
        None,
        description="原文页（点击图文页“阅读原文”进入的页面）的阅读人数，无原文页时此处数据为0",
    )
    ori_page_read_count: Optional[int] = Field(None, description="原文页的阅读次数")
    share_user: Optional[JSONNumber] = Field(None, description="分享的人数")
    share_count: Optional[int] = Field(None, description="分享的次数")
    add_to_fav_user: Optional[JSONNumber] = Field(None, description="收藏的人数")
    add_to_fav_count: Optional[int] = Field(None, description="收藏的次数")
    int_page_from_session_read_user: Optional[int] = Field(
        None, description="公众号会话阅读人数"
    )
    int_page_from_session_read_count: Optional[int] = Field(
        None, description="公众号会话阅读次数"
    )
    int_page_from_hist_msg_read_user: Optional[int] = Field(
        None, description="历史消息页阅读人数"
    )
    int_page_from_hist_msg_read_count: Optional[int] = Field(
        None, description="历史消息页阅读次数"
    )
    int_page_from_feed_read_user: Optional[int] = Field(
        None, description="朋友圈阅读人数"
    )
    int_page_from_feed_read_count: Optional[int] = Field(
        None, description="朋友圈阅读次数"
    )
    int_page_from_friends_read_user: Optional[int] = Field(
        None, description="好友转发阅读人数"
    )
    int_page_from_friends_read_count: Optional[int] = Field(
        None, description="好友转发阅读次数"
    )
    int_page_from_other_read_user: Optional[int] = Field(
        None, description="其他场景阅读人数"
    )
    int_page_from_other_read_count: Optional[int] = Field(
        None, description="其他场景阅读次数"
    )
    feed_share_from_session_user: Optional[JSONNumber] = Field(
        None, description="公众号会话转发朋友圈人数"
    )
    feed_share_from_session_cnt: Optional[int] = Field(
        None, description="公众号会话转发朋友圈次数"
    )
    feed_share_from_feed_user: Optional[JSONNumber] = Field(
        None, description="朋友圈转发朋友圈人数"
    )
    feed_share_from_feed_cnt: Optional[int] = Field(
        None, description="朋友圈转发朋友圈次数"
    )
    feed_share_from_other_user: Optional[JSONNumber] = Field(
        None, description="其他场景转发朋友圈人数"
    )
    feed_share_from_other_cnt: Optional[int] = Field(
        None, description="其他场景转发朋友圈次数"
    )
    int_page_from_kanyikan_read_user: Optional[int] = Field(
        None, description="看一看来源阅读人数"
    )
    int_page_from_kanyikan_read_count: Optional[int] = Field(
        None, description="看一看来源阅读次数"
    )
    int_page_from_souyisou_read_user: Optional[int] = Field(
        None, description="搜一搜来源阅读人数"
    )
    int_page_from_souyisou_read_count: Optional[int] = Field(
        None, description="搜一搜来源阅读次数"
    )


class GetArticleTotalResponse(BaseResponse):
    list: Optional[List[GetArticleTotalList]] = Field(None, description="数据列表")


class GetArticleTotalDetailListDetailListReadJumpPosition(BaseResponse):
    position: Optional[JSONNumber] = Field(
        None,
        description="用户跳出位置，1-[0~20%], 2-[20%~40%], 3-[40%~60%], 4-[60%~80%], 5-[80%~100%]",
    )
    rate: Optional[JSONNumber] = Field(None, description="当前跳出位置所占用户比例")


class GetArticleTotalDetailListDetailList(BaseResponse):
    stat_date: Optional[str] = Field(None, description="统计日期")
    read_user: Optional[JSONNumber] = Field(
        None, description="阅读人数（即read_user_source里面来源为全部的阅读人数）"
    )
    read_user_source: Optional[list[GetArticleReadListDetailReadUserSource]] = Field(
        None, description="阅读数据（包含来源）"
    )
    share_user: Optional[JSONNumber] = Field(None, description="分享人数")
    zaikan_user: Optional[JSONNumber] = Field(None, description="爱心赞人数")
    like_user: Optional[JSONNumber] = Field(None, description="拇指赞人数")
    comment_count: Optional[int] = Field(None, description="留言条数")
    collection_user: Optional[JSONNumber] = Field(None, description="微信收藏人数")
    praise_money: Optional[int] = Field(None, description="赞赏金额，单位分")
    read_subscribe_user: Optional[JSONNumber] = Field(
        None, description="阅读后关注人数"
    )
    read_delivery_rate: Optional[JSONNumber] = Field(None, description="阅读送达率")
    read_finish_rate: Optional[JSONNumber] = Field(None, description="阅读完成率")
    read_avg_active_time: Optional[JSONNumber] = Field(
        None, alias="read_avg_activetime", description="平均阅读时长，单位(min)"
    )
    read_jump_position: Optional[
        list[GetArticleTotalDetailListDetailListReadJumpPosition]
    ] = Field(None, description="用户跳出位置")


class GetArticleTotalDetailList(BaseResponse):
    ref_date: Optional[str] = Field(None, description="文章发表日期")
    msg_id: Optional[str] = Field(
        None,
        alias="msgid",
        description="请注意：这里的msgid实际上是由msg_data_id（消息数据id",
    )
    publish_type: Optional[int] = Field(
        None, description="发表类型，0.已通知; 1.未开启通知"
    )
    detail_list: Optional[list[GetArticleTotalDetailListDetailList]] = Field(
        None, description="每篇文章的详细数据"
    )
    title: Optional[str] = Field(None, description="文章标题")
    content_url: Optional[str] = Field(None, description="文章链接")


class GetArticleTotalDetailResponse(BaseResponse):
    list: Optional[List[GetArticleTotalDetailList]] = Field(
        None, description="日期内文章数据列表"
    )
    is_delay: Optional[Union[bool, str]] = Field(
        None, description="数据是否有延迟，is_delay=false表示数据是最新的"
    )


class GetBizSummaryListDetail(BaseResponse):
    read_user: Optional[JSONNumber] = Field(
        None, description="阅读人数（即read_user_source里面来源为全部的阅读人数）"
    )
    read_user_source: Optional[list[GetArticleReadListDetailReadUserSource]] = Field(
        None, description="阅读数据（包含来源）"
    )
    share_user: Optional[JSONNumber] = Field(None, description="分享人数")
    zaikan_user: Optional[JSONNumber] = Field(None, description="爱心赞人数")
    like_user: Optional[JSONNumber] = Field(None, description="拇指赞人数")
    comment_count: Optional[int] = Field(None, description="留言条数")
    collection_user: Optional[JSONNumber] = Field(None, description="微信收藏人数")
    redirect_ori_page_user: Optional[int] = Field(None, description="跳转原文人数")
    send_page_count: Optional[int] = Field(None, description="发布篇数")


class GetBizSummaryList(BaseResponse):
    ref_date: Optional[str] = Field(None, description="统计日期")
    detail: Optional[GetBizSummaryListDetail] = Field(
        None, description="每篇文章的详细数据"
    )


class GetBizSummaryResponse(BaseResponse):
    list: Optional[List[GetBizSummaryList]] = Field(
        None, description="日期内文章数据列表"
    )
    is_delay: Optional[Union[bool, str]] = Field(
        None, description="数据是否有延迟，is_delay=false表示数据是最新的"
    )


class GetUserReadList(BaseResponse):
    ref_date: Optional[str] = Field(
        None, description="数据的日期，需在begin_date和end_date之间"
    )
    user_source: Optional[JSONNumber] = Field(
        None, description="用户从哪里进入来阅读该图文"
    )
    int_page_read_user: Optional[int] = Field(
        None, description="图文页（点击群发图文卡片进入的页面）的阅读人数"
    )
    int_page_read_count: Optional[int] = Field(None, description="图文页的阅读次数")
    ori_page_read_user: Optional[int] = Field(
        None,
        description="原文页（点击图文页“阅读原文”进入的页面）的阅读人数，无原文页时此处数据为0",
    )
    ori_page_read_count: Optional[int] = Field(None, description="原文页的阅读次数")
    share_user: Optional[JSONNumber] = Field(None, description="分享的人数")
    share_count: Optional[int] = Field(None, description="分享的次数")
    add_to_fav_user: Optional[JSONNumber] = Field(None, description="收藏的人数")
    add_to_fav_count: Optional[int] = Field(None, description="收藏的次数")


class GetUserReadResponse(BaseResponse):
    list: Optional[List[GetUserReadList]] = Field(None, description="数据列表")


class GetUserReadHourList(BaseResponse):
    ref_date: Optional[str] = Field(
        None, description="数据的日期，需在begin_date和end_date之间"
    )
    ref_hour: Optional[JSONNumber] = Field(None, description="数据小时")
    user_source: Optional[JSONNumber] = Field(
        None, description="用户从哪里进入来阅读该图文"
    )
    int_page_read_user: Optional[int] = Field(
        None, description="图文页（点击群发图文卡片进入的页面）的阅读人数"
    )
    int_page_read_count: Optional[int] = Field(None, description="图文页的阅读次数")
    ori_page_read_user: Optional[int] = Field(
        None,
        description="原文页（点击图文页“阅读原文”进入的页面）的阅读人数，无原文页时此处数据为0",
    )
    ori_page_read_count: Optional[int] = Field(None, description="原文页的阅读次数")
    share_user: Optional[JSONNumber] = Field(None, description="分享的人数")
    share_count: Optional[int] = Field(None, description="分享的次数")
    add_to_fav_user: Optional[JSONNumber] = Field(None, description="收藏的人数")
    add_to_fav_count: Optional[int] = Field(None, description="收藏的次数")


class GetUserReadHourResponse(BaseResponse):
    list: Optional[List[GetUserReadHourList]] = Field(None, description="数据列表")


class GetUserShareList(BaseResponse):
    ref_date: Optional[str] = Field(
        None, description="数据的日期，需在begin_date和end_date之间"
    )
    share_user: Optional[JSONNumber] = Field(None, description="分享的人数")
    share_count: Optional[int] = Field(None, description="分享的次数")
    share_scene: Optional[JSONNumber] = Field(
        None, description="分享的场景 1代表好友转发 2代表朋友圈 255代表其他"
    )


class GetUserShareResponse(BaseResponse):
    list: Optional[List[GetUserShareList]] = Field(None, description="数据列表")


class GetUserShareHourList(BaseResponse):
    ref_date: Optional[str] = Field(
        None, description="数据的日期，需在begin_date和end_date之间"
    )
    ref_hour: Optional[JSONNumber] = Field(None, description="数据小时")
    share_user: Optional[JSONNumber] = Field(None, description="分享的人数")
    share_count: Optional[int] = Field(None, description="分享的次数")
    share_scene: Optional[JSONNumber] = Field(
        None, description="分享的场景 1代表好友转发 2代表朋友圈 255代表其他"
    )


class GetUserShareHourResponse(BaseResponse):
    list: Optional[List[GetUserShareHourList]] = Field(None, description="数据列表")


class GetArticleReadRequest(BaseRequest):
    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetArticleShareRequest(BaseRequest):
    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetArticleSummaryRequest(BaseRequest):
    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetArticleTotalRequest(BaseRequest):
    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetArticleTotalDetailRequest(BaseRequest):
    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetBizSummaryRequest(BaseRequest):
    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetUserReadRequest(BaseRequest):
    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetUserReadHourRequest(BaseRequest):
    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetUserShareRequest(BaseRequest):
    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetUserShareHourRequest(BaseRequest):
    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")
