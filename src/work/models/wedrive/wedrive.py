from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class FileAclAddBody(TypedDict, total=False):
    """新增指定人的 JSON 业务字段。"""

    userid: JSONValue
    fileid: Required[JSONValue]
    auth_info: Required[list[JSONValue]]


class FileAclDelBody(TypedDict, total=False):
    """删除指定人的 JSON 业务字段。"""

    userid: JSONValue
    fileid: Required[JSONValue]
    auth_info: Required[list[JSONValue]]


class FileCreateBody(TypedDict, total=False):
    """新建文件/微文档的 JSON 业务字段。"""

    userid: str
    spaceid: Required[str]
    fatherid: Required[str]
    file_type: Required[JSONValue]
    file_name: Required[str]


class FileCreateResponse(StatusResponse):
    """新建文件/微文档的返回字段。"""

    fileid: Optional[str] = Field(None, description="新建文件的fileid")
    url: Optional[str] = Field(
        None, description="微文档的访问链接，仅在新建微文档时返回"
    )


class FileDeleteBody(TypedDict, total=False):
    """删除文件的 JSON 业务字段。"""

    userid: JSONValue
    fileid: Required[list[JSONValue]]


class FileDownloadBody(TypedDict, total=False):
    """下载文件的 JSON 业务字段。"""

    userid: JSONValue
    fileid: JSONValue
    selected_ticket: JSONValue


class FileDownloadResponse(StatusResponse):
    """下载文件的返回字段。"""

    download_url: JSONValue = Field(None, description="下载请求url (有效期2个小时)")
    cookie_name: JSONValue = Field(None, description="下载请求带cookie的key")
    cookie_value: JSONValue = Field(None, description="下载请求带cookie的value")


class FileInfoBody(TypedDict, total=False):
    """获取微盘文件信息的 JSON 业务字段。"""

    userid: str
    fileid: Required[str]


class FileInfoResponse(StatusResponse):
    """获取微盘文件信息的返回字段。"""

    file_info: JSONValue = Field(None, description="file_info")


class FileListBody(TypedDict, total=False):
    """获取文件列表的 JSON 业务字段。"""

    userid: str
    spaceid: Required[str]
    fatherid: Required[str]
    sort_type: Required[JSONValue]
    start: Required[JSONValue]
    limit: Required[JSONValue]


class FileListResponse(StatusResponse):
    """获取文件列表的返回字段。"""

    has_more: Optional[bool] = Field(
        None, description="true为列表还有内容, 需要继续分批拉取"
    )
    next_start: JSONValue = Field(None, description="下次分批拉取对应的请求参数start值")
    file_list: JSONValue = Field(None, description="文件列表")


class FileMoveBody(TypedDict, total=False):
    """移动文件的 JSON 业务字段。"""

    userid: str
    fatherid: Required[str]
    replace: bool
    fileid: Required[list[JSONValue]]


class FileMoveResponse(StatusResponse):
    """移动文件的返回字段。"""

    file_list: JSONValue = Field(None, description="移动文件的信息列表")


class FileRenameBody(TypedDict, total=False):
    """重命名文件的 JSON 业务字段。"""

    userid: str
    fileid: Required[str]
    new_name: Required[str]


class FileRenameResponse(StatusResponse):
    """重命名文件的返回字段。"""

    file: JSONValue = Field(None, description="file")


class FileSecureSettingBody(TypedDict, total=False):
    """修改文件安全设置的 JSON 业务字段。"""

    fileid: Required[str]
    watermark: JSONObject


class FileSettingBody(TypedDict, total=False):
    """设置微盘文件的分享权限的 JSON 业务字段。"""

    userid: JSONValue
    fileid: Required[JSONValue]
    auth_scope: Required[JSONValue]
    auth: JSONValue


class FileShareBody(TypedDict, total=False):
    """获取分享链接的 JSON 业务字段。"""

    userid: str
    fileid: Required[str]


class FileShareResponse(StatusResponse):
    """获取分享链接的返回字段。"""

    share_url: Optional[str] = Field(None, description="分享文件的链接")


class FileUploadBody(TypedDict, total=False):
    """上传文件的 JSON 业务字段。"""

    userid: str
    spaceid: str
    fatherid: str
    file_name: Required[str]
    file_base64_content: Required[str]
    selected_ticket: JSONValue


class FileUploadFinishBody(TypedDict, total=False):
    """分块上传完成的 JSON 业务字段。"""

    upload_key: Required[str]


class FileUploadFinishResponse(StatusResponse):
    """分块上传完成的返回字段。"""

    fileid: Optional[str] = Field(None, description="文件fileid")


