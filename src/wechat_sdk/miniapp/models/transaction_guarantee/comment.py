from typing import List, Literal, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetCcommentListParams(BaseRequest):
    startTime: str = Field(description="查询时间段的开始时间")
    endTime: str = Field(description="查询时间段的结束时间")
    filterType: Optional[Literal[1, 2, 3, 4, 5, 6]] = Field(
        None,
        description="评价筛选条件，1 全部差评，2 全部好评，3 待处理差评，4 待回复，5 已改评，6 全部评价",
    )
    offset: Optional[int] = Field(
        0,
        ge=0,
        description="查询的偏移数（从offset开始计数拉取)，默认值为 0 代表首页拉取",
    )
    limit: Optional[int] = Field(8, ge=0, description="查询每页中的数量，默认值为 8")


class CommentIdParams(BaseRequest):
    commentId: str = Field(min_length=1, description="评价的 id")


class AddCommenTreplyResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class AddReplyResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class ConfirmCompromiseResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class DeleteCommenTreplyResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class DeleteReplyResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class GetCcommentListCommentListOrderInfo(BaseResponse):
    busiOrderId: Optional[str] = Field(
        None,
        description="商户单号：商户系统内部订单号，只能是数字、大小写字母_-*且在同一个商户号下唯一",
    )


class GetCcommentListCommentListUserInfo(BaseResponse):
    openid: Optional[str] = Field(None, description="评价用户openid")
    headImg: Optional[str] = Field(None, description="评价用户的头像")
    nickName: Optional[str] = Field(None, description="评价用户的昵称")


class GetCcommentListCommentListBizInfo(BaseResponse):
    appid: Optional[str] = Field(None, description="商家小程序的appid")
    headImg: Optional[str] = Field(None, description="商家小程序的头像")
    nickName: Optional[str] = Field(None, description="商家小程序的昵称")


class GetCcommentListCommentListContentMedia(BaseResponse):
    img: Optional[str] = Field(None, description="图片cdn")
    thumbImg: Optional[str] = Field(None, description="缩略图cdn")
    video: Optional[str] = Field(
        None, description="视频资源cdn（有img的时候没有video）"
    )
    videoCover: Optional[str] = Field(
        None, description="缩略图cdn（有img的时候没有videoCover）"
    )
    videoDuration: Optional[int] = Field(
        None, description="视频时长，单位秒（有img的时候没有videoDuration）"
    )


class GetCcommentListCommentListContent(BaseResponse):
    txt: Optional[str] = Field(None, description="评价内容")
    media: Optional[list[GetCcommentListCommentListContentMedia]] = Field(
        None,
        description="评价的媒体文件，如图片、视频, 视频跟图片只能存在一种，不同时存在，如果是图片可以有多张图，如果是视频只会有一个视频",
    )


class GetCcommentListCommentListExtInfo(BaseResponse):
    isAlreadySendTmpl: Optional[bool] = Field(
        None, description="是否已发过「差评客服会话」"
    )


class GetCcommentListCommentListProductInfoProductList(BaseResponse):
    name: Optional[str] = Field(None, description="商品名")
    picUrl: Optional[str] = Field(None, description="商品图片")


class GetCcommentListCommentListProductInfo(BaseResponse):
    productList: Optional[list[GetCcommentListCommentListProductInfoProductList]] = (
        Field(None, description="商品列表")
    )


