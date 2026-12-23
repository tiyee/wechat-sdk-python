"""小程序虚拟支付投诉的数据模型."""

from typing import List, Optional, Union

from pydantic import Field, field_validator

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ....core.models import StatusResponse as StatusResponse


class GetComplaintDetailComplaint(BaseResponse):
    """投诉详情中的投诉单信息.

    Attributes:
        complaint_id: 投诉id。
        complaint_time: 投诉时间 格式为yyyy-mm-dd'T'HH:MM:ssXXX，其中XXX为时区偏移，例如：2023-11-28T11:11:49+08:00。
        complaint_detail: 投诉内容。
        complaint_state: 投诉状态 PENDING-待处理。
        payer_phone: 投诉人联系方式。
        payer_open_id: 投诉人在商户AppID下的唯一标识。协议字段为 payer_openid。
        complaint_order_info: 投诉单关联订单信息。
        complaint_full_refunded: 投诉单下所有订单是否已全部全额退款。
        incoming_user_response: 投诉单是否有待回复的用户留言。
        user_complaint_times: 用户投诉次数。
        complaint_media_list: 用户上传的投诉相关资料，包括图片凭证等。
        problem_description: 用户发起投诉前选择的faq标题。
        problem_type: 问题类型为申请退款的单据是需要最高优先处理的单据。
        apply_refund_amount: 当问题类型为申请退款时, 有值, (单位:分)。
        user_tag_list: 用户标签列表，每一项内容为string。
        service_order_info: 投诉单关联服务单信息。
    """

    complaint_id: Optional[str] = Field(None, description="投诉id")
    complaint_time: Optional[str] = Field(
        None,
        description="投诉时间 格式为yyyy-mm-dd'T'HH:MM:ssXXX，其中XXX为时区偏移，例如：2023-11-28T11:11:49+08:00",
    )
    complaint_detail: Optional[str] = Field(None, description="投诉内容")
    complaint_state: Optional[str] = Field(None, description="投诉状态 PENDING-待处理")
    payer_phone: Optional[str] = Field(None, description="投诉人联系方式")
    payer_open_id: Optional[str] = Field(
        None, alias="payer_openid", description="投诉人在商户AppID下的唯一标识"
    )
    complaint_order_info: Optional[list[JSONValue]] = Field(
        None, description="投诉单关联订单信息"
    )
    complaint_full_refunded: Optional[bool] = Field(
        None, description="投诉单下所有订单是否已全部全额退款"
    )
    incoming_user_response: Optional[bool] = Field(
        None, description="投诉单是否有待回复的用户留言"
    )
    user_complaint_times: Optional[int] = Field(None, description="用户投诉次数")
    complaint_media_list: Optional[list[JSONValue]] = Field(
        None, description="用户上传的投诉相关资料，包括图片凭证等"
    )
    problem_description: Optional[str] = Field(
        None, description="用户发起投诉前选择的faq标题"
    )
    problem_type: Optional[str] = Field(
        None, description="问题类型为申请退款的单据是需要最高优先处理的单据"
    )
    apply_refund_amount: Optional[int] = Field(
        None, description="当问题类型为申请退款时, 有值, (单位:分)"
    )
    user_tag_list: Optional[list[JSONValue]] = Field(
        None, description="用户标签列表，每一项内容为string"
    )
    service_order_info: Optional[list[JSONValue]] = Field(
        None, description="投诉单关联服务单信息"
    )


class GetComplaintDetailResponse(BaseResponse):
    """获取投诉详情的响应数据.

    Attributes:
        complaint: 与get_complaint_list接口的complaints一致。
    """

    complaint: Optional[GetComplaintDetailComplaint] = Field(
        None, description="与get_complaint_list接口的complaints一致"
    )


