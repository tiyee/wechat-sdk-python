"""公众号数据统计图文的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetArticleReadListDetailReadUserSource(BaseResponse):
    """阅读数据条目.

    Attributes:
        user_count: 阅读人数。
        scene_desc: 阅读场景来源。
    """

    user_count: Optional[int] = Field(None, description="阅读人数")
    scene_desc: Optional[str] = Field(None, description="阅读场景来源")


class GetArticleReadListDetail(BaseResponse):
    """每篇文章的详细数据.

    Attributes:
        read_user: 阅读人数（即read_user_source里面来源为全部的阅读人数）。
        read_user_source: 阅读数据（包含来源）。
    """

    read_user: Optional[JSONNumber] = Field(
        None, description="阅读人数（即read_user_source里面来源为全部的阅读人数）"
    )
    read_user_source: Optional[list[GetArticleReadListDetailReadUserSource]] = Field(
        None, description="阅读数据（包含来源）"
    )


class GetArticleReadList(BaseResponse):
    """日期内文章数据条目.

    Attributes:
        ref_date: 统计日期。
        msg_id: 请注意：这里的msgid实际上是由msgid（图文消息id）。
        detail: 每篇文章的详细数据。
    """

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
    """获取指定日期内被阅读过的已发表内容的阅读指标的响应数据.

    Attributes:
        list: 日期内文章数据列表。
        is_delay: 数据是否有延迟，is_delay=false表示数据是最新的。
    """

    list: Optional[List[GetArticleReadList]] = Field(
        None, description="日期内文章数据列表"
    )
    is_delay: Optional[Union[bool, str]] = Field(
        None, description="数据是否有延迟，is_delay=false表示数据是最新的"
    )


class GetArticleShareListDetail(BaseResponse):
    """每篇文章的详细数据.

    Attributes:
        share_user: 分享人数。
    """

    share_user: Optional[JSONNumber] = Field(None, description="分享人数")


class GetArticleShareList(BaseResponse):
    """日期内文章数据条目.

    Attributes:
        ref_date: 统计日期。
        msg_id: 请注意：这里的msgid实际上是由msgid（图文消息id）。
        detail: 每篇文章的详细数据。
    """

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
    """获取指定日期内被分享过的已发表内容的分享指标的响应数据.

    Attributes:
        list: 日期内文章数据列表。
        is_delay: 数据是否有延迟，is_delay=false表示数据是最新的。
    """

    list: Optional[List[GetArticleShareList]] = Field(
        None, description="日期内文章数据列表"
    )
    is_delay: Optional[Union[bool, str]] = Field(
        None, description="数据是否有延迟，is_delay=false表示数据是最新的"
    )


class GetArticleSummaryList(BaseResponse):
    """图文统计中的单篇文章.

    Attributes:
        ref_date: 数据的日期，需在begin_date和end_date之间。
        msg_id: 请注意：这里的msgid实际上是由msgid（图文消息id）。
        title: 图文消息的标题。
        int_page_read_user: 图文页（点击群发图文卡片进入的页面）的阅读人数。
        int_page_read_count: 图文页的阅读次数。
        ori_page_read_user: 原文页（点击图文页“阅读原文”进入的页面）的阅读人数，无原文页时此处数据为0。
        ori_page_read_count: 原文页的阅读次数。
        share_user: 分享的人数。
        share_count: 分享的次数。
        add_to_fav_user: 收藏的人数。
        add_to_fav_count: 收藏的次数。
    """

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
    """查询指定日期被阅读过的群发文章在当天的阅读数据的响应数据.

    Attributes:
        list: 该日期内所有被阅读过的文章（仅包括群发的文章）数据。
    """

    list: Optional[List[GetArticleSummaryList]] = Field(
        None, description="该日期内所有被阅读过的文章（仅包括群发的文章）数据"
    )


class GetArticleTotalList(BaseResponse):
    """数据条目.

    Attributes:
        stat_date: 统计的日期，在getarticletotal接口中，ref_date指的是文章群发出日期， 而stat_date是数据统计日期。
        target_user: 送达人数，一般约等于总粉丝数（需排除黑名单或其他异常情况下无法收到消息的粉丝）。
        int_page_read_user: 图文页（点击群发图文卡片进入的页面）的阅读人数。
        int_page_read_count: 图文页的阅读次数。
        ori_page_read_user: 原文页（点击图文页“阅读原文”进入的页面）的阅读人数，无原文页时此处数据为0。
        ori_page_read_count: 原文页的阅读次数。
        share_user: 分享的人数。
        share_count: 分享的次数。
        add_to_fav_user: 收藏的人数。
        add_to_fav_count: 收藏的次数。
        int_page_from_session_read_user: 公众号会话阅读人数。
        int_page_from_session_read_count: 公众号会话阅读次数。
        int_page_from_hist_msg_read_user: 历史消息页阅读人数。
        int_page_from_hist_msg_read_count: 历史消息页阅读次数。
        int_page_from_feed_read_user: 朋友圈阅读人数。
        int_page_from_feed_read_count: 朋友圈阅读次数。
        int_page_from_friends_read_user: 好友转发阅读人数。
        int_page_from_friends_read_count: 好友转发阅读次数。
        int_page_from_other_read_user: 其他场景阅读人数。
        int_page_from_other_read_count: 其他场景阅读次数。
        feed_share_from_session_user: 公众号会话转发朋友圈人数。
        feed_share_from_session_cnt: 公众号会话转发朋友圈次数。
        feed_share_from_feed_user: 朋友圈转发朋友圈人数。
        feed_share_from_feed_cnt: 朋友圈转发朋友圈次数。
        feed_share_from_other_user: 其他场景转发朋友圈人数。
        feed_share_from_other_cnt: 其他场景转发朋友圈次数。
        int_page_from_kanyikan_read_user: 看一看来源阅读人数。
        int_page_from_kanyikan_read_count: 看一看来源阅读次数。
        int_page_from_souyisou_read_user: 搜一搜来源阅读人数。
        int_page_from_souyisou_read_count: 搜一搜来源阅读次数。
    """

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
    """查询群发文章自群发之日起的累计统计数据的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetArticleTotalList]] = Field(None, description="数据列表")


