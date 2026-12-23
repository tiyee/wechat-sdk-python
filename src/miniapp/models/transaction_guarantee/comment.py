"""小程序交易保障评价的数据模型."""

from typing import List, Literal, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ....core.models import StatusResponse as StatusResponse


class GetCCommentListParams(BaseRequest):
    """查询评价列表的查询参数.

    Attributes:
        start_time: 查询时间段的开始时间。协议字段为 startTime。
        end_time: 查询时间段的结束时间。协议字段为 endTime。
        filter_type: 评价筛选条件，1 全部差评，2 全部好评，3 待处理差评，4 待回复，5 已改评，6 全部评价。协议字段为 filterType。
        offset: 查询的偏移数（从offset开始计数拉取)，默认值为 0 代表首页拉取）。
        limit: 查询每页中的数量，默认值为 8。
    """

    start_time: str = Field(alias="startTime", description="查询时间段的开始时间")
    end_time: str = Field(alias="endTime", description="查询时间段的结束时间")
    filter_type: Optional[Literal[1, 2, 3, 4, 5, 6]] = Field(
        None,
        alias="filterType",
        description="评价筛选条件，1 全部差评，2 全部好评，3 待处理差评，4 待回复，5 已改评，6 全部评价",
    )
    offset: Optional[int] = Field(
        0,
        ge=0,
        description="查询的偏移数（从offset开始计数拉取)，默认值为 0 代表首页拉取",
    )
    limit: Optional[int] = Field(8, ge=0, description="查询每页中的数量，默认值为 8")


class CommentIdParams(BaseRequest):
    """查询评价详情的查询参数.

    Attributes:
        comment_id: 评价的 id。协议字段为 commentId。
    """

    comment_id: str = Field(alias="commentId", min_length=1, description="评价的 id")


class AddCommentReplyResponse(BaseResponse):
    """创建回复的响应数据.

    Attributes:
        success: 请求是否成功状态。
    """

    success: Optional[bool] = Field(None, description="请求是否成功状态")


class AddReplyResponse(BaseResponse):
    """创建评论的响应数据.

    Attributes:
        success: 请求是否成功状态。
    """

    success: Optional[bool] = Field(None, description="请求是否成功状态")


class ConfirmCompromiseResponse(BaseResponse):
    """确认和解的响应数据.

    Attributes:
        success: 请求是否成功状态。
    """

    success: Optional[bool] = Field(None, description="请求是否成功状态")


class DeleteCommentReplyResponse(BaseResponse):
    """删除回复的响应数据.

    Attributes:
        success: 请求是否成功状态。
    """

    success: Optional[bool] = Field(None, description="请求是否成功状态")


class DeleteReplyResponse(BaseResponse):
    """删除评论的响应数据.

    Attributes:
        success: 请求是否成功状态。
    """

    success: Optional[bool] = Field(None, description="请求是否成功状态")


class GetCCommentListCommentListOrderInfo(BaseResponse):
    """商家订单信息.

    Attributes:
        busi_order_id: 商户单号：商户系统内部订单号，只能是数字、大小写字母_-*且在同一个商户号下唯一。协议字段为 busiOrderId。
    """

    busi_order_id: Optional[str] = Field(
        None,
        alias="busiOrderId",
        description="商户单号：商户系统内部订单号，只能是数字、大小写字母_-*且在同一个商户号下唯一",
    )


class GetCCommentListCommentListUserInfo(BaseResponse):
    """评价用户信息.

    Attributes:
        open_id: 评价用户openid。
        head_img: 评价用户的头像。协议字段为 headImg。
        nick_name: 评价用户的昵称。协议字段为 nickName。
    """

    open_id: Optional[str] = Field(None, alias="openid", description="评价用户openid")
    head_img: Optional[str] = Field(None, alias="headImg", description="评价用户的头像")
    nick_name: Optional[str] = Field(
        None, alias="nickName", description="评价用户的昵称"
    )