class GetComplaintListComplaintsComplaintOrderInfo(BaseResponse):
    """投诉单关联订单信息条目.

    Attributes:
        transaction_id: 投诉单关联的微信支付交易单号。
        out_trade_no: 渠道单号，query_order接口返回的channel_order_id。
        amount: 订单金额，单位（分）。
        wxa_out_trade_no: 商户单号，商家在拉起支付时传的单号。
        wx_order_id: 小程序侧单号。
    """

    transaction_id: Optional[str] = Field(
        None, description="投诉单关联的微信支付交易单号"
    )
    out_trade_no: Optional[str] = Field(
        None, description="渠道单号，query_order接口返回的channel_order_id"
    )
    amount: Optional[JSONNumber] = Field(None, description="订单金额，单位（分）")
    wxa_out_trade_no: Optional[str] = Field(
        None, description="商户单号，商家在拉起支付时传的单号"
    )
    wx_order_id: Optional[str] = Field(None, description="小程序侧单号")


class GetComplaintListComplaintsComplaintMediaList(BaseResponse):
    """用户上传的投诉相关资料条目.

    Attributes:
        media_type: 媒体文件对应的业务类型，USER_COMPLAINT_IMAGE: 用户提交投诉时上传的图片凭证。
        media_url: 每一项的内容为string，媒体文件请求url。
    """

    media_type: Optional[str] = Field(
        None,
        description="媒体文件对应的业务类型，USER_COMPLAINT_IMAGE: 用户提交投诉时上传的图片凭证",
    )
    media_url: Optional[list[JSONValue]] = Field(
        None, description="每一项的内容为string，媒体文件请求url"
    )


class GetComplaintListComplaintsServiceOrderInfo(BaseResponse):
    """投诉单关联服务单信息条目.

    Attributes:
        order_id: 微信支付服务订单号，每个微信支付服务订单号与商户号下对应的商户服务订单号一一对应。
        out_order_no: 商户系统内部服务订单号（不是交易单号），与创建订单时一致。
        state: 此处上传的是用户发起投诉时的服务单状态，不会实时更新。
    """

    order_id: Optional[str] = Field(
        None,
        description="微信支付服务订单号，每个微信支付服务订单号与商户号下对应的商户服务订单号一一对应",
    )
    out_order_no: Optional[str] = Field(
        None, description="商户系统内部服务订单号（不是交易单号），与创建订单时一致"
    )
    state: Optional[str] = Field(
        None, description="此处上传的是用户发起投诉时的服务单状态，不会实时更新"
    )


class GetComplaintListComplaints(BaseResponse):
    """投诉条目.

    Attributes:
        complaint_id: 投诉id。
        complaint_time: 投诉时间 格式为yyyy-mm-dd'T'HH:MM:ssXXX，其中XXX为时区偏移，例如：2023-11-28T11:11:49+08:00。
        complaint_detail: 投诉内容。
        complaint_state: 投诉状态 PENDING-待处理。
        payer_phone: 投诉人联系方式。
        payer_open_id: 投诉人在商户AppID下的唯一标识。协议字段为 payer_openid。
        complaint_order_info: 投诉单关联订单信息。
        complaint_full_refunded: 投诉单下所有订单是否已全部全额退款。
        incoming_user_response: 投诉单是否有待回复的用户留言。
        user_complaint_times: 用户投诉次数。
        complaint_media_list: 用户上传的投诉相关资料，包括图片凭证等。
        problem_description: 用户发起投诉前选择的faq标题。
        problem_type: 问题类型为申请退款的单据是需要最高优先处理的单据。
        apply_refund_amount: 当问题类型为申请退款时, 有值, (单位:分)。
        user_tag_list: 用户标签列表，每一项内容为string。
        service_order_info: 投诉单关联服务单信息。
    """

    complaint_id: Optional[str] = Field(None, description="投诉id")
    complaint_time: Optional[str] = Field(
        None,
        description="投诉时间 格式为yyyy-mm-dd'T'HH:MM:ssXXX，其中XXX为时区偏移，例如：2023-11-28T11:11:49+08:00",
    )
    complaint_detail: Optional[str] = Field(None, description="投诉内容")
    complaint_state: Optional[str] = Field(None, description="投诉状态 PENDING-待处理")
    payer_phone: Optional[str] = Field(None, description="投诉人联系方式")
    payer_open_id: Optional[str] = Field(
        None, alias="payer_openid", description="投诉人在商户AppID下的唯一标识"
    )
    complaint_order_info: Optional[
        list[GetComplaintListComplaintsComplaintOrderInfo]
    ] = Field(None, description="投诉单关联订单信息")
    complaint_full_refunded: Optional[bool] = Field(
        None, description="投诉单下所有订单是否已全部全额退款"
    )
    incoming_user_response: Optional[bool] = Field(
        None, description="投诉单是否有待回复的用户留言"
    )
    user_complaint_times: Optional[int] = Field(None, description="用户投诉次数")
    complaint_media_list: Optional[
        list[GetComplaintListComplaintsComplaintMediaList]
    ] = Field(None, description="用户上传的投诉相关资料，包括图片凭证等")
    problem_description: Optional[str] = Field(
        None, description="用户发起投诉前选择的faq标题"
    )
    problem_type: Optional[str] = Field(
        None, description="问题类型为申请退款的单据是需要最高优先处理的单据"
    )
    apply_refund_amount: Optional[int] = Field(
        None, description="当问题类型为申请退款时, 有值, (单位:分)"
    )
    user_tag_list: Optional[list[JSONValue]] = Field(
        None, description="用户标签列表，每一项内容为string"
    )
    service_order_info: Optional[list[GetComplaintListComplaintsServiceOrderInfo]] = (
        Field(None, description="投诉单关联服务单信息")
    )


