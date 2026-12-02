# Generated from src/work/api/we_doc/we_doc.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.we_doc.document import DocumentAPI
from wechat_sdk.work.aio_api.we_doc.smart_doc import SmartDocAPI
from wechat_sdk.work.aio_api.we_doc.smart_sheet.smart_sheet import SmartSheetAPI
from wechat_sdk.work.aio_api.we_doc.spreadsheet import SpreadsheetAPI
from wechat_sdk.work.aio_api.we_doc.vip import VipAPI
from wechat_sdk.work.models.we_doc.we_doc import (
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


class WeDocAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.document = DocumentAPI(client)
        self.smart_doc = self.smartdoc = SmartDocAPI(client)
        self.smart_sheet = self.smartsheet = SmartSheetAPI(client)
        self.spreadsheet = SpreadsheetAPI(client)
        self.vip = VipAPI(client)

    async def create_doc(self, **fields: Unpack[CreateDocBody]) -> CreateDocResponse:
        """接口英文名：create_doc

        该接口用于新建文档。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateDocBody]
        :returns: CreateDocResponse 对象，保留微信返回的业务字段。
        :rtype: CreateDocResponse

        https://developer.work.weixin.qq.com/document/path/97460
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/create_doc",
            json=self._checked_body(CreateDocBody, fields),
            result_processor=response_parser(CreateDocResponse),
        )

    async def create_form(self, **fields: Unpack[CreateFormBody]) -> CreateFormResponse:
        """接口英文名：create_form

        该接口用于创建收集表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateFormBody]
        :returns: CreateFormResponse 对象，保留微信返回的业务字段。
        :rtype: CreateFormResponse

        https://developer.work.weixin.qq.com/document/path/97462
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/create_form",
            json=self._checked_body(CreateFormBody, fields),
            result_processor=response_parser(CreateFormResponse),
        )

    async def del_doc(self, **fields: Unpack[DelDocBody]) -> StatusResponse:
        """接口英文名：del_doc

        该接口用于删除文档。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelDocBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：doc_get_auth

        该接口用于获取文档权限信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DocGetAuthBody]
        :returns: DocGetAuthResponse 对象，保留微信返回的业务字段。
        :rtype: DocGetAuthResponse

        https://developer.work.weixin.qq.com/document/path/97461
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/doc_get_auth",
            json=self._checked_body(DocGetAuthBody, fields),
            result_processor=response_parser(DocGetAuthResponse),
        )

    async def doc_share(self, **fields: Unpack[DocShareBody]) -> DocShareResponse:
        """接口英文名：doc_share

        该接口用于分享文档。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DocShareBody]
        :returns: DocShareResponse 对象，保留微信返回的业务字段。
        :rtype: DocShareResponse

        https://developer.work.weixin.qq.com/document/path/97733
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/doc_share",
            json=self._checked_body(DocShareBody, fields, any_of=("doc_id", "form_id")),
            result_processor=response_parser(DocShareResponse),
        )

    async def file_upload(self, **fields: Unpack[FileUploadBody]) -> FileUploadResponse:
        """接口英文名：file_upload

        该接口用于上传文档文件。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileUploadBody]
        :returns: FileUploadResponse 对象，保留微信返回的业务字段。
        :rtype: FileUploadResponse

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
        """接口英文名：file_upload_finish

        该接口用于分块上传完成。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileUploadFinishBody]
        :returns: FileUploadFinishResponse 对象，保留微信返回的业务字段。
        :rtype: FileUploadFinishResponse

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
        """接口英文名：file_upload_init

        该接口用于分块上传初始化。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileUploadInitBody]
        :returns: FileUploadInitResponse 对象，保留微信返回的业务字段。
        :rtype: FileUploadInitResponse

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
        """接口英文名：file_upload_part

        该接口用于分块上传文件。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileUploadPartBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：get_doc_base_info

        该接口用于获取文档基础信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetDocBaseInfoBody]
        :returns: GetDocBaseInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetDocBaseInfoResponse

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
        """接口英文名：get_form_answer

        该接口用于读取收集表答案。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetFormAnswerBody]
        :returns: GetFormAnswerResponse 对象，保留微信返回的业务字段。
        :rtype: GetFormAnswerResponse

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
        """接口英文名：get_form_info

        该接口用于获取收集表信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetFormInfoBody]
        :returns: GetFormInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetFormInfoResponse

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
        """接口英文名：get_form_statistic

        该接口用于收集表的统计信息查询。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetFormStatisticBody]
        :returns: GetFormStatisticResponse 对象，保留微信返回的业务字段。
        :rtype: GetFormStatisticResponse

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
        """接口英文名：image_upload

        该接口用于上传文档图片。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ImageUploadBody]
        :returns: ImageUploadResponse 对象，保留微信返回的业务字段。
        :rtype: ImageUploadResponse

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
        """接口英文名：mod_doc_join_rule

        该接口用于修改文档加入规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModDocJoinRuleBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：mod_doc_member

        该接口用于修改文档成员与权限。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModDocMemberBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：mod_doc_safty_setting

        该接口用于修改文档安全设置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModDocSaftySettingBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97782
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/mod_doc_safty_setting",
            json=self._checked_body(ModDocSaftySettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def modify_form(self, **fields: Unpack[ModifyFormBody]) -> StatusResponse:
        """接口英文名：modify_form

        该接口用于编辑收集表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModifyFormBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97816
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/modify_form",
            json=self._checked_body(ModifyFormBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def rename_doc(self, **fields: Unpack[RenameDocBody]) -> StatusResponse:
        """接口英文名：rename_doc

        该接口用于重命名文档。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RenameDocBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
