from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateDocBody(TypedDict, total=False):
    """新建文档的 JSON 业务字段。"""

    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    doc_type: Required[int]
    doc_name: Required[str]
    admin_users: list[JSONValue]


class CreateDocResponse(StatusResponse):
    """新建文档的返回字段。"""

    url: Optional[str] = Field(None, description="新建文档的访问链接")
    doc_id: Optional[str] = Field(None, alias="docid", description="新建文档的docid")


class CreateFormBody(TypedDict, total=False):
    """创建收集表的 JSON 业务字段。"""

    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    form_info: Required[JSONObject]


class CreateFormResponse(StatusResponse):
    """创建收集表的返回字段。"""

    form_id: Optional[str] = Field(None, alias="formid", description="收集表id")


class DelDocBody(TypedDict, total=False):
    """删除文档的 JSON 业务字段。"""

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]


class DocGetAuthBody(TypedDict, total=False):
    """获取文档权限信息的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class DocGetAuthResponse(StatusResponse):
    """获取文档权限信息的返回字段。"""

    access_rule: Optional[JSONObject] = Field(None, description="文档的查看规则")
    secure_setting: JSONValue = Field(None, description="secure_setting")
    doc_member_list: Optional[list[JSONObject]] = Field(
        None, description="文档通知范围及权限列表"
    )
    co_auth_list: JSONValue = Field(
        None, description="文档查看权限特定部门列表，可以直接浏览文档"
    )


class DocShareBody(TypedDict, total=False):
    """分享文档的 JSON 业务字段。"""

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[JSONValue, Field(alias="formid")]


class DocShareResponse(StatusResponse):
    """分享文档的返回字段。"""

    share_url: Optional[str] = Field(None, description="文档分享链接")


class FileUploadBody(TypedDict, total=False):
    """上传文档文件的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    file_name: Required[str]
    file_base64_content: Required[str]


class FileUploadFinishBody(TypedDict, total=False):
    """分块上传完成的 JSON 业务字段。"""

    upload_key: Required[str]


class FileUploadFinishResponse(StatusResponse):
    """分块上传完成的返回字段。"""

    file_url: Optional[str] = Field(None, description="文件url")


class FileUploadInitBody(TypedDict, total=False):
    """分块上传初始化的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    file_name: Required[str]
    size: Required[int]
    block_sha: Required[list[str]]


class FileUploadInitResponse(StatusResponse):
    """分块上传初始化的返回字段。"""

    hit_exist: Optional[bool] = Field(None, description="是否命中秒传")
    upload_key: Optional[str] = Field(None, description="文件上传凭证")
    file_url: Optional[str] = Field(None, description="文件file_url")


class FileUploadPartBody(TypedDict, total=False):
    """分块上传文件的 JSON 业务字段。"""

    upload_key: Required[str]
    index: Required[int]
    file_base64_content: Required[str]


class FileUploadResponse(StatusResponse):
    """上传文档文件的返回字段。"""

    file_url: Optional[str] = Field(None, description="新建文件的url")


class GetDocBaseInfoBody(TypedDict, total=False):
    """获取文档基础信息的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetDocBaseInfoResponse(StatusResponse):
    """获取文档基础信息的返回字段。"""

    doc_base_info: JSONValue = Field(None, description="doc_base_info")


class GetFormAnswerBody(TypedDict, total=False):
    """读取收集表答案的 JSON 业务字段。"""

    repeated_id: Required[str]
    answer_ids: Required[list[JSONValue]]


class GetFormAnswerResponse(StatusResponse):
    """读取收集表答案的返回字段。"""

    answer: Optional[JSONObject] = Field(None, description="答案")


class GetFormInfoBody(TypedDict, total=False):
    """获取收集表信息的 JSON 业务字段。"""

    form_id: Required[Annotated[str, Field(alias="formid")]]


class GetFormInfoResponse(StatusResponse):
    """获取收集表信息的返回字段。"""

    form_info: Optional[JSONObject] = Field(None, description="收集表信息")


class GetFormStatisticBody(TypedDict, total=False):
    """收集表的统计信息查询的 JSON 业务字段。"""

    repeated_id: Required[str]
    req_type: Required[int]
    start_time: int
    end_time: int
    limit: int
    cursor: int


class GetFormStatisticResponse(StatusResponse):
    """收集表的统计信息查询的返回字段。"""

    fill_cnt: Optional[int] = Field(None, description="已填写次数")
    fill_user_cnt: Optional[int] = Field(None, description="已填写人数")
    unfill_user_cnt: Optional[int] = Field(None, description="未填写人数")
    submit_users: Optional[list[JSONObject]] = Field(None, description="已填写成员列表")
    unfill_users: Optional[list[JSONObject]] = Field(None, description="未填写成员列表")
    has_more: Optional[bool] = Field(None, description="是否还有更多成员")
    cursor: Optional[int] = Field(None, description="下一页查询使用的游标")


class ImageUploadBody(TypedDict, total=False):
    """上传文档图片的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    base64_content: Required[str]


class ImageUploadResponse(StatusResponse):
    """上传文档图片的返回字段。"""

    url: Optional[str] = Field(None, description="图片的url")
    height: JSONValue = Field(None, description="图片的高")
    width: JSONValue = Field(None, description="图片的宽")
    size: JSONValue = Field(None, description="图片的大小")


class ModDocJoinRuleBody(TypedDict, total=False):
    """修改文档加入规则的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    enable_corp_internal: bool
    corp_internal_auth: int
    enable_corp_external: bool
    corp_external_auth: int
    corp_internal_approve_only_by_admin: bool
    corp_external_approve_only_by_admin: bool
    ban_share_external: bool
    update_co_auth_list: bool
    co_auth_list: list[JSONObject]


class ModDocMemberBody(TypedDict, total=False):
    """修改文档成员与权限的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    update_file_member_list: list[JSONObject]
    del_file_member_list: list[JSONObject]


class ModDocSaftySettingBody(TypedDict, total=False):
    """修改文档安全设置的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    enable_read_only_copy: Annotated[bool, Field(alias="enable_readonly_copy")]
    watermark: JSONObject


class ModifyFormBody(TypedDict, total=False):
    """编辑收集表的 JSON 业务字段。"""

    oper: Required[int]
    form_id: Required[Annotated[str, Field(alias="formid")]]
    form_info: JSONObject


class RenameDocBody(TypedDict, total=False):
    """重命名文档的 JSON 业务字段。"""

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]
    new_name: Required[str]