class GetComplaintListResponse(BaseResponse):
    """获取投诉列表的响应数据.

    Attributes:
        total: 总条数。
        complaints: 投诉列表。
    """

    total: Optional[int] = Field(None, ge=0, description="总条数")
    complaints: Optional[list[GetComplaintListComplaints]] = Field(
        None, description="投诉列表"
    )


class GetNegotiationHistoryHistory(BaseResponse):
    """协商历史条目.

    Attributes:
        log_id: 操作流水号。
        operator: 当前投诉协商记录的操作人。
        operate_time: 当前操作时间，格式为yyyy-mm-dd'T'HH:MM:ssXXX，其中XXX为时区偏移，例如：2023-11-28T11:11:49+08:00。
        operate_type: 当前投诉协商记录的操作类型。
        operate_details: 当前投诉协商记录的具体内容。
        complaint_media_list: 投诉单执行操作时上传的资料凭证，包含用户、商户、微信支付客服等角色操作。
    """

    log_id: Optional[str] = Field(None, description="操作流水号")
    operator: Optional[str] = Field(None, description="当前投诉协商记录的操作人")
    operate_time: Optional[str] = Field(
        None,
        description="当前操作时间，格式为yyyy-mm-dd'T'HH:MM:ssXXX，其中XXX为时区偏移，例如：2023-11-28T11:11:49+08:00",
    )
    operate_type: Optional[str] = Field(None, description="当前投诉协商记录的操作类型")
    operate_details: Optional[str] = Field(
        None, description="当前投诉协商记录的具体内容"
    )
    complaint_media_list: Optional[
        list[GetComplaintListComplaintsComplaintMediaList]
    ] = Field(
        None,
        description="投诉单执行操作时上传的资料凭证，包含用户、商户、微信支付客服等角色操作",
    )


class GetNegotiationHistoryResponse(BaseResponse):
    """获取协商历史的响应数据.

    Attributes:
        total: 总条数。
        history: 协商历史。
    """

    total: Optional[int] = Field(None, ge=0, description="总条数")
    history: Optional[list[GetNegotiationHistoryHistory]] = Field(
        None, description="协商历史"
    )


class GetUploadFileSignResponse(BaseResponse):
    """获取微信支付反馈投诉图片的签名头部的响应数据.

    Attributes:
        sign: 返回微信支付图片请求的Authorization头部值，具体使用方法可查看备注。
        cos_url: 当convert_cos为true时才有意义，返回转存后的url地址，30分钟有效。
    """

    sign: Optional[str] = Field(
        None,
        description="返回微信支付图片请求的Authorization头部值，具体使用方法可查看备注",
    )
    cos_url: Optional[str] = Field(
        None,
        description="当convert_cos为true时才有意义，返回转存后的url地址，30分钟有效",
    )