class GetCCommentListCommentListBizInfo(BaseResponse):
    """商家小程序信息.

    Attributes:
        app_id: 商家小程序的appid。
        head_img: 商家小程序的头像。协议字段为 headImg。
        nick_name: 商家小程序的昵称。协议字段为 nickName。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="商家小程序的appid")
    head_img: Optional[str] = Field(
        None, alias="headImg", description="商家小程序的头像"
    )
    nick_name: Optional[str] = Field(
        None, alias="nickName", description="商家小程序的昵称"
    )


class GetCCommentListCommentListContentMedia(BaseResponse):
    """评价关联的多媒体素材.

    Attributes:
        img: 图片cdn。
        thumb_img: 缩略图cdn。协议字段为 thumbImg。
        video: 视频资源cdn（有img的时候没有video）。
        video_cover: 缩略图cdn（有img的时候没有videoCover）。
        video_duration: 视频时长，单位秒（有img的时候没有videoDuration）。
    """

    img: Optional[str] = Field(None, description="图片cdn")
    thumb_img: Optional[str] = Field(None, alias="thumbImg", description="缩略图cdn")
    video: Optional[str] = Field(
        None, description="视频资源cdn（有img的时候没有video）"
    )
    video_cover: Optional[str] = Field(
        None, alias="videoCover", description="缩略图cdn（有img的时候没有videoCover）"
    )
    video_duration: Optional[int] = Field(
        None,
        alias="videoDuration",
        description="视频时长，单位秒（有img的时候没有videoDuration）",
    )


class GetCCommentListCommentListContent(BaseResponse):
    """评价内容.

    Attributes:
        txt: 评价内容。
        media: 评价的媒体文件，如图片、视频, 视频跟图片只能存在一种，不同时存在，如果是图片可以有多张图，如果是视频只会有一个视频。
    """

    txt: Optional[str] = Field(None, description="评价内容")
    media: Optional[list[GetCCommentListCommentListContentMedia]] = Field(
        None,
        description="评价的媒体文件，如图片、视频, 视频跟图片只能存在一种，不同时存在，如果是图片可以有多张图，如果是视频只会有一个视频",
    )


class GetCCommentListCommentListExtInfo(BaseResponse):
    """评价额外信息.

    Attributes:
        is_already_send_tmpl: 是否已发过「差评客服会话」。协议字段为 isAlreadySendTmpl。
    """

    is_already_send_tmpl: Optional[bool] = Field(
        None, alias="isAlreadySendTmpl", description="是否已发过「差评客服会话」"
    )


class GetCCommentListCommentListProductInfoProductList(BaseResponse):
    """商品条目.

    Attributes:
        name: 商品名。
        pic_url: 商品图片。协议字段为 picUrl。
    """

    name: Optional[str] = Field(None, description="商品名")
    pic_url: Optional[str] = Field(None, alias="picUrl", description="商品图片")


class GetCCommentListCommentListProductInfo(BaseResponse):
    """评价商品信息.

    Attributes:
        product_list: 商品列表。协议字段为 productList。
    """

    product_list: Optional[list[GetCCommentListCommentListProductInfoProductList]] = (
        Field(None, alias="productList", description="商品列表")
    )


class GetCCommentListCommentList(BaseResponse):
    """评价的条目.

    Attributes:
        comment_id: 评价id。协议字段为 commentId。
        amount: 金额,单位是分。
        order_id: 订单id。协议字段为 orderId。
        create_time: 创建时间，单位是秒。协议字段为 createTime。
        pay_time: 支付时间，单位是秒。协议字段为 payTime。
        wx_pay_id: 微信支付交易单号，一般以420开头，是微信支付接口文档中的transaction_id。协议字段为 wxPayId。
        order_info: 商家订单信息。协议字段为 orderInfo。
        user_info: 评价用户信息。协议字段为 userInfo。
        biz_info: 商家小程序信息。协议字段为 bizInfo。
        score: 评价分数（每100分对应1星）。
        content: 评价内容。
        ext_info: 评价额外信息。协议字段为 extInfo。
        product_info: 评价商品信息。协议字段为 productInfo。
    """

    comment_id: Optional[str] = Field(None, alias="commentId", description="评价id")
    amount: Optional[JSONNumber] = Field(None, description="金额,单位是分")
    order_id: Optional[str] = Field(None, alias="orderId", description="订单id")
    create_time: Optional[str] = Field(
        None, alias="createTime", description="创建时间，单位是秒"
    )
    pay_time: Optional[str] = Field(
        None, alias="payTime", description="支付时间，单位是秒"
    )
    wx_pay_id: Optional[str] = Field(
        None,
        alias="wxPayId",
        description="微信支付交易单号，一般以420开头，是微信支付接口文档中的transaction_id",
    )
    order_info: Optional[GetCCommentListCommentListOrderInfo] = Field(
        None, alias="orderInfo", description="商家订单信息"
    )
    user_info: Optional[GetCCommentListCommentListUserInfo] = Field(
        None, alias="userInfo", description="评价用户信息"
    )
    biz_info: Optional[GetCCommentListCommentListBizInfo] = Field(
        None, alias="bizInfo", description="商家小程序信息"
    )
    score: Optional[JSONNumber] = Field(None, description="评价分数（每100分对应1星）")
    content: Optional[GetCCommentListCommentListContent] = Field(
        None, description="评价内容"
    )
    ext_info: Optional[GetCCommentListCommentListExtInfo] = Field(
        None, alias="extInfo", description="评价额外信息"
    )
    product_info: Optional[GetCCommentListCommentListProductInfo] = Field(
        None, alias="productInfo", description="评价商品信息"
    )


class GetCCommentListResponse(BaseResponse):
    """查询评价列表的响应数据.

    Attributes:
        offset: 查询的偏移数（从offset开始计数拉取)）。
        total: 评价总数。
        comment_list: 评价的列表。协议字段为 commentList。
    """

    offset: Optional[int] = Field(
        None, description="查询的偏移数（从offset开始计数拉取)"
    )
    total: Optional[int] = Field(None, description="评价总数")
    comment_list: Optional[list[GetCCommentListCommentList]] = Field(
        None, alias="commentList", description="评价的列表"
    )


class GetCommentInfoInfoContent(BaseResponse):
    """评价的字段.

    Attributes:
        comment_id: 评价id。协议字段为 commentId。
        amount: 金额,单位是分。
        order_id: 订单id。协议字段为 orderId。
        create_time: 创建时间，单位是秒。协议字段为 createTime。
        pay_time: 支付时间，单位是秒。协议字段为 payTime。
        order_info: 商家订单信息。协议字段为 orderInfo。
        product_info: 评价商品信息。协议字段为 productInfo。
        wx_pay_id: 微信支付交易单号，一般以420开头，是微信支付接口文档中的transaction_id。协议字段为 wxPayId。
        user_info: 评价用户信息。协议字段为 userInfo。
        biz_info: 商家小程序信息。协议字段为 bizInfo。
        score: 评价分数，每100分对应1星。
        content: 评价内容。
    """

    comment_id: Optional[str] = Field(None, alias="commentId", description="评价id")
    amount: Optional[str] = Field(None, description="金额,单位是分")
    order_id: Optional[str] = Field(None, alias="orderId", description="订单id")
    create_time: Optional[str] = Field(
        None, alias="createTime", description="创建时间，单位是秒"
    )
    pay_time: Optional[str] = Field(
        None, alias="payTime", description="支付时间，单位是秒"
    )
    order_info: Optional[GetCCommentListCommentListOrderInfo] = Field(
        None, alias="orderInfo", description="商家订单信息"
    )
    product_info: Optional[GetCCommentListCommentListProductInfo] = Field(
        None, alias="productInfo", description="评价商品信息"
    )
    wx_pay_id: Optional[str] = Field(
        None,
        alias="wxPayId",
        description="微信支付交易单号，一般以420开头，是微信支付接口文档中的transaction_id",
    )
    user_info: Optional[GetCCommentListCommentListUserInfo] = Field(
        None, alias="userInfo", description="评价用户信息"
    )
    biz_info: Optional[GetCCommentListCommentListBizInfo] = Field(
        None, alias="bizInfo", description="商家小程序信息"
    )
    score: Optional[str] = Field(None, description="评价分数，每100分对应1星")
    content: Optional[GetCCommentListCommentListContent] = Field(
        None, description="评价内容"
    )


class GetCommentInfoInfo(BaseResponse):
    """评价信息.

    Attributes:
        content: 评价。
    """

    content: Optional[GetCommentInfoInfoContent] = Field(None, description="评价")


class GetCommentInfoProcessInfoActionList(BaseResponse):
    """评价处理过程中的操作记录.

    Attributes:
        type: 进度的类型。
        update_time: 更新时间，processInfo.actionList里从后往前数第一个有更新时间的就是当前状态。协议字段为 updateTime。
    """

    type: Optional[int] = Field(None, description="进度的类型")
    update_time: Optional[JSONNumber] = Field(
        None,
        alias="updateTime",
        description="更新时间，processInfo.actionList里从后往前数第一个有更新时间的就是当前状态",
    )


class GetCommentInfoProcessInfo(BaseResponse):
    """进度条信息.

    Attributes:
        action_list: 进度的具体状态,数组类型，从数组最后往前数有updateTime的就是当前状态。协议字段为 actionList。
        comment_id: 评价进度对应的评价id。协议字段为 commentId。
    """

    action_list: Optional[list[GetCommentInfoProcessInfoActionList]] = Field(
        None,
        alias="actionList",
        description="进度的具体状态,数组类型，从数组最后往前数有updateTime的就是当前状态",
    )
    comment_id: Optional[str] = Field(
        None, alias="commentId", description="评价进度对应的评价id"
    )


class GetCommentInfoOldCommentContent(BaseResponse):
    """评论的内容.

    Attributes:
        ext: 评价的文本内容。
        media: 评价的多媒体内容,跟上面提到的媒体结构一致。
    """

    ext: Optional[str] = Field(None, description="评价的文本内容")
    media: Optional[list[GetCCommentListCommentListContentMedia]] = Field(
        None, description="评价的多媒体内容,跟上面提到的媒体结构一致"
    )


class GetCommentInfoOldComment(BaseResponse):
    """旧评价信息.

    Attributes:
        comment_id: 评价id。协议字段为 commentId。
        create_time: 创建时间，单位是秒。协议字段为 createTime。
        score: 用户评价的打分，每100对应1分以及1颗星。
        content: 评论的内容。
    """

    comment_id: Optional[str] = Field(None, alias="commentId", description="评价id")
    create_time: Optional[str] = Field(
        None, alias="createTime", description="创建时间，单位是秒"
    )
    score: Optional[JSONNumber] = Field(
        None, description="用户评价的打分，每100对应1分以及1颗星"
    )
    content: Optional[GetCommentInfoOldCommentContent] = Field(
        None, description="评论的内容"
    )


class GetCommentInfoResponse(BaseResponse):
    """查询评价详情的响应数据.

    Attributes:
        info: 评价的信息。
        process_info: 进度条的信息（只有差评才会有）。协议字段为 processInfo。
        old_comment: 旧评价的信息(只有改评的新评价才有)。协议字段为 oldComment。
    """

    info: Optional[GetCommentInfoInfo] = Field(None, description="评价的信息")
    process_info: Optional[GetCommentInfoProcessInfo] = Field(
        None, alias="processInfo", description="进度条的信息（只有差评才会有）"
    )
    old_comment: Optional[GetCommentInfoOldComment] = Field(
        None, alias="oldComment", description="旧评价的信息(只有改评的新评价才有)"
    )


class GetCommentReplyListListReplyReplyContent(BaseResponse):
    """回复的字段.

    Attributes:
        content: 回复的内容。
    """

    content: Optional[str] = Field(None, description="回复的内容")


class GetCommentReplyListListReplyReplyObject(BaseResponse):
    """评论的内容.

    Attributes:
        nickname: 用户的昵称。
        img_url: 用户的头像。协议字段为 imgUrl。
    """

    nickname: Optional[str] = Field(None, description="用户的昵称")
    img_url: Optional[str] = Field(None, alias="imgUrl", description="用户的头像")


class GetCommentReplyListListReply(BaseResponse):
    """评论的字段.

    Attributes:
        comment_id: 评价id。协议字段为 commentId。
        reply_id: 评论id。协议字段为 replyId。
        create_time: 创建时间，单位是秒。协议字段为 createTime。
        update_time: 更新时间，单位是秒。协议字段为 updateTime。
        reply_content: 回复。协议字段为 replyContent。
        reply_object: 评论的内容。协议字段为 replyObject。
    """

    comment_id: Optional[str] = Field(None, alias="commentId", description="评价id")
    reply_id: Optional[str] = Field(None, alias="replyId", description="评论id")
    create_time: Optional[str] = Field(
        None, alias="createTime", description="创建时间，单位是秒"
    )
    update_time: Optional[str] = Field(
        None, alias="updateTime", description="更新时间，单位是秒"
    )
    reply_content: Optional[GetCommentReplyListListReplyReplyContent] = Field(
        None, alias="replyContent", description="回复"
    )
    reply_object: Optional[GetCommentReplyListListReplyReplyObject] = Field(
        None, alias="replyObject", description="评论的内容"
    )


class GetCommentReplyListListCommentReplyListCommentReplyContent(BaseResponse):
    """回复的字段.

    Attributes:
        content: 回复的内容。
    """

    content: Optional[str] = Field(None, description="回复的内容")


class GetCommentReplyListListCommentReplyListCommentReplyObject(BaseResponse):
    """评论的内容.

    Attributes:
        nickname: 用户的昵称。
        img_url: 用户的头像。协议字段为 imgUrl。
    """

    nickname: Optional[str] = Field(None, description="用户的昵称")
    img_url: Optional[str] = Field(None, alias="imgUrl", description="用户的头像")


class GetCommentReplyListListCommentReplyList(BaseResponse):
    """回复条目.

    Attributes:
        comment_id: 评价id。协议字段为 commentId。
        comment_reply_id: 回复id。协议字段为 commentReplyId。
        create_time: 评价创建时间，单位是秒。协议字段为 createTime。
        update_time: 更新时间，单位是秒。协议字段为 updateTime。
        comment_reply_content: 回复。协议字段为 commentReplyContent。
        comment_reply_object: 评论的内容。协议字段为 commentReplyObject。
    """

    comment_id: Optional[str] = Field(None, alias="commentId", description="评价id")
    comment_reply_id: Optional[str] = Field(
        None, alias="commentReplyId", description="回复id"
    )
    create_time: Optional[str] = Field(
        None, alias="createTime", description="评价创建时间，单位是秒"
    )
    update_time: Optional[str] = Field(
        None, alias="updateTime", description="更新时间，单位是秒"
    )
    comment_reply_content: Optional[
        GetCommentReplyListListCommentReplyListCommentReplyContent
    ] = Field(None, alias="commentReplyContent", description="回复")
    comment_reply_object: Optional[
        GetCommentReplyListListCommentReplyListCommentReplyObject
    ] = Field(None, alias="commentReplyObject", description="评论的内容")


class GetCommentReplyListList(BaseResponse):
    """评论的字段.

    Attributes:
        reply: 评论。
        comment_reply_list: 回复（评论回复第二条及之后的所有集合）。协议字段为 commentReplyList。
    """

    reply: Optional[GetCommentReplyListListReply] = Field(None, description="评论")
    comment_reply_list: Optional[list[GetCommentReplyListListCommentReplyList]] = Field(
        None,
        alias="commentReplyList",
        description="回复（评论回复第二条及之后的所有集合）",
    )


class GetCommentReplyListResponse(BaseResponse):
    """查询评论列表的响应数据.

    Attributes:
        list: 评论（评论回复第一条内容）。
    """

    list: Optional[GetCommentReplyListList] = Field(
        None, description="评论（评论回复第一条内容）"
    )


class ResetApiKfQuotaResponse(BaseResponse):
    """重置Api客服quota的响应数据.

    Attributes:
        success: 请求是否成功状态。
    """

    success: Optional[bool] = Field(None, description="请求是否成功状态")


class AddCommentReplyRequest(BaseRequest):
    """创建回复的请求参数.

    Attributes:
        comment_id: 评价的 id。协议字段为 commentId。
        reply_id: 评论的 id。协议字段为 replyId。
        content: 回复评论的内容。
    """

    comment_id: str = Field(alias="commentId", description="评价的 id。")
    reply_id: str = Field(alias="replyId", description="评论的 id。")
    content: str = Field(description="回复评论的内容。")


class AddReplyRequest(BaseRequest):
    """创建评论的请求参数.

    Attributes:
        comment_id: 评价的 id。协议字段为 commentId。
        content: 评论的内容。
    """

    comment_id: str = Field(alias="commentId", description="评价的 id。")
    content: str = Field(description="评论的内容。")


class ConfirmCompromiseRequest(BaseRequest):
    """确认和解的请求参数.

    Attributes:
        comment_id: 评价的 id。协议字段为 commentId。
        pic_list: 和解的图片mediaId集合,可参考素材管理。协议字段为 picList。
        content: 和解的文本内容。
    """

    comment_id: str = Field(alias="commentId", description="评价的 id。")
    pic_list: List[JSONValue] = Field(
        alias="picList", description="和解的图片mediaId集合,可参考素材管理。"
    )
    content: str = Field(description="和解的文本内容。")


class DeleteCommentReplyRequest(BaseRequest):
    """删除回复的请求参数.

    Attributes:
        comment_id: 评价的 id。协议字段为 commentId。
        reply_id: 评论的 id。协议字段为 replyId。
        comment_reply_id: 回复评论的 id。协议字段为 commentReplyId。
    """

    comment_id: str = Field(alias="commentId", description="评价的 id。")
    reply_id: str = Field(alias="replyId", description="评论的 id。")
    comment_reply_id: str = Field(alias="commentReplyId", description="回复评论的 id。")


class DeleteReplyRequest(BaseRequest):
    """删除评论的请求参数.

    Attributes:
        comment_id: 评价的 id。协议字段为 commentId。
        reply_id: 评论的 id。协议字段为 replyId。
    """

    comment_id: str = Field(alias="commentId", description="评价的 id。")
    reply_id: str = Field(alias="replyId", description="评论的 id。")


class ResetApiKfQuotaRequest(BaseRequest):
    """重置Api客服quota的请求参数.

    Attributes:
        comment_id: 评价的 id。协议字段为 commentId。
    """

    comment_id: str = Field(alias="commentId", description="评价的 id。")