class GetCcommentListCommentList(BaseResponse):
    commentId: Optional[str] = Field(None, description="评价id")
    amount: Optional[JSONNumber] = Field(None, description="金额,单位是分")
    orderId: Optional[str] = Field(None, description="订单id")
    createTime: Optional[str] = Field(None, description="创建时间，单位是秒")
    payTime: Optional[str] = Field(None, description="支付时间，单位是秒")
    wxPayId: Optional[str] = Field(
        None,
        description="微信支付交易单号，一般以420开头，是微信支付接口文档中的transaction_id",
    )
    orderInfo: Optional[GetCcommentListCommentListOrderInfo] = Field(
        None, description="商家订单信息"
    )
    userInfo: Optional[GetCcommentListCommentListUserInfo] = Field(
        None, description="评价用户信息"
    )
    bizInfo: Optional[GetCcommentListCommentListBizInfo] = Field(
        None, description="商家小程序信息"
    )
    score: Optional[JSONNumber] = Field(None, description="评价分数（每100分对应1星）")
    content: Optional[GetCcommentListCommentListContent] = Field(
        None, description="评价内容"
    )
    extInfo: Optional[GetCcommentListCommentListExtInfo] = Field(
        None, description="评价额外信息"
    )
    productInfo: Optional[GetCcommentListCommentListProductInfo] = Field(
        None, description="评价商品信息"
    )


class GetCcommentListResponse(BaseResponse):
    offset: Optional[int] = Field(
        None, description="查询的偏移数（从offset开始计数拉取)"
    )
    total: Optional[int] = Field(None, description="评价总数")
    commentList: Optional[list[GetCcommentListCommentList]] = Field(
        None, description="评价的列表"
    )


class GetCommentInfoInfoContent(BaseResponse):
    commentId: Optional[str] = Field(None, description="评价id")
    amount: Optional[str] = Field(None, description="金额,单位是分")
    orderId: Optional[str] = Field(None, description="订单id")
    createTime: Optional[str] = Field(None, description="创建时间，单位是秒")
    payTime: Optional[str] = Field(None, description="支付时间，单位是秒")
    orderInfo: Optional[GetCcommentListCommentListOrderInfo] = Field(
        None, description="商家订单信息"
    )
    productInfo: Optional[GetCcommentListCommentListProductInfo] = Field(
        None, description="评价商品信息"
    )
    wxPayId: Optional[str] = Field(
        None,
        description="微信支付交易单号，一般以420开头，是微信支付接口文档中的transaction_id",
    )
    userInfo: Optional[GetCcommentListCommentListUserInfo] = Field(
        None, description="评价用户信息"
    )
    bizInfo: Optional[GetCcommentListCommentListBizInfo] = Field(
        None, description="商家小程序信息"
    )
    score: Optional[str] = Field(None, description="评价分数，每100分对应1星")
    content: Optional[GetCcommentListCommentListContent] = Field(
        None, description="评价内容"
    )


class GetCommentInfoInfo(BaseResponse):
    content: Optional[GetCommentInfoInfoContent] = Field(None, description="评价")


class GetCommentInfoProcessInfoActionList(BaseResponse):
    type: Optional[int] = Field(None, description="进度的类型")
    updateTime: Optional[JSONNumber] = Field(
        None,
        description="更新时间，processInfo.actionList里从后往前数第一个有更新时间的就是当前状态",
    )


class GetCommentInfoProcessInfo(BaseResponse):
    actionList: Optional[list[GetCommentInfoProcessInfoActionList]] = Field(
        None,
        description="进度的具体状态,数组类型，从数组最后往前数有updateTime的就是当前状态",
    )
    commentId: Optional[str] = Field(None, description="评价进度对应的评价id")


class GetCommentInfoOldCommentContent(BaseResponse):
    ext: Optional[str] = Field(None, description="评价的文本内容")
    media: Optional[list[GetCcommentListCommentListContentMedia]] = Field(
        None, description="评价的多媒体内容,跟上面提到的媒体结构一致"
    )


class GetCommentInfoOldComment(BaseResponse):
    commentId: Optional[str] = Field(None, description="评价id")
    createTime: Optional[str] = Field(None, description="创建时间，单位是秒")
    score: Optional[JSONNumber] = Field(
        None, description="用户评价的打分，每100对应1分以及1颗星"
    )
    content: Optional[GetCommentInfoOldCommentContent] = Field(
        None, description="评论的内容"
    )


