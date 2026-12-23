"""微信公共组件账号的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field

from . import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
)


class ProductQualification(RequestFields, total=False):
    """商品资质证明.

    Attributes:
        qua_url: 资质证明链接，最大长度为 10。
    """

    qua_url: Optional[Annotated[list[JSONValue], Field(max_length=10)]]


class AccessTokenParams(BaseRequest):
    """获取接口调用凭据的查询参数.

    Attributes:
        app_id: 当前调用账号的 AppID。协议字段为 appid。
        secret: 当前调用账号的 AppSecret。
        grant_type: 填写 client_credential。
    """

    app_id: str = Field(alias="appid", min_length=1, description="当前调用账号的 AppID")
    secret: str = Field(min_length=1, description="当前调用账号的 AppSecret")
    grant_type: Literal["client_credential"] = Field(
        description="填写 client_credential"
    )


class StableAccessTokenBody(AccessTokenParams):
    """获取稳定版接口调用凭据的请求体.

    Attributes:
        force_refresh: 是否强制刷新接口调用凭据。
    """

    force_refresh: Optional[bool] = Field(False, description="是否强制刷新接口调用凭据")


class ImageUrlParams(BaseRequest):
    """图片地址查询参数.

    Attributes:
        img_url: 待识别或处理的图片链接。
    """

    img_url: Optional[str] = Field(None, description="待识别或处理的图片链接")


class CustomerServiceListParams(BaseRequest):
    """客服账号列表的查询参数.

    Attributes:
        business_id: 客服子商户的business_id，对于普通小程序客服不需要填business_id。
    """

    business_id: Optional[str] = Field(
        None,
        description="客服子商户的business_id，对于普通小程序客服不需要填business_id",
    )


class MediaIdParams(BaseRequest):
    """素材标识查询参数.

    Attributes:
        media_id: uploadVoice接口返回的serverID。
    """

    media_id: str = Field(min_length=1, description="uploadVoice接口返回的serverID")


class MediaTypeParams(BaseRequest):
    """素材类型查询参数.

    Attributes:
        type: 媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb）。
    """

    type: Literal["image", "voice", "video", "thumb"] = Field(
        description="媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb）"
    )


class TemplateKeywordsParams(BaseRequest):
    """模板关键词查询参数.

    Attributes:
        tid: 模板标题 id，可通过接口获取。
    """

    tid: str = Field(min_length=1, description="模板标题 id，可通过接口获取")


class TemplateTitlesParams(BaseRequest):
    """模板标题查询参数.

    Attributes:
        ids: 类目 id，多个用逗号隔开。
        start: 用于分页，表示从 start 开始。
        limit: 用于分页，表示拉取 limit 条记录。
    """

    ids: str = Field(description="类目 id，多个用逗号隔开")
    start: int = Field(ge=0, description="用于分页，表示从 start 开始")
    limit: int = Field(ge=0, le=30, description="用于分页，表示拉取 limit 条记录")


class SessionSignatureParams(BaseRequest):
    """用户会话签名参数.

    Attributes:
        open_id: 用户唯一标识符。协议字段为 openid。
        signature: 用sessionkey作为密钥对空字符串签名得到的结果。
        sig_method: 用户登录态签名的哈希方法，目前只支持 hmac_sha256。
    """

    open_id: str = Field(alias="openid", min_length=1, description="用户唯一标识符")
    signature: str = Field(
        min_length=1, description="用sessionkey作为密钥对空字符串签名得到的结果"
    )
    sig_method: Literal["hmac_sha256"] = Field(
        "hmac_sha256", description="用户登录态签名的哈希方法，目前只支持 hmac_sha256"
    )


class CustomerServiceAccountParams(BaseRequest):
    """指定客服账号的查询参数.

    Attributes:
        kf_account: 完整客服账号。
    """

    kf_account: str = Field(description="完整客服账号")


class ServerIPResponse(BaseResponse):
    """微信服务器 IP 地址列表.

    Attributes:
        ip_list: 微信服务器IP地址列表。
    """

    ip_list: list[str] = Field(description="微信服务器IP地址列表")


class DailyQuota(BaseResponse):
    """quota详情.

    Attributes:
        daily_limit: 当天该账号可调用该接口的次数。
        used: 当天已经调用的次数。
        remain: 当天剩余调用次数。
    """

    daily_limit: Optional[int] = Field(None, description="当天该账号可调用该接口的次数")
    used: Optional[int] = Field(None, description="当天已经调用的次数")
    remain: Optional[int] = Field(None, description="当天剩余调用次数")


class RateLimit(BaseResponse):
    """普通调用频率限制的字段.

    Attributes:
        call_count: 周期内可调用数量，单位 次。
        refresh_second: 更新周期，单位 秒。
    """

    call_count: Optional[int] = Field(None, description="周期内可调用数量，单位 次")
    refresh_second: Optional[int] = Field(None, description="更新周期，单位 秒")


class ApiQuotaResponse(BaseResponse):
    """接口调用额度.

    Attributes:
        quota: quota详情。
        rate_limit: 普通调用频率限制。
        component_rate_limit: 代调用频率限制。
    """

    quota: Optional[DailyQuota] = Field(None, description="quota详情")
    rate_limit: Optional[RateLimit] = Field(None, description="普通调用频率限制")
    component_rate_limit: Optional[RateLimit] = Field(
        None, description="代调用频率限制"
    )


class RidInfoRequest(BaseResponse):
    """查询请求诊断信息的参数.

    Attributes:
        invoke_time: 发起请求的时间戳。
        cost_in_ms: 请求毫秒级耗时。
        request_url: 请求的URL参数。
        request_body: post请求的请求参数。
        response_body: 接口请求返回参数。
        client_ip: 接口请求的客户端ip。
    """

    invoke_time: Optional[int] = Field(None, description="发起请求的时间戳")
    cost_in_ms: Optional[JSONNumber] = Field(None, description="请求毫秒级耗时")
    request_url: Optional[str] = Field(None, description="请求的URL参数")
    request_body: Optional[str] = Field(None, description="post请求的请求参数")
    response_body: Optional[str] = Field(None, description="接口请求返回参数")
    client_ip: Optional[str] = Field(None, description="接口请求的客户端ip")


class RidInfoResponse(BaseResponse):
    """微信请求诊断信息.

    Attributes:
        request: 该rid对应的请求详情。
    """

    request: Optional[RidInfoRequest] = Field(None, description="该rid对应的请求详情")


class CallbackCheckDns(BaseResponse):
    """DNS解析结果条目.

    Attributes:
        ip: 解析出来的ip。
        real_operator: ip对应的运营商。
    """

    ip: Optional[str] = Field(None, description="解析出来的ip")
    real_operator: Optional[str] = Field(None, description="ip对应的运营商")


class CallbackCheckPing(BaseResponse):
    """PING检测结果条目.

    Attributes:
        ip: ping的ip，执行命令为ping ip –c 1-w 1 -q。
        from_operator: ping的源头的运营商，由请求中的check_operator控制。
        package_loss: ping的丢包率，0%表示无丢包，100%表示全部丢包。
        time: 时间。
    """

    ip: Optional[str] = Field(
        None, description="ping的ip，执行命令为ping ip –c 1-w 1 -q"
    )
    from_operator: Optional[str] = Field(
        None, description="ping的源头的运营商，由请求中的check_operator控制"
    )
    package_loss: Optional[str] = Field(
        None, description="ping的丢包率，0%表示无丢包，100%表示全部丢包"
    )
    time: Optional[str] = Field(None, description="时间")


class CallbackCheckResponse(BaseResponse):
    """回调地址的网络检测结果.

    Attributes:
        dns: DNS解析结果列表。
        ping: PING检测结果列表。
    """

    dns: Optional[list[CallbackCheckDns]] = Field(None, description="DNS解析结果列表")
    ping: Optional[list[CallbackCheckPing]] = Field(
        None, description="PING检测结果列表"
    )


class CallbackCheckRequest(BaseRequest):
    """检测回调地址的请求参数.

    Attributes:
        action: 连通性检测动作。
        check_operator: 执行检测的运营商。
    """

    action: Literal["dns", "ping", "all"] = Field(description="连通性检测动作")
    check_operator: Literal["CHINANET", "UNICOM", "CAP", "DEFAULT"] = Field(
        description="执行检测的运营商"
    )


class GetApiQuotaRequest(BaseRequest):
    """指定接口的额度查询参数.

    Attributes:
        cgi_path: 待查询调用额度的 API 路径。
    """

    cgi_path: str = Field(min_length=1, description="待查询调用额度的 API 路径")


class ClearApiQuotaRequest(BaseRequest):
    """重置指定接口额度的请求参数.

    Attributes:
        cgi_path: 待重置调用额度的 API 路径。
    """

    cgi_path: str = Field(min_length=1, description="待重置调用额度的 API 路径")


class ClearQuotaRequest(BaseRequest):
    """重置账号调用额度的请求参数.

    Attributes:
        app_id: 需要重置调用额度的账号 AppID。协议字段为 appid。
    """

    app_id: str = Field(
        alias="appid", min_length=1, description="需要重置调用额度的账号 AppID"
    )


class ClearQuotaByAppSecretRequest(BaseRequest):
    """使用应用密钥重置额度的请求参数.

    Attributes:
        app_id: 需要重置调用额度的账号 AppID。协议字段为 appid。
        app_secret: 该账号的 AppSecret。协议字段为 appsecret。
    """

    app_id: str = Field(
        alias="appid", min_length=1, description="需要重置调用额度的账号 AppID"
    )
    app_secret: str = Field(
        alias="appsecret", min_length=1, description="该账号的 AppSecret"
    )


class GetRidInfoRequest(BaseRequest):
    """按请求标识查询诊断信息的参数.

    Attributes:
        rid: 微信接口返回的错误请求标识。
    """

    rid: str = Field(min_length=1, description="微信接口返回的错误请求标识")