class QueryPunishmentReasonsRecoverySpecifications(BaseResponse):
    """被管控原因及解脱路径条目.

    Attributes:
        limitation_case_id: 该条管控原因对应的单据号，可与管控流水通知中的 business_code 关联。
        limitation_reason_type: 该条管控原因所属的类型。
        limitation_reason: 该条管控原因的简要描述。
        limitation_reason_describe: 该条管控原因的进一步说明，便于开发者理解为何被管控。
        relate_limitations: 在该条管控原因下，具体受影响的能力列表。
        other_relate_limitations: 若该条原因下还有未被标准枚举覆盖的管控能力，则通过该字段补充说明。
        recover_way: 微信支付建议的处理路径，开发者据此去微信支付商户平台进一步处理。
        recover_way_param: 解脱路径对应的补充参数，例如尽调单号、申诉单号、有权机关信息或经营类型确认单号。
        recover_help_url: 若微信支付提供进一步说明页面，则通过该字段返回。
        limitation_action_type: 该条管控原因对应的管控生效方式。
        limitation_start_date: 当处置方式为延迟管控时返回的预计开始时间。
        limitation_date: 该条管控原因实际生效的时间。
    """

    limitation_case_id: Optional[str] = Field(
        None,
        description="该条管控原因对应的单据号，可与管控流水通知中的 business_code 关联",
    )
    limitation_reason_type: Optional[str] = Field(
        None, description="该条管控原因所属的类型"
    )
    limitation_reason: Optional[str] = Field(None, description="该条管控原因的简要描述")
    limitation_reason_describe: Optional[str] = Field(
        None, description="该条管控原因的进一步说明，便于开发者理解为何被管控"
    )
    relate_limitations: Optional[Union[str, list[dict[str, JSONValue]]]] = Field(
        None, description="在该条管控原因下，具体受影响的能力列表"
    )
    other_relate_limitations: Optional[str] = Field(
        None,
        description="若该条原因下还有未被标准枚举覆盖的管控能力，则通过该字段补充说明",
    )
    recover_way: Optional[str] = Field(
        None,
        description="微信支付建议的处理路径，开发者据此去微信支付商户平台进一步处理",
    )
    recover_way_param: Optional[str] = Field(
        None,
        description="解脱路径对应的补充参数，例如尽调单号、申诉单号、有权机关信息或经营类型确认单号",
    )
    recover_help_url: Optional[str] = Field(
        None, description="若微信支付提供进一步说明页面，则通过该字段返回"
    )
    limitation_action_type: Optional[str] = Field(
        None, description="该条管控原因对应的管控生效方式"
    )
    limitation_start_date: Optional[str] = Field(
        None, description="当处置方式为延迟管控时返回的预计开始时间"
    )
    limitation_date: Optional[str] = Field(
        None, description="该条管控原因实际生效的时间"
    )


