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
    comment_id: str = Field(alias="commentId", min_length=1, description="评价的 id")


class AddCommentReplyResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class AddReplyResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class ConfirmCompromiseResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class DeleteCommentReplyResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class DeleteReplyResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class GetCCommentListCommentListOrderInfo(BaseResponse):
    busi_order_id: Optional[str] = Field(
        None,
        alias="busiOrderId",
        description="商户单号：商户系统内部订单号，只能是数字、大小写字母_-*且在同一个商户号下唯一",
    )


class GetCCommentListCommentListUserInfo(BaseResponse):
    open_id: Optional[str] = Field(None, alias="openid", description="评价用户openid")
    head_img: Optional[str] = Field(None, alias="headImg", description="评价用户的头像")
    nick_name: Optional[str] = Field(
        None, alias="nickName", description="评价用户的昵称"
    )


class GetCCommentListCommentListBizInfo(BaseResponse):
    app_id: Optional[str] = Field(None, alias="appid", description="商家小程序的appid")
    head_img: Optional[str] = Field(
        None, alias="headImg", description="商家小程序的头像"
    )
    nick_name: Optional[str] = Field(
        None, alias="nickName", description="商家小程序的昵称"
    )


class GetCCommentListCommentListContentMedia(BaseResponse):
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
    txt: Optional[str] = Field(None, description="评价内容")
    media: Optional[list[GetCCommentListCommentListContentMedia]] = Field(
        None,
        description="评价的媒体文件，如图片、视频, 视频跟图片只能存在一种，不同时存在，如果是图片可以有多张图，如果是视频只会有一个视频",
    )


class GetCCommentListCommentListExtInfo(BaseResponse):
    is_already_send_tmpl: Optional[bool] = Field(
        None, alias="isAlreadySendTmpl", description="是否已发过「差评客服会话」"
    )


class GetCCommentListCommentListProductInfoProductList(BaseResponse):
    name: Optional[str] = Field(None, description="商品名")
    pic_url: Optional[str] = Field(None, alias="picUrl", description="商品图片")


class GetCCommentListCommentListProductInfo(BaseResponse):
    product_list: Optional[list[GetCCommentListCommentListProductInfoProductList]] = (
        Field(None, alias="productList", description="商品列表")
    )


class GetCCommentListCommentList(BaseResponse):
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
    offset: Optional[int] = Field(
        None, description="查询的偏移数（从offset开始计数拉取)"
    )
    total: Optional[int] = Field(None, description="评价总数")
    comment_list: Optional[list[GetCCommentListCommentList]] = Field(
        None, alias="commentList", description="评价的列表"
    )


class GetCommentInfoInfoContent(BaseResponse):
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
    content: Optional[GetCommentInfoInfoContent] = Field(None, description="评价")


class GetCommentInfoProcessInfoActionList(BaseResponse):
    type: Optional[int] = Field(None, description="进度的类型")
    update_time: Optional[JSONNumber] = Field(
        None,
        alias="updateTime",
        description="更新时间，processInfo.actionList里从后往前数第一个有更新时间的就是当前状态",
    )


class GetCommentInfoProcessInfo(BaseResponse):
    action_list: Optional[list[GetCommentInfoProcessInfoActionList]] = Field(
        None,
        alias="actionList",
        description="进度的具体状态,数组类型，从数组最后往前数有updateTime的就是当前状态",
    )
    comment_id: Optional[str] = Field(
        None, alias="commentId", description="评价进度对应的评价id"
    )


class GetCommentInfoOldCommentContent(BaseResponse):
    ext: Optional[str] = Field(None, description="评价的文本内容")
    media: Optional[list[GetCCommentListCommentListContentMedia]] = Field(
        None, description="评价的多媒体内容,跟上面提到的媒体结构一致"
    )


class GetCommentInfoOldComment(BaseResponse):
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
    info: Optional[GetCommentInfoInfo] = Field(None, description="评价的信息")
    process_info: Optional[GetCommentInfoProcessInfo] = Field(
        None, alias="processInfo", description="进度条的信息（只有差评才会有）"
    )
    old_comment: Optional[GetCommentInfoOldComment] = Field(
        None, alias="oldComment", description="旧评价的信息(只有改评的新评价才有)"
    )


class GetCommentReplyListListReplyReplyContent(BaseResponse):
    content: Optional[str] = Field(None, description="回复的内容")


class GetCommentReplyListListReplyReplyObject(BaseResponse):
    nickname: Optional[str] = Field(None, description="用户的昵称")
    img_url: Optional[str] = Field(None, alias="imgUrl", description="用户的头像")


class GetCommentReplyListListReply(BaseResponse):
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
    content: Optional[str] = Field(None, description="回复的内容")


class GetCommentReplyListListCommentReplyListCommentReplyObject(BaseResponse):
    nickname: Optional[str] = Field(None, description="用户的昵称")
    img_url: Optional[str] = Field(None, alias="imgUrl", description="用户的头像")


class GetCommentReplyListListCommentReplyList(BaseResponse):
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
    reply: Optional[GetCommentReplyListListReply] = Field(None, description="评论")
    comment_reply_list: Optional[list[GetCommentReplyListListCommentReplyList]] = Field(
        None,
        alias="commentReplyList",
        description="回复（评论回复第二条及之后的所有集合）",
    )


class GetCommentReplyListResponse(BaseResponse):
    list: Optional[GetCommentReplyListList] = Field(
        None, description="评论（评论回复第一条内容）"
    )


class ResetApiKfQuotaResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class AddCommentReplyRequest(BaseRequest):
    comment_id: str = Field(alias="commentId", description="评价的 id。")
    reply_id: str = Field(alias="replyId", description="评论的 id。")
    content: str = Field(description="回复评论的内容。")


class AddReplyRequest(BaseRequest):
    comment_id: str = Field(alias="commentId", description="评价的 id。")
    content: str = Field(description="评论的内容。")


class ConfirmCompromiseRequest(BaseRequest):
    comment_id: str = Field(alias="commentId", description="评价的 id。")
    pic_list: List[JSONValue] = Field(
        alias="picList", description="和解的图片mediaId集合,可参考素材管理。"
    )
    content: str = Field(description="和解的文本内容。")


class DeleteCommentReplyRequest(BaseRequest):
    comment_id: str = Field(alias="commentId", description="评价的 id。")
    reply_id: str = Field(alias="replyId", description="评论的 id。")
    comment_reply_id: str = Field(alias="commentReplyId", description="回复评论的 id。")


class DeleteReplyRequest(BaseRequest):
    comment_id: str = Field(alias="commentId", description="评价的 id。")
    reply_id: str = Field(alias="replyId", description="评论的 id。")


class ResetApiKfQuotaRequest(BaseRequest):
    comment_id: str = Field(alias="commentId", description="评价的 id。")
