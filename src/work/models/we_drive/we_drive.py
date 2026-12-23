"""企业微信微盘的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class FileAclAddBody(TypedDict, total=False):
    """新增指定人的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        file_id: 文件 ID。协议字段为 fileid。
        auth_info: 授权信息。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]
    auth_info: Required[list[JSONObject]]


class FileAclDelBody(TypedDict, total=False):
    """删除指定人的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        file_id: 文件 ID。协议字段为 fileid。
        auth_info: 授权信息。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]
    auth_info: Required[list[JSONObject]]


class FileCreateBody(TypedDict, total=False):
    """新建文件/微文档的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_id: 空间 ID。协议字段为 spaceid。
        father_id: 父级 ID。协议字段为 fatherid。
        file_type: 文件类型。
        file_name: 文件名。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    father_id: Required[Annotated[str, Field(alias="fatherid")]]
    file_type: Required[int]
    file_name: Required[str]


class FileCreateResponse(StatusResponse):
    """新建文件/微文档的返回字段.

    Attributes:
        file_id: 新建文件的fileid。
        url: 微文档的访问链接，仅在新建微文档时返回。
    """

    file_id: Optional[str] = Field(None, alias="fileid", description="新建文件的fileid")
    url: Optional[str] = Field(
        None, description="微文档的访问链接，仅在新建微文档时返回"
    )


class FileDeleteBody(TypedDict, total=False):
    """删除文件的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        file_id: 文件 ID。协议字段为 fileid。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[list[str], Field(alias="fileid")]]


class FileDownloadBody(TypedDict, total=False):
    """下载文件的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        file_id: 文件 ID。协议字段为 fileid。
        selected_ticket: 选中的票据。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Annotated[str, Field(alias="fileid")]
    selected_ticket: str


class FileDownloadResponse(StatusResponse):
    """下载文件的返回字段.

    Attributes:
        download_url: 下载请求url (有效期2个小时)。
        cookie_name: 下载请求带cookie的key。
        cookie_value: 下载请求带cookie的value。
    """

    download_url: JSONValue = Field(None, description="下载请求url (有效期2个小时)")
    cookie_name: JSONValue = Field(None, description="下载请求带cookie的key")
    cookie_value: JSONValue = Field(None, description="下载请求带cookie的value")


class FileInfoBody(TypedDict, total=False):
    """获取微盘文件信息的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        file_id: 文件 ID。协议字段为 fileid。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]


class FileInfoResponse(StatusResponse):
    """获取微盘文件信息的返回字段.

    Attributes:
        file_info: 文件信息。
    """

    file_info: JSONValue = Field(None, description="file_info")


class FileListBody(TypedDict, total=False):
    """获取文件列表的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_id: 空间 ID。协议字段为 spaceid。
        father_id: 父级 ID。协议字段为 fatherid。
        sort_type: 排序类型，最小值为 1，最大值为 6。
        start: 起始位置，最小值为 0。
        limit: 每页返回数量上限，最小值为 0，最大值为 1000。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    father_id: Required[Annotated[str, Field(alias="fatherid")]]
    sort_type: Required[Annotated[int, Field(ge=1, le=6)]]
    start: Required[Annotated[int, Field(ge=0)]]
    limit: Required[Annotated[int, Field(ge=0, le=1000)]]


class FileListResponse(StatusResponse):
    """获取文件列表的返回字段.

    Attributes:
        has_more: 是否还有下一页。
        next_start: 下次分批拉取对应的请求参数start值。
        file_list: 文件列表。
    """

    has_more: Optional[bool] = Field(
        None, description="true为列表还有内容, 需要继续分批拉取"
    )
    next_start: JSONValue = Field(None, description="下次分批拉取对应的请求参数start值")
    file_list: JSONValue = Field(None, description="文件列表")


class FileMoveBody(TypedDict, total=False):
    """移动文件的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        father_id: 父级 ID。协议字段为 fatherid。
        replace: 移动文件时是否替换同名目标。
        file_id: 文件 ID。协议字段为 fileid。
    """

    user_id: Annotated[str, Field(alias="userid")]
    father_id: Required[Annotated[str, Field(alias="fatherid")]]
    replace: bool
    file_id: Required[Annotated[list[str], Field(alias="fileid")]]


class FileMoveResponse(StatusResponse):
    """移动文件的返回字段.

    Attributes:
        file_list: 移动文件的信息列表。
    """

    file_list: JSONValue = Field(None, description="移动文件的信息列表")