class QueryPunishmentReasonsResponse(BaseResponse):
    """商户被管控原因查询的响应数据.

    Attributes:
        app_id: 小程序 AppID。协议字段为 appid。
        nickname: 小程序昵称。
        merchant_code: 微信支付商户号。
        limited_functions: 商户被管控能力列表。
        other_limited_functions: 商户其他被管控能力描述。
        recovery_specifications: 被管控原因及解脱路径列表。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="小程序 AppID")
    nickname: Optional[str] = Field(None, description="小程序昵称")
    merchant_code: Optional[str] = Field(None, description="微信支付商户号")
    limited_functions: Optional[list[str]] = Field(
        None, description="商户被管控能力列表"
    )
    other_limited_functions: Optional[str] = Field(
        None, description="商户其他被管控能力描述"
    )
    recovery_specifications: Optional[
        list[QueryPunishmentReasonsRecoverySpecifications]
    ] = Field(None, description="被管控原因及解脱路径列表")


class UploadVpFileResponse(BaseResponse):
    """上传媒体文件的响应数据.

    Attributes:
        file_id: 返回文件id。
    """

    file_id: Optional[str] = Field(None, description="返回文件id")


class CompleteComplaintRequest(BaseRequest):
    """完成投诉处理的请求参数.

    Attributes:
        env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        complaint_id: 投诉id，获取投诉列表接口返回。
    """

    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    complaint_id: str = Field(description="投诉id，获取投诉列表接口返回。")


class GetComplaintDetailRequest(BaseRequest):
    """获取投诉详情的请求参数.

    Attributes:
        env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        complaint_id: 投诉id，get_complaint_list接口返回。
    """

    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    complaint_id: str = Field(description="投诉id，get_complaint_list接口返回。")


class GetComplaintListRequest(BaseRequest):
    """获取投诉列表的请求参数.

    Attributes:
        env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        begin_date: 筛选开始时间，格式为yyyy-mm-dd,如"2023-01-01"。
        end_date: 筛选结束时间，格式为yyyy-mm-dd,如"2023-01-01"。
        offset: 筛选偏移，从0开始。
        limit: 筛选最多返回条数。
    """

    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    begin_date: str = Field(
        description='筛选开始时间，格式为yyyy-mm-dd,如"2023-01-01"。'
    )
    end_date: str = Field(description='筛选结束时间，格式为yyyy-mm-dd,如"2023-01-01"。')
    offset: int = Field(ge=0, description="筛选偏移，从0开始。")
    limit: int = Field(description="筛选最多返回条数。")


class GetNegotiationHistoryRequest(BaseRequest):
    """获取协商历史的请求参数.

    Attributes:
        env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        complaint_id: 投诉id，get_complaint_list接口返回。
        offset: 筛选偏移，从0开始。
        limit: 筛选最多返回条数。
    """

    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    complaint_id: str = Field(description="投诉id，get_complaint_list接口返回。")
    offset: int = Field(ge=0, description="筛选偏移，从0开始。")
    limit: int = Field(description="筛选最多返回条数。")


class GetUploadFileSignRequest(BaseRequest):
    """获取微信支付反馈投诉图片的签名头部的请求参数.

    Attributes:
        env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        wx_pay_url: 微信支付的图片地址格式为"。协议字段为 wxpay_url。
        convert_cos: 是否转存到cos，转存后可以获得图片的临时下载地址，30分钟有效。
        complaint_id: 对应的反馈投诉id。
    """

    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    wx_pay_url: str = Field(
        alias="wxpay_url", description='微信支付的图片地址格式为"。'
    )
    convert_cos: bool = Field(
        description="是否转存到cos，转存后可以获得图片的临时下载地址，30分钟有效。"
    )
    complaint_id: str = Field(description="对应的反馈投诉id。")


class ResponseComplaintRequest(BaseRequest):
    """回复用户的请求参数.

    Attributes:
        env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        complaint_id: 投诉id，get_complaint_list接口返回。
        response_content: 回复内容。
        response_images: 每一项的内容为string，传upload_vp_file接口返回的file_id。
    """

    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    complaint_id: str = Field(description="投诉id，get_complaint_list接口返回。")
    response_content: str = Field(description="回复内容。")
    response_images: List[JSONValue] = Field(
        description="每一项的内容为string，传upload_vp_file接口返回的file_id。"
    )


class UploadVpFileRequest(BaseRequest):
    """上传媒体文件的请求参数.

    Attributes:
        env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
        base64_img: 经base64编码后的图片内容，使用这个字段最多只能传1m的图片，超过1m请使用img_url字段。
        img_url: 图片url，需要能直接下载，不能是返回302等返回码的地址，最高允许传2m图片（优先使用img_url）。
        file_name: 图片名称。
    """

    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )
    base64_img: str = Field(
        description="经base64编码后的图片内容，使用这个字段最多只能传1m的图片，超过1m请使用img_url字段。"
    )
    img_url: str = Field(
        description="图片url，需要能直接下载，不能是返回302等返回码的地址，最高允许传2m图片（优先使用img_url）。"
    )
    file_name: str = Field(description="图片名称。")

    @field_validator("base64_img")
    @classmethod
    def check_image_size(cls, value: str) -> str:
        """检查投诉材料图片的大小.

        Args:
            value (str): 图片的编码数据。

        Returns:
            str: 通过大小校验的图片数据。
        """
        # Base64 每四个字符表示三个字节，末尾的填充不计入图片长度。
        encoded = "".join(value.split()).rstrip("=")
        if len(encoded) * 3 // 4 > 1024 * 1024:
            raise ValueError("base64_img 图片不能超过 1 MiB")
        return value
