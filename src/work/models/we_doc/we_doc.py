"""企业微信微文档的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class CreateDocBody(TypedDict, total=False):
    """新建文档的 JSON 业务字段.

    Attributes:
        space_id: 空间 ID。协议字段为 spaceid。
        father_id: 父级 ID。协议字段为 fatherid。
        doc_type: 文档类型。
        doc_name: 文档名称。
        admin_users: 管理员账号。
    """

    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    doc_type: Required[int]
    doc_name: Required[str]
    admin_users: list[str]


class CreateDocResponse(StatusResponse):
    """新建文档的返回字段.

    Attributes:
        url: 新建文档的访问链接。
        doc_id: 新建文档的docid。
    """

    url: Optional[str] = Field(None, description="新建文档的访问链接")
    doc_id: Optional[str] = Field(None, alias="docid", description="新建文档的docid")


class CreateFormBody(TypedDict, total=False):
    """创建收集表的 JSON 业务字段.

    Attributes:
        space_id: 空间 ID。协议字段为 spaceid。
        father_id: 父级 ID。协议字段为 fatherid。
        form_info: 表单信息。
    """

    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    form_info: Required[JSONObject]


class CreateFormResponse(StatusResponse):
    """创建收集表的返回字段.

    Attributes:
        form_id: 收集表id。协议字段为 formid。
    """

    form_id: Optional[str] = Field(None, alias="formid", description="收集表id")


class DelDocBody(TypedDict, total=False):
    """删除文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        form_id: 表单 ID。协议字段为 formid。
    """

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]


class DocGetAuthBody(TypedDict, total=False):
    """获取文档权限信息的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class DocGetAuthResponse(StatusResponse):
    """获取文档权限信息的返回字段.

    Attributes:
        access_rule: 文档的查看规则。
        secure_setting: 安全设置。
        doc_member_list: 文档通知范围及权限列表。
        co_auth_list: 文档查看权限特定部门列表，可以直接浏览文档。
    """

    access_rule: Optional[JSONObject] = Field(None, description="文档的查看规则")
    secure_setting: JSONValue = Field(None, description="secure_setting")
    doc_member_list: Optional[list[JSONObject]] = Field(
        None, description="文档通知范围及权限列表"
    )
    co_auth_list: JSONValue = Field(
        None, description="文档查看权限特定部门列表，可以直接浏览文档"
    )


class DocShareBody(TypedDict, total=False):
    """分享文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        form_id: 表单 ID。协议字段为 formid。
    """

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]


class DocShareResponse(StatusResponse):
    """分享文档的返回字段.

    Attributes:
        share_url: 文档分享链接。
    """

    share_url: Optional[str] = Field(None, description="文档分享链接")


class FileUploadBody(TypedDict, total=False):
    """上传文档文件的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        file_name: 文件名。
        file_base64_content: 文件内容的 Base64 编码。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    file_name: Required[str]
    file_base64_content: Required[str]


class FileUploadFinishBody(TypedDict, total=False):
    """分块上传完成的 JSON 业务字段.

    Attributes:
        upload_key: 上传密钥。
    """

    upload_key: Required[str]


class FileUploadFinishResponse(StatusResponse):
    """分块上传完成的返回字段.

    Attributes:
        file_url: 文件url。
    """

    file_url: Optional[str] = Field(None, description="文件url")


class FileUploadInitBody(TypedDict, total=False):
    """分块上传初始化的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        file_name: 文件名。
        size: 大小。
        block_sha: 分块摘要。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    file_name: Required[str]
    size: Required[int]
    block_sha: Required[list[str]]


class FileUploadInitResponse(StatusResponse):
    """分块上传初始化的返回字段.

    Attributes:
        hit_exist: 是否命中秒传。
        upload_key: 文件上传凭证。
        file_url: 文件file_url。
    """

    hit_exist: Optional[bool] = Field(None, description="是否命中秒传")
    upload_key: Optional[str] = Field(None, description="文件上传凭证")
    file_url: Optional[str] = Field(None, description="文件file_url")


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
    """上传文档文件的返回字段.

    Attributes:
        file_url: 新建文件的url。
    """

    file_url: Optional[str] = Field(None, description="新建文件的url")