class FileUploadInitBody(TypedDict, total=False):
    """分块上传初始化的 JSON 业务字段。"""

    spaceid: str
    fatherid: str
    selected_ticket: str
    file_name: Required[str]
    size: Required[int]
    block_sha: Required[list[str]]
    skip_push_card: bool


class FileUploadInitResponse(StatusResponse):
    """分块上传初始化的返回字段。"""

    hit_exist: Optional[bool] = Field(None, description="是否命中秒传")
    upload_key: Optional[str] = Field(None, description="文件上传凭证")
    fileid: Optional[str] = Field(None, description="文件fileid")


class FileUploadPartBody(TypedDict, total=False):
    """分块上传文件的 JSON 业务字段。"""

    upload_key: Required[str]
    index: Required[int]
    file_base64_content: Required[str]


class FileUploadResponse(StatusResponse):
    """上传文件的返回字段。"""

    fileid: Optional[str] = Field(None, description="新建文件的fielid")


class GetFilePermissionBody(TypedDict, total=False):
    """获取文件权限信息的 JSON 业务字段。"""

    fileid: Required[str]


class GetFilePermissionResponse(StatusResponse):
    """获取文件权限信息的返回字段。"""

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
    """获取盘容量信息的返回字段。"""

    total_capacity_for_all: Optional[int] = Field(
        None, description="全员容量总数,单位是B"
    )
    total_capacity_for_vip: Optional[int] = Field(
        None, description="专业容量总数,单位是B"
    )


class MngProInfoResponse(StatusResponse):
    """获取盘专业版信息的返回字段。"""

    is_pro: Optional[bool] = Field(None, description="true为专业版，false为不是专业版")
    total_vip_acct_num: Optional[int] = Field(None, description="总的vip账号数量")
    use_vip_acct_num: Optional[int] = Field(None, description="已使用的vip账号数量")
    pro_expire_time: Optional[int] = Field(
        None, description="专业版到期时间，时间戳，精确到秒"
    )


class NewSpaceInfoBody(TypedDict, total=False):
    """获取空间信息的 JSON 业务字段。"""

    spaceid: Required[str]


class NewSpaceInfoResponse(StatusResponse):
    """获取空间信息的返回字段。"""

    space_info: Optional[JSONObject] = Field(None, description="空间信息")


class SpaceAclAddBody(TypedDict, total=False):
    """添加成员/部门的 JSON 业务字段。"""

    userid: JSONValue
    spaceid: Required[JSONValue]
    auth_info: Required[list[JSONValue]]


class SpaceAclDelBody(TypedDict, total=False):
    """移除成员/部门的 JSON 业务字段。"""

    userid: JSONValue
    spaceid: Required[JSONValue]
    auth_info: Required[list[JSONValue]]


class SpaceCreateBody(TypedDict, total=False):
    """新建空间的 JSON 业务字段。"""

    userid: JSONValue
    space_name: Required[JSONValue]
    auth_info: list[JSONValue]
    space_sub_type: JSONValue


class SpaceCreateResponse(StatusResponse):
    """新建空间的返回字段。"""

    spaceid: JSONValue = Field(None, description="空间id")


class SpaceDismissBody(TypedDict, total=False):
    """解散空间的 JSON 业务字段。"""

    userid: JSONValue
    spaceid: Required[JSONValue]


class SpaceInfoBody(TypedDict, total=False):
    """获取空间信息的 JSON 业务字段。"""

    userid: JSONValue
    spaceid: Required[JSONValue]


class SpaceInfoResponse(StatusResponse):
    """获取空间信息的返回字段。"""

    space_info: JSONValue = Field(None, description="space_info")


class SpaceRenameBody(TypedDict, total=False):
    """重命名空间的 JSON 业务字段。"""

    userid: JSONValue
    spaceid: Required[JSONValue]
    space_name: Required[JSONValue]


class SpaceSettingBody(TypedDict, total=False):
    """修改微盘空间权限的 JSON 业务字段。"""

    userid: JSONValue
    spaceid: Required[JSONValue]
    enable_watermark: JSONValue
    add_member_only_admin: JSONValue
    enable_share_url: JSONValue
    share_url_no_approve: JSONValue
    share_url_no_approve_default_auth: JSONValue
    ban_share_external: JSONValue
    default_file_scope: JSONValue
    enable_confidential_mode: JSONValue


class SpaceShareBody(TypedDict, total=False):
    """获取邀请链接的 JSON 业务字段。"""

    userid: JSONValue
    spaceid: Required[JSONValue]


class SpaceShareResponse(StatusResponse):
    """获取邀请链接的返回字段。"""

    space_share_url: JSONValue = Field(None, description="邀请链接")