class GetArticleTotalDetailListDetailListReadJumpPosition(BaseResponse):
    """用户跳出位置条目.

    Attributes:
        position: 用户跳出位置，1-[0~20%], 2-[20%~40%], 3-[40%~60%], 4-[60%~80%], 5-[80%~100%]。
        rate: 当前跳出位置所占用户比例。
    """

    position: Optional[JSONNumber] = Field(
        None,
        description="用户跳出位置，1-[0~20%], 2-[20%~40%], 3-[40%~60%], 4-[60%~80%], 5-[80%~100%]",
    )
    rate: Optional[JSONNumber] = Field(None, description="当前跳出位置所占用户比例")


class GetArticleTotalDetailListDetailList(BaseResponse):
    """每篇文章的详细数据条目.

    Attributes:
        stat_date: 统计日期。
        read_user: 阅读人数（即read_user_source里面来源为全部的阅读人数）。
        read_user_source: 阅读数据（包含来源）。
        share_user: 分享人数。
        zaikan_user: 爱心赞人数。
        like_user: 拇指赞人数。
        comment_count: 留言条数。
        collection_user: 微信收藏人数。
        praise_money: 赞赏金额，单位分。
        read_subscribe_user: 阅读后关注人数。
        read_delivery_rate: 阅读送达率。
        read_finish_rate: 阅读完成率。
        read_avg_active_time: 平均阅读时长，单位(min)。协议字段为 read_avg_activetime。
        read_jump_position: 用户跳出位置。
    """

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
    """日期内文章数据条目.

    Attributes:
        ref_date: 文章发表日期。
        msg_id: 请注意：这里的msgid实际上是由msg_data_id（消息数据id）。
        publish_type: 发表类型，0.已通知; 1.未开启通知。
        detail_list: 每篇文章的详细数据。
        title: 文章标题。
        content_url: 文章链接。
    """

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
    """查询指定日期范围内发表的各篇内容的详细统计数据的响应数据.

    Attributes:
        list: 日期内文章数据列表。
        is_delay: 数据是否有延迟，is_delay=false表示数据是最新的。
    """

    list: Optional[List[GetArticleTotalDetailList]] = Field(
        None, description="日期内文章数据列表"
    )
    is_delay: Optional[Union[bool, str]] = Field(
        None, description="数据是否有延迟，is_delay=false表示数据是最新的"
    )


class GetBizSummaryListDetail(BaseResponse):
    """每篇文章的详细数据.

    Attributes:
        read_user: 阅读人数（即read_user_source里面来源为全部的阅读人数）。
        read_user_source: 阅读数据（包含来源）。
        share_user: 分享人数。
        zaikan_user: 爱心赞人数。
        like_user: 拇指赞人数。
        comment_count: 留言条数。
        collection_user: 微信收藏人数。
        redirect_ori_page_user: 跳转原文人数。
        send_page_count: 发布篇数。
    """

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
    """日期内文章数据条目.

    Attributes:
        ref_date: 统计日期。
        detail: 每篇文章的详细数据。
    """

    ref_date: Optional[str] = Field(None, description="统计日期")
    detail: Optional[GetBizSummaryListDetail] = Field(
        None, description="每篇文章的详细数据"
    )


