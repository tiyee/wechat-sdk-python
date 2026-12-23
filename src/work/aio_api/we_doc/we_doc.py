# Generated from src/work/api/we_doc/we_doc.py by tools/generate_aio_api.py.
"""企业微信微文档接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.we_doc.we_doc import (
    CreateDocBody,
    CreateDocResponse,
    CreateFormBody,
    CreateFormResponse,
    DelDocBody,
    DocGetAuthBody,
    DocGetAuthResponse,
    DocShareBody,
    DocShareResponse,
    FileUploadBody,
    FileUploadFinishBody,
    FileUploadFinishResponse,
    FileUploadInitBody,
    FileUploadInitResponse,
    FileUploadPartBody,
    FileUploadResponse,
    GetDocBaseInfoBody,
    GetDocBaseInfoResponse,
    GetFormAnswerBody,
    GetFormAnswerResponse,
    GetFormInfoBody,
    GetFormInfoResponse,
    GetFormStatisticBody,
    GetFormStatisticResponse,
    ImageUploadBody,
    ImageUploadResponse,
    ModDocJoinRuleBody,
    ModDocMemberBody,
    ModDocSaftySettingBody,
    ModifyFormBody,
    RenameDocBody,
)
from .. import WorkAPI


class WeDocAPI(WorkAPI):
    """企业微信微文档接口."""

    async def create_doc(self, **fields: Unpack[CreateDocBody]) -> CreateDocResponse:
        """接口英文名：create_doc.

        该接口用于新建文档。

        Args:
            **fields (Unpack[CreateDocBody]): 必填参数为 doc_type、doc_name。按 CreateDocBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateDocResponse: 包含 url、doc_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97460
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/create_doc",
            json=self._checked_body(CreateDocBody, fields),
            result_processor=response_parser(CreateDocResponse),
        )

    async def create_form(self, **fields: Unpack[CreateFormBody]) -> CreateFormResponse:
        """接口英文名：create_form.

        该接口用于创建收集表。

        Args:
            **fields (Unpack[CreateFormBody]): 必填参数为 form_info。按 CreateFormBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateFormResponse: 包含 form_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97462
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/create_form",
            json=self._checked_body(CreateFormBody, fields),
            result_processor=response_parser(CreateFormResponse),
        )

    async def del_doc(self, **fields: Unpack[DelDocBody]) -> StatusResponse:
        """接口英文名：del_doc.

        该接口用于删除文档。

        Args:
            **fields (Unpack[DelDocBody]): 按 DelDocBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97735
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/del_doc",
            json=self._checked_body(DelDocBody, fields, any_of=("doc_id", "form_id")),
            result_processor=response_parser(StatusResponse),
        )

    async def doc_get_auth(
        self, **fields: Unpack[DocGetAuthBody]
    ) -> DocGetAuthResponse:
        """接口英文名：doc_get_auth.

        该接口用于获取文档权限信息。

        Args:
            **fields (Unpack[DocGetAuthBody]): 必填参数为 doc_id。按 DocGetAuthBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            DocGetAuthResponse: 包含 access_rule、secure_setting、doc_member_list、co_auth_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97461
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/doc_get_auth",
            json=self._checked_body(DocGetAuthBody, fields),
            result_processor=response_parser(DocGetAuthResponse),
        )

    async def doc_share(self, **fields: Unpack[DocShareBody]) -> DocShareResponse:
        """接口英文名：doc_share.

        该接口用于分享文档。

        Args:
            **fields (Unpack[DocShareBody]): 按 DocShareBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            DocShareResponse: 包含 share_url。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97733
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/doc_share",
            json=self._checked_body(DocShareBody, fields, any_of=("doc_id", "form_id")),
            result_processor=response_parser(DocShareResponse),
        )

    async def file_upload(self, **fields: Unpack[FileUploadBody]) -> FileUploadResponse:
        """接口英文名：file_upload.

        该接口用于上传文档文件。

        Args:
            **fields (Unpack[FileUploadBody]): 必填参数为 doc_id、file_name、file_base64_content。按 FileUploadBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            FileUploadResponse: 包含 file_url。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101870
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/file_upload",
            json=self._checked_body(FileUploadBody, fields),
            result_processor=response_parser(FileUploadResponse),
        )

    async def file_upload_finish(
        self, **fields: Unpack[FileUploadFinishBody]
    ) -> FileUploadFinishResponse:
        """接口英文名：file_upload_finish.

        该接口用于分块上传完成。

        Args:
            **fields (Unpack[FileUploadFinishBody]): 必填参数为 upload_key。按 FileUploadFinishBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            FileUploadFinishResponse: 包含 file_url。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101871
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/file_upload_finish",
            json=self._checked_body(FileUploadFinishBody, fields),
            result_processor=response_parser(FileUploadFinishResponse),
        )

    async def file_upload_init(
        self, **fields: Unpack[FileUploadInitBody]
    ) -> FileUploadInitResponse:
        """接口英文名：file_upload_init.

        该接口用于分块上传初始化。

        Args:
            **fields (Unpack[FileUploadInitBody]): 必填参数为 doc_id、file_name、size、block_sha。按 FileUploadInitBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            FileUploadInitResponse: 包含 hit_exist、upload_key、file_url。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101871
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/file_upload_init",
            json=self._checked_body(FileUploadInitBody, fields),
            result_processor=response_parser(FileUploadInitResponse),
        )

    async def file_upload_part(
        self, **fields: Unpack[FileUploadPartBody]
    ) -> StatusResponse:
        """接口英文名：file_upload_part.

        该接口用于分块上传文件。

        Args:
            **fields (Unpack[FileUploadPartBody]): 必填参数为 upload_key、index、file_base64_content。按 FileUploadPartBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101871
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/file_upload_part",
            json=self._checked_body(FileUploadPartBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_doc_base_info(
        self, **fields: Unpack[GetDocBaseInfoBody]
    ) -> GetDocBaseInfoResponse:
        """接口英文名：get_doc_base_info.

        该接口用于获取文档基础信息。

        Args:
            **fields (Unpack[GetDocBaseInfoBody]): 必填参数为 doc_id。按 GetDocBaseInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetDocBaseInfoResponse: 包含 doc_base_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97734
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/get_doc_base_info",
            json=self._checked_body(GetDocBaseInfoBody, fields),
            result_processor=response_parser(GetDocBaseInfoResponse),
        )

    async def get_form_answer(
        self, **fields: Unpack[GetFormAnswerBody]
    ) -> GetFormAnswerResponse:
        """接口英文名：get_form_answer.

        该接口用于读取收集表答案。

        Args:
            **fields (Unpack[GetFormAnswerBody]): 必填参数为 repeated_id、answer_ids。按 GetFormAnswerBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetFormAnswerResponse: 包含 answer。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97819
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/get_form_answer",
            json=self._checked_body(GetFormAnswerBody, fields),
            result_processor=response_parser(GetFormAnswerResponse),
        )

    async def get_form_info(
        self, **fields: Unpack[GetFormInfoBody]
    ) -> GetFormInfoResponse:
        """接口英文名：get_form_info.

        该接口用于获取收集表信息。

        Args:
            **fields (Unpack[GetFormInfoBody]): 必填参数为 form_id。按 GetFormInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetFormInfoResponse: 包含 form_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97817
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/get_form_info",
            json=self._checked_body(GetFormInfoBody, fields),
            result_processor=response_parser(GetFormInfoResponse),
        )

    async def get_form_statistic(
        self, **fields: Unpack[GetFormStatisticBody]
    ) -> GetFormStatisticResponse:
        """接口英文名：get_form_statistic.

        该接口用于收集表的统计信息查询。

        Args:
            **fields (Unpack[GetFormStatisticBody]): 必填参数为 repeated_id、req_type。按 GetFormStatisticBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetFormStatisticResponse: 包含 fill_cnt、fill_user_cnt、unfill_user_cnt、submit_users 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97818
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/get_form_statistic",
            json=self._checked_body(
                GetFormStatisticBody,
                fields,
                required=("start_time", "end_time")
                if fields.get("req_type") == 2
                else (),
            ),
            result_processor=response_parser(GetFormStatisticResponse),
        )

    async def image_upload(
        self, **fields: Unpack[ImageUploadBody]
    ) -> ImageUploadResponse:
        """接口英文名：image_upload.

        该接口用于上传文档图片。

        Args:
            **fields (Unpack[ImageUploadBody]): 必填参数为 doc_id、base64_content。按 ImageUploadBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ImageUploadResponse: 包含 url、height、width、size。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99933
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/image_upload",
            json=self._checked_body(ImageUploadBody, fields),
            result_processor=response_parser(ImageUploadResponse),
        )

    async def mod_doc_join_rule(
        self, **fields: Unpack[ModDocJoinRuleBody]
    ) -> StatusResponse:
        """接口英文名：mod_doc_join_rule.

        该接口用于修改文档加入规则。

        Args:
            **fields (Unpack[ModDocJoinRuleBody]): 必填参数为 doc_id。按 ModDocJoinRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97778
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/mod_doc_join_rule",
            json=self._checked_body(ModDocJoinRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def mod_doc_member(
        self, **fields: Unpack[ModDocMemberBody]
    ) -> StatusResponse:
        """接口英文名：mod_doc_member.

        该接口用于修改文档成员与权限。

        Args:
            **fields (Unpack[ModDocMemberBody]): 必填参数为 doc_id。按 ModDocMemberBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97781
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/mod_doc_member",
            json=self._checked_body(ModDocMemberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def mod_doc_safty_setting(
        self, **fields: Unpack[ModDocSaftySettingBody]
    ) -> StatusResponse:
        """接口英文名：mod_doc_safty_setting.

        该接口用于修改文档安全设置。

        Args:
            **fields (Unpack[ModDocSaftySettingBody]): 必填参数为 doc_id。按 ModDocSaftySettingBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97782
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/mod_doc_safty_setting",
            json=self._checked_body(ModDocSaftySettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def modify_form(self, **fields: Unpack[ModifyFormBody]) -> StatusResponse:
        """接口英文名：modify_form.

        该接口用于编辑收集表。

        Args:
            **fields (Unpack[ModifyFormBody]): 必填参数为 oper、form_id。按 ModifyFormBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97816
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/modify_form",
            json=self._checked_body(ModifyFormBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def rename_doc(self, **fields: Unpack[RenameDocBody]) -> StatusResponse:
        """接口英文名：rename_doc.

        该接口用于重命名文档。

        Args:
            **fields (Unpack[RenameDocBody]): 必填参数为 new_name。按 RenameDocBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97736
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/rename_doc",
            json=self._checked_body(
                RenameDocBody, fields, any_of=("doc_id", "form_id")
            ),
            result_processor=response_parser(StatusResponse),
        )


WedocAPI = WeDocAPI