class FileRenameBody(TypedDict, total=False):
    """重命名文件的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        file_id: 文件 ID。协议字段为 fileid。
        new_name: 新名称。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]
    new_name: Required[str]


class FileRenameResponse(StatusResponse):
    """重命名文件的返回字段.

    Attributes:
        file: 文件内容。
    """

    file: JSONValue = Field(None, description="file")


class FileSecureSettingBody(TypedDict, total=False):
    """修改文件安全设置的 JSON 业务字段.

    Attributes:
        file_id: 文件 ID。协议字段为 fileid。
        watermark: 水印。
    """

    file_id: Required[Annotated[str, Field(alias="fileid")]]
    watermark: JSONObject


class FileSettingBody(TypedDict, total=False):
    """设置微盘文件的分享权限的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        file_id: 文件 ID。协议字段为 fileid。
        auth_scope: 授权范围。
        auth: 授权信息。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]
    auth_scope: Required[int]
    auth: int


class FileShareBody(TypedDict, total=False):
    """获取分享链接的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        file_id: 文件 ID。协议字段为 fileid。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]


class FileShareResponse(StatusResponse):
    """获取分享链接的返回字段.

    Attributes:
        share_url: 分享文件的链接。
    """

    share_url: Optional[str] = Field(None, description="分享文件的链接")


class FileUploadBody(TypedDict, total=False):
    """上传文件的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_id: 空间 ID。协议字段为 spaceid。
        father_id: 父级 ID。协议字段为 fatherid。
        file_name: 文件名。
        file_base64_content: 文件内容的 Base64 编码。
        selected_ticket: 选中的票据。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    file_name: Required[str]
    file_base64_content: Required[str]
    selected_ticket: str


class FileUploadFinishBody(TypedDict, total=False):
    """分块上传完成的 JSON 业务字段.

    Attributes:
        upload_key: 上传密钥。
    """

    upload_key: Required[str]


class FileUploadFinishResponse(StatusResponse):
    """分块上传完成的返回字段.

    Attributes:
        file_id: 文件fileid。
    """

    file_id: Optional[str] = Field(None, alias="fileid", description="文件fileid")


class FileUploadInitBody(TypedDict, total=False):
    """分块上传初始化的 JSON 业务字段.

    Attributes:
        space_id: 空间 ID。协议字段为 spaceid。
        father_id: 父级 ID。协议字段为 fatherid。
        selected_ticket: 选中的票据。
        file_name: 文件名。
        size: 大小。
        block_sha: 分块摘要。
        skip_push_card: 是否跳过卡片推送。
    """

    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    selected_ticket: str
    file_name: Required[str]
    size: Required[int]
    block_sha: Required[list[str]]
    skip_push_card: bool


class FileUploadInitResponse(StatusResponse):
    """分块上传初始化的返回字段.

    Attributes:
        hit_exist: 是否命中秒传。
        upload_key: 文件上传凭证。
        file_id: 文件fileid。
    """

    hit_exist: Optional[bool] = Field(None, description="是否命中秒传")
    upload_key: Optional[str] = Field(None, description="文件上传凭证")
    file_id: Optional[str] = Field(None, alias="fileid", description="文件fileid")


class FileUploadPartBody(TypedDict, total=False):
    """分块上传文件的 JSON 业务字段.

    Attributes:
        upload_key: 上传密钥。
        index: 索引。
        file_base64_content: 文件内容的 Base64 编码。
    """

    upload_key: Required[str]
    index: Required[int]
    file_base64_content: Required[str]


class FileUploadResponse(StatusResponse):
    """上传文件的返回字段.

    Attributes:
        file_id: 新建文件的fielid。协议字段为 fileid。
    """

    file_id: Optional[str] = Field(None, alias="fileid", description="新建文件的fielid")


class GetFilePermissionBody(TypedDict, total=False):
    """获取文件权限信息的 JSON 业务字段.

    Attributes:
        file_id: 文件 ID。协议字段为 fileid。
    """

    file_id: Required[Annotated[str, Field(alias="fileid")]]


class GetFilePermissionResponse(StatusResponse):
    """获取文件权限信息的返回字段.

    Attributes:
        share_range: 文件分享设置。
        secure_setting: 文件安全配置。
        inherit_father_auth: 从文件父路径继承的权限。
        file_member_list: 查询fileid为文档时返回，为文档所在目录成员，以及其他授权列表。
        watermark: 水印相关设置（除show_visitor_name字段外，其余字段仅文档可设置）。
    """

    share_range: Optional[JSONObject] = Field(None, description="文件分享设置")
    secure_setting: Optional[JSONObject] = Field(None, description="文件安全配置")
    inherit_father_auth: Optional[JSONObject] = Field(
        None, description="从文件父路径继承的权限"
    )
    file_member_list: JSONValue = Field(
        None, description="查询fileid为文档时返回，为文档所在目录成员，以及其他授权列表"
    )
    watermark: Optional[JSONObject] = Field(
        None,
        description="水印相关设置（除show_visitor_name字段外，其余字段仅文档可设置）",
    )