class GetBizSummaryResponse(BaseResponse):
    """获取指定日期范围内账号发表内容的汇总指标的响应数据.

    Attributes:
        list: 日期内文章数据列表。
        is_delay: 数据是否有延迟，is_delay=false表示数据是最新的。
    """

    list: Optional[List[GetBizSummaryList]] = Field(
        None, description="日期内文章数据列表"
    )
    is_delay: Optional[Union[bool, str]] = Field(
        None, description="数据是否有延迟，is_delay=false表示数据是最新的"
    )


class GetUserReadList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期，需在begin_date和end_date之间。
        user_source: 用户从哪里进入来阅读该图文。
        int_page_read_user: 图文页（点击群发图文卡片进入的页面）的阅读人数。
        int_page_read_count: 图文页的阅读次数。
        ori_page_read_user: 原文页（点击图文页“阅读原文”进入的页面）的阅读人数，无原文页时此处数据为0。
        ori_page_read_count: 原文页的阅读次数。
        share_user: 分享的人数。
        share_count: 分享的次数。
        add_to_fav_user: 收藏的人数。
        add_to_fav_count: 收藏的次数。
    """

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
    """查询图文消息的阅读人数、次数等概况数据的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetUserReadList]] = Field(None, description="数据列表")


class GetUserReadHourList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期，需在begin_date和end_date之间。
        ref_hour: 数据小时。
        user_source: 用户从哪里进入来阅读该图文。
        int_page_read_user: 图文页（点击群发图文卡片进入的页面）的阅读人数。
        int_page_read_count: 图文页的阅读次数。
        ori_page_read_user: 原文页（点击图文页“阅读原文”进入的页面）的阅读人数，无原文页时此处数据为0。
        ori_page_read_count: 原文页的阅读次数。
        share_user: 分享的人数。
        share_count: 分享的次数。
        add_to_fav_user: 收藏的人数。
        add_to_fav_count: 收藏的次数。
    """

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
    """按小时查询图文消息的阅读数据的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetUserReadHourList]] = Field(None, description="数据列表")


class GetUserShareList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期，需在begin_date和end_date之间。
        share_user: 分享的人数。
        share_count: 分享的次数。
        share_scene: 分享的场景 1代表好友转发 2代表朋友圈 255代表其他。
    """

    ref_date: Optional[str] = Field(
        None, description="数据的日期，需在begin_date和end_date之间"
    )
    share_user: Optional[JSONNumber] = Field(None, description="分享的人数")
    share_count: Optional[int] = Field(None, description="分享的次数")
    share_scene: Optional[JSONNumber] = Field(
        None, description="分享的场景 1代表好友转发 2代表朋友圈 255代表其他"
    )


class GetUserShareResponse(BaseResponse):
    """查询图文消息的分享人数、次数等概况数据的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetUserShareList]] = Field(None, description="数据列表")


class GetUserShareHourList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期，需在begin_date和end_date之间。
        ref_hour: 数据小时。
        share_user: 分享的人数。
        share_count: 分享的次数。
        share_scene: 分享的场景 1代表好友转发 2代表朋友圈 255代表其他。
    """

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
    """按小时查询图文消息的分享转发数据的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetUserShareHourList]] = Field(None, description="数据列表")


class GetArticleReadRequest(BaseRequest):
    """获取指定日期内被阅读过的已发表内容的阅读指标的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD)。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetArticleShareRequest(BaseRequest):
    """获取指定日期内被分享过的已发表内容的分享指标的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD)。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetArticleSummaryRequest(BaseRequest):
    """查询指定日期被阅读过的群发文章在当天的阅读数据的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD)。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetArticleTotalRequest(BaseRequest):
    """查询群发文章自群发之日起的累计统计数据的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD)。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetArticleTotalDetailRequest(BaseRequest):
    """查询指定日期范围内发表的各篇内容的详细统计数据的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD)。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetBizSummaryRequest(BaseRequest):
    """获取指定日期范围内账号发表内容的汇总指标的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD)。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetUserReadRequest(BaseRequest):
    """查询图文消息的阅读人数、次数等概况数据的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD)。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetUserReadHourRequest(BaseRequest):
    """按小时查询图文消息的阅读数据的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD)。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetUserShareRequest(BaseRequest):
    """查询图文消息的分享人数、次数等概况数据的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD)。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")


class GetUserShareHourRequest(BaseRequest):
    """按小时查询图文消息的分享转发数据的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD)。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: str = Field(description="起始日期(YYYY-MM-DD)。")
    end_date: str = Field(description="结束日期(最大值为昨日)。")