class GetDocBaseInfoBody(TypedDict, total=False):
    """获取文档基础信息的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetDocBaseInfoResponse(StatusResponse):
    """获取文档基础信息的返回字段.

    Attributes:
        doc_base_info: 文档基础信息。
    """

    doc_base_info: JSONValue = Field(None, description="doc_base_info")


class GetFormAnswerBody(TypedDict, total=False):
    """读取收集表答案的 JSON 业务字段.

    Attributes:
        repeated_id: 重复项 ID。
        answer_ids: 答案 ID 列表。
    """

    repeated_id: Required[str]
    answer_ids: Required[list[int]]


class GetFormAnswerResponse(StatusResponse):
    """读取收集表答案的返回字段.

    Attributes:
        answer: 答案。
    """

    answer: Optional[JSONObject] = Field(None, description="答案")


class GetFormInfoBody(TypedDict, total=False):
    """获取收集表信息的 JSON 业务字段.

    Attributes:
        form_id: 表单 ID。协议字段为 formid。
    """

    form_id: Required[Annotated[str, Field(alias="formid")]]


class GetFormInfoResponse(StatusResponse):
    """获取收集表信息的返回字段.

    Attributes:
        form_info: 收集表信息。
    """

    form_info: Optional[JSONObject] = Field(None, description="收集表信息")


class GetFormStatisticBody(TypedDict, total=False):
    """收集表的统计信息查询的 JSON 业务字段.

    Attributes:
        repeated_id: 重复项 ID。
        req_type: 请求类型。
        start_time: 开始时间。
        end_time: 结束时间。
        limit: 每页返回数量上限。
        cursor: 分页游标。
    """

    repeated_id: Required[str]
    req_type: Required[int]
    start_time: int
    end_time: int
    limit: int
    cursor: int


class GetFormStatisticResponse(StatusResponse):
    """收集表的统计信息查询的返回字段.

    Attributes:
        fill_cnt: 已填写次数。
        fill_user_cnt: 已填写人数。
        unfill_user_cnt: 未填写人数。
        submit_users: 已填写成员列表。
        unfill_users: 未填写成员列表。
        has_more: 是否还有下一页。
        cursor: 下一页查询使用的游标。
    """

    fill_cnt: Optional[int] = Field(None, description="已填写次数")
    fill_user_cnt: Optional[int] = Field(None, description="已填写人数")
    unfill_user_cnt: Optional[int] = Field(None, description="未填写人数")
    submit_users: Optional[list[JSONObject]] = Field(None, description="已填写成员列表")
    unfill_users: Optional[list[JSONObject]] = Field(None, description="未填写成员列表")
    has_more: Optional[bool] = Field(None, description="是否还有更多成员")
    cursor: Optional[int] = Field(None, description="下一页查询使用的游标")


class ImageUploadBody(TypedDict, total=False):
    """上传文档图片的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        base64_content: Base64 编码的内容。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    base64_content: Required[str]


class ImageUploadResponse(StatusResponse):
    """上传文档图片的返回字段.

    Attributes:
        url: 图片的url。
        height: 图片的高。
        width: 图片的宽。
        size: 图片的大小。
    """

    url: Optional[str] = Field(None, description="图片的url")
    height: JSONValue = Field(None, description="图片的高")
    width: JSONValue = Field(None, description="图片的宽")
    size: JSONValue = Field(None, description="图片的大小")


class ModDocJoinRuleBody(TypedDict, total=False):
    """修改文档加入规则的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        enable_corp_internal: 是否向企业内部开放。
        corp_internal_auth: 企业内部权限。
        enable_corp_external: 是否向企业外部开放。
        corp_external_auth: 企业外部权限。
        corp_internal_approve_only_by_admin: 是否仅管理员可审批企业内部访问。
        corp_external_approve_only_by_admin: 是否仅管理员可审批企业外部访问。
        ban_share_external: 是否禁止对外分享。
        update_co_auth_list: 更新协作权限列表。
        co_auth_list: 协作权限列表。
    """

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
    """修改文档成员与权限的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        update_file_member_list: 更新文件成员列表。
        del_file_member_list: 要删除的文件成员。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    update_file_member_list: list[JSONObject]
    del_file_member_list: list[JSONObject]


class ModDocSaftySettingBody(TypedDict, total=False):
    """修改文档安全设置的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        enable_read_only_copy: 是否允许只读用户复制。协议字段为 enable_readonly_copy。
        watermark: 水印。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    enable_read_only_copy: Annotated[bool, Field(alias="enable_readonly_copy")]
    watermark: JSONObject


class ModifyFormBody(TypedDict, total=False):
    """编辑收集表的 JSON 业务字段.

    Attributes:
        oper: 操作。
        form_id: 表单 ID。协议字段为 formid。
        form_info: 表单信息。
    """

    oper: Required[int]
    form_id: Required[Annotated[str, Field(alias="formid")]]
    form_info: JSONObject


class RenameDocBody(TypedDict, total=False):
    """重命名文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        form_id: 表单 ID。协议字段为 formid。
        new_name: 新名称。
    """

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]
    new_name: Required[str]