class MngCapacityResponse(StatusResponse):
    """获取盘容量信息的返回字段.

    Attributes:
        total_capacity_for_all: 全员容量总数,单位是B。
        total_capacity_for_vip: 专业容量总数,单位是B。
    """

    total_capacity_for_all: Optional[int] = Field(
        None, description="全员容量总数,单位是B"
    )
    total_capacity_for_vip: Optional[int] = Field(
        None, description="专业容量总数,单位是B"
    )


class MngProInfoResponse(StatusResponse):
    """获取盘专业版信息的返回字段.

    Attributes:
        is_pro: true为专业版，false为不是专业版。
        total_vip_acct_num: 总的vip账号数量。
        use_vip_acct_num: 已使用的vip账号数量。
        pro_expire_time: 专业版到期时间，时间戳，精确到秒。
    """

    is_pro: Optional[bool] = Field(None, description="true为专业版，false为不是专业版")
    total_vip_acct_num: Optional[int] = Field(None, description="总的vip账号数量")
    use_vip_acct_num: Optional[int] = Field(None, description="已使用的vip账号数量")
    pro_expire_time: Optional[int] = Field(
        None, description="专业版到期时间，时间戳，精确到秒"
    )


class NewSpaceInfoBody(TypedDict, total=False):
    """获取空间信息的 JSON 业务字段.

    Attributes:
        space_id: 空间 ID。协议字段为 spaceid。
    """

    space_id: Required[Annotated[str, Field(alias="spaceid")]]


class NewSpaceInfoResponse(StatusResponse):
    """获取空间信息的返回字段.

    Attributes:
        space_info: 空间信息。
    """

    space_info: Optional[JSONObject] = Field(None, description="空间信息")


class SpaceAclAddBody(TypedDict, total=False):
    """添加成员/部门的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_id: 空间 ID。协议字段为 spaceid。
        auth_info: 授权信息。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    auth_info: Required[list[JSONObject]]


class SpaceAclDelBody(TypedDict, total=False):
    """移除成员/部门的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_id: 空间 ID。协议字段为 spaceid。
        auth_info: 授权信息。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    auth_info: Required[list[JSONObject]]


class SpaceCreateBody(TypedDict, total=False):
    """新建空间的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_name: 空间名称。
        auth_info: 授权信息。
        space_sub_type: 空间子类型。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_name: Required[str]
    auth_info: list[JSONObject]
    space_sub_type: int


class SpaceCreateResponse(StatusResponse):
    """新建空间的返回字段.

    Attributes:
        space_id: 空间id。协议字段为 spaceid。
    """

    space_id: JSONValue = Field(None, alias="spaceid", description="空间id")


class SpaceDismissBody(TypedDict, total=False):
    """解散空间的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_id: 空间 ID。协议字段为 spaceid。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]


class SpaceInfoBody(TypedDict, total=False):
    """获取空间信息的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_id: 空间 ID。协议字段为 spaceid。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]


class SpaceInfoResponse(StatusResponse):
    """获取空间信息的返回字段.

    Attributes:
        space_info: 空间信息。
    """

    space_info: JSONValue = Field(None, description="space_info")


class SpaceRenameBody(TypedDict, total=False):
    """重命名空间的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_id: 空间 ID。协议字段为 spaceid。
        space_name: 空间名称。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    space_name: Required[str]


class SpaceSettingBody(TypedDict, total=False):
    """修改微盘空间权限的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_id: 空间 ID。协议字段为 spaceid。
        enable_watermark: 是否启用水印。
        add_member_only_admin: 是否仅管理员可添加成员。
        enable_share_url: 是否启用分享链接。
        share_url_no_approve: 是否免审批访问分享链接。
        share_url_no_approve_default_auth: 免审批时的默认权限。
        ban_share_external: 是否禁止对外分享。
        default_file_scope: 默认文件权限范围。
        enable_confidential_mode: 是否开启保密模式。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    enable_watermark: bool
    add_member_only_admin: bool
    enable_share_url: bool
    share_url_no_approve: bool
    share_url_no_approve_default_auth: int
    ban_share_external: bool
    default_file_scope: int
    enable_confidential_mode: bool


class SpaceShareBody(TypedDict, total=False):
    """获取邀请链接的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        space_id: 空间 ID。协议字段为 spaceid。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]


class SpaceShareResponse(StatusResponse):
    """获取邀请链接的返回字段.

    Attributes:
        space_share_url: 邀请链接。
    """

    space_share_url: JSONValue = Field(None, description="邀请链接")