class GetCommentInfoResponse(BaseResponse):
    info: Optional[GetCommentInfoInfo] = Field(None, description="评价的信息")
    processInfo: Optional[GetCommentInfoProcessInfo] = Field(
        None, description="进度条的信息（只有差评才会有）"
    )
    oldComment: Optional[GetCommentInfoOldComment] = Field(
        None, description="旧评价的信息(只有改评的新评价才有)"
    )


class GetCommenTreplyListListReplyReplyContent(BaseResponse):
    content: Optional[str] = Field(None, description="回复的内容")


class GetCommenTreplyListListReplyReplyObject(BaseResponse):
    nickname: Optional[str] = Field(None, description="用户的昵称")
    imgUrl: Optional[str] = Field(None, description="用户的头像")


class GetCommenTreplyListListReply(BaseResponse):
    commentId: Optional[str] = Field(None, description="评价id")
    replyId: Optional[str] = Field(None, description="评论id")
    createTime: Optional[str] = Field(None, description="创建时间，单位是秒")
    updateTime: Optional[str] = Field(None, description="更新时间，单位是秒")
    replyContent: Optional[GetCommenTreplyListListReplyReplyContent] = Field(
        None, description="回复"
    )
    replyObject: Optional[GetCommenTreplyListListReplyReplyObject] = Field(
        None, description="评论的内容"
    )


class GetCommenTreplyListListCommentReplyListCommentReplyContent(BaseResponse):
    content: Optional[str] = Field(None, description="回复的内容")


class GetCommenTreplyListListCommentReplyListCommentReplyObject(BaseResponse):
    nickname: Optional[str] = Field(None, description="用户的昵称")
    imgUrl: Optional[str] = Field(None, description="用户的头像")


class GetCommenTreplyListListCommentReplyList(BaseResponse):
    commentId: Optional[str] = Field(None, description="评价id")
    commentReplyId: Optional[str] = Field(None, description="回复id")
    createTime: Optional[str] = Field(None, description="评价创建时间，单位是秒")
    updateTime: Optional[str] = Field(None, description="更新时间，单位是秒")
    commentReplyContent: Optional[
        GetCommenTreplyListListCommentReplyListCommentReplyContent
    ] = Field(None, description="回复")
    commentReplyObject: Optional[
        GetCommenTreplyListListCommentReplyListCommentReplyObject
    ] = Field(None, description="评论的内容")


class GetCommenTreplyListList(BaseResponse):
    reply: Optional[GetCommenTreplyListListReply] = Field(None, description="评论")
    commentReplyList: Optional[list[GetCommenTreplyListListCommentReplyList]] = Field(
        None, description="回复（评论回复第二条及之后的所有集合）"
    )


class GetCommenTreplyListResponse(BaseResponse):
    list: Optional[GetCommenTreplyListList] = Field(
        None, description="评论（评论回复第一条内容）"
    )


class ResetApiKfQuotaResponse(BaseResponse):
    success: Optional[bool] = Field(None, description="请求是否成功状态")


class AddCommenTreplyRequest(BaseRequest):
    commentId: str = Field(description="评价的 id。")
    replyId: str = Field(description="评论的 id。")
    content: str = Field(description="回复评论的内容。")


class AddReplyRequest(BaseRequest):
    commentId: str = Field(description="评价的 id。")
    content: str = Field(description="评论的内容。")


class ConfirmCompromiseRequest(BaseRequest):
    commentId: str = Field(description="评价的 id。")
    picList: List[JSONValue] = Field(
        description="和解的图片mediaId集合,可参考素材管理。"
    )
    content: str = Field(description="和解的文本内容。")


class DeleteCommenTreplyRequest(BaseRequest):
    commentId: str = Field(description="评价的 id。")
    replyId: str = Field(description="评论的 id。")
    commentReplyId: str = Field(description="回复评论的 id。")


class DeleteReplyRequest(BaseRequest):
    commentId: str = Field(description="评价的 id。")
    replyId: str = Field(description="评论的 id。")


class ResetApiKfQuotaRequest(BaseRequest):
    commentId: str = Field(description="评价的 id。")
