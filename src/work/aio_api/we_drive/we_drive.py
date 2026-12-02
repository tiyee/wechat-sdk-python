# Generated from src/work/api/we_drive/we_drive.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.we_drive.vip import VipAPI
from wechat_sdk.work.models.we_drive.we_drive import (
    FileAclAddBody,
    FileAclDelBody,
    FileCreateBody,
    FileCreateResponse,
    FileDeleteBody,
    FileDownloadBody,
    FileDownloadResponse,
    FileInfoBody,
    FileInfoResponse,
    FileListBody,
    FileListResponse,
    FileMoveBody,
    FileMoveResponse,
    FileRenameBody,
    FileRenameResponse,
    FileSecureSettingBody,
    FileSettingBody,
    FileShareBody,
    FileShareResponse,
    FileUploadBody,
    FileUploadFinishBody,
    FileUploadFinishResponse,
    FileUploadInitBody,
    FileUploadInitResponse,
    FileUploadPartBody,
    FileUploadResponse,
    GetFilePermissionBody,
    GetFilePermissionResponse,
    MngCapacityResponse,
    MngProInfoResponse,
    NewSpaceInfoBody,
    NewSpaceInfoResponse,
    SpaceAclAddBody,
    SpaceAclDelBody,
    SpaceCreateBody,
    SpaceCreateResponse,
    SpaceDismissBody,
    SpaceInfoBody,
    SpaceInfoResponse,
    SpaceRenameBody,
    SpaceSettingBody,
    SpaceShareBody,
    SpaceShareResponse,
)


class WeDriveAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.vip = VipAPI(client)

    async def file_acl_add(self, **fields: Unpack[FileAclAddBody]) -> StatusResponse:
        """接口英文名：file_acl_add

        该接口用于新增指定人。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileAclAddBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93039
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_acl_add",
            json=self._checked_body(FileAclAddBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def file_acl_del(self, **fields: Unpack[FileAclDelBody]) -> StatusResponse:
        """接口英文名：file_acl_del

        该接口用于删除指定人。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileAclDelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93040
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_acl_del",
            json=self._checked_body(FileAclDelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def file_create(self, **fields: Unpack[FileCreateBody]) -> FileCreateResponse:
        """接口英文名：file_create

        该接口用于新建文件/微文档。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileCreateBody]
        :returns: FileCreateResponse 对象，保留微信返回的业务字段。
        :rtype: FileCreateResponse

        https://developer.work.weixin.qq.com/document/path/93034
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_create",
            json=self._checked_body(FileCreateBody, fields),
            result_processor=response_parser(FileCreateResponse),
        )

    async def file_delete(self, **fields: Unpack[FileDeleteBody]) -> StatusResponse:
        """接口英文名：file_delete

        该接口用于删除文件。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileDeleteBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93037
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_delete",
            json=self._checked_body(FileDeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def file_download(
        self, **fields: Unpack[FileDownloadBody]
    ) -> FileDownloadResponse:
        """接口英文名：file_download

        该接口用于下载文件。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileDownloadBody]
        :returns: FileDownloadResponse 对象，保留微信返回的业务字段。
        :rtype: FileDownloadResponse

        https://developer.work.weixin.qq.com/document/path/93033
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_download",
            json=self._checked_body(
                FileDownloadBody, fields, any_of=("file_id", "selected_ticket")
            ),
            result_processor=self._downloads(
                response_parser(FileDownloadResponse), "download_url"
            ),
        )

    async def file_info(self, **fields: Unpack[FileInfoBody]) -> FileInfoResponse:
        """接口英文名：file_info

        该接口用于获取微盘文件信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileInfoBody]
        :returns: FileInfoResponse 对象，保留微信返回的业务字段。
        :rtype: FileInfoResponse

        https://developer.work.weixin.qq.com/document/path/93038
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_info",
            json=self._checked_body(FileInfoBody, fields),
            result_processor=response_parser(FileInfoResponse),
        )

    async def file_list(self, **fields: Unpack[FileListBody]) -> FileListResponse:
        """接口英文名：file_list

        该接口用于获取文件列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileListBody]
        :returns: FileListResponse 对象，保留微信返回的业务字段。
        :rtype: FileListResponse

        https://developer.work.weixin.qq.com/document/path/93031
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_list",
            json=self._checked_body(FileListBody, fields),
            result_processor=response_parser(FileListResponse),
        )

    async def file_move(self, **fields: Unpack[FileMoveBody]) -> FileMoveResponse:
        """接口英文名：file_move

        该接口用于移动文件。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileMoveBody]
        :returns: FileMoveResponse 对象，保留微信返回的业务字段。
        :rtype: FileMoveResponse

        https://developer.work.weixin.qq.com/document/path/93036
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_move",
            json=self._checked_body(FileMoveBody, fields),
            result_processor=response_parser(FileMoveResponse),
        )

    async def file_rename(self, **fields: Unpack[FileRenameBody]) -> FileRenameResponse:
        """接口英文名：file_rename

        该接口用于重命名文件。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileRenameBody]
        :returns: FileRenameResponse 对象，保留微信返回的业务字段。
        :rtype: FileRenameResponse

        https://developer.work.weixin.qq.com/document/path/93035
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_rename",
            json=self._checked_body(FileRenameBody, fields),
            result_processor=response_parser(FileRenameResponse),
        )

    async def file_secure_setting(
        self, **fields: Unpack[FileSecureSettingBody]
    ) -> StatusResponse:
        """接口英文名：file_secure_setting

        该接口用于修改文件安全设置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileSecureSettingBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97892
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_secure_setting",
            json=self._checked_body(FileSecureSettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def file_setting(self, **fields: Unpack[FileSettingBody]) -> StatusResponse:
        """接口英文名：file_setting

        该接口用于设置微盘文件的分享权限。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileSettingBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93041
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_setting",
            json=self._checked_body(FileSettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def file_share(self, **fields: Unpack[FileShareBody]) -> FileShareResponse:
        """接口英文名：file_share

        该接口用于获取分享链接。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileShareBody]
        :returns: FileShareResponse 对象，保留微信返回的业务字段。
        :rtype: FileShareResponse

        https://developer.work.weixin.qq.com/document/path/93042
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_share",
            json=self._checked_body(FileShareBody, fields),
            result_processor=response_parser(FileShareResponse),
        )

    async def file_upload(self, **fields: Unpack[FileUploadBody]) -> FileUploadResponse:
        """接口英文名：file_upload

        该接口用于上传文件。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FileUploadBody]
        :returns: FileUploadResponse 对象，保留微信返回的业务字段。
        :rtype: FileUploadResponse

        https://developer.work.weixin.qq.com/document/path/93032
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_upload",
            json=self._checked_body(
                FileUploadBody,
                fields,
                required=("space_id", "father_id")
                if fields.get("selected_ticket") is None
                else (),
            ),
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

        https://developer.work.weixin.qq.com/document/path/98004
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_upload_finish",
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

        https://developer.work.weixin.qq.com/document/path/98004
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_upload_init",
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

        https://developer.work.weixin.qq.com/document/path/98004
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_upload_part",
            json=self._checked_body(FileUploadPartBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_file_permission(
        self, **fields: Unpack[GetFilePermissionBody]
    ) -> GetFilePermissionResponse:
        """接口英文名：get_file_permission

        该接口用于获取文件权限信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetFilePermissionBody]
        :returns: GetFilePermissionResponse 对象，保留微信返回的业务字段。
        :rtype: GetFilePermissionResponse

        https://developer.work.weixin.qq.com/document/path/97891
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/get_file_permission",
            json=self._checked_body(GetFilePermissionBody, fields),
            result_processor=response_parser(GetFilePermissionResponse),
        )

    async def mng_capacity(self, **fields: JSONValue) -> MngCapacityResponse:
        """接口英文名：mng_capacity

        该接口用于获取盘容量信息。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: MngCapacityResponse 对象，保留微信返回的业务字段。
        :rtype: MngCapacityResponse

        https://developer.work.weixin.qq.com/document/path/95856
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/mng_capacity",
            json=fields,
            result_processor=response_parser(MngCapacityResponse),
        )

    async def mng_pro_info(self, **fields: JSONValue) -> MngProInfoResponse:
        """接口英文名：mng_pro_info

        该接口用于获取盘专业版信息。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: MngProInfoResponse 对象，保留微信返回的业务字段。
        :rtype: MngProInfoResponse

        https://developer.work.weixin.qq.com/document/path/95856
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/mng_pro_info",
            json=fields,
            result_processor=response_parser(MngProInfoResponse),
        )

    async def new_space_info(
        self, **fields: Unpack[NewSpaceInfoBody]
    ) -> NewSpaceInfoResponse:
        """接口英文名：new_space_info

        该接口用于获取空间信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[NewSpaceInfoBody]
        :returns: NewSpaceInfoResponse 对象，保留微信返回的业务字段。
        :rtype: NewSpaceInfoResponse

        https://developer.work.weixin.qq.com/document/path/97878
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/new_space_info",
            json=self._checked_body(NewSpaceInfoBody, fields),
            result_processor=response_parser(NewSpaceInfoResponse),
        )

    async def space_acl_add(self, **fields: Unpack[SpaceAclAddBody]) -> StatusResponse:
        """接口英文名：space_acl_add

        该接口用于添加成员/部门。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SpaceAclAddBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93027
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_acl_add",
            json=self._checked_body(SpaceAclAddBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def space_acl_del(self, **fields: Unpack[SpaceAclDelBody]) -> StatusResponse:
        """接口英文名：space_acl_del

        该接口用于移除成员/部门。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SpaceAclDelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93028
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_acl_del",
            json=self._checked_body(SpaceAclDelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def space_create(
        self, **fields: Unpack[SpaceCreateBody]
    ) -> SpaceCreateResponse:
        """接口英文名：space_create

        该接口用于新建空间。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SpaceCreateBody]
        :returns: SpaceCreateResponse 对象，保留微信返回的业务字段。
        :rtype: SpaceCreateResponse

        https://developer.work.weixin.qq.com/document/path/93023
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_create",
            json=self._checked_body(SpaceCreateBody, fields),
            result_processor=response_parser(SpaceCreateResponse),
        )

    async def space_dismiss(self, **fields: Unpack[SpaceDismissBody]) -> StatusResponse:
        """接口英文名：space_dismiss

        该接口用于解散空间。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SpaceDismissBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93025
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_dismiss",
            json=self._checked_body(SpaceDismissBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def space_info(self, **fields: Unpack[SpaceInfoBody]) -> SpaceInfoResponse:
        """接口英文名：space_info

        该接口用于获取空间信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SpaceInfoBody]
        :returns: SpaceInfoResponse 对象，保留微信返回的业务字段。
        :rtype: SpaceInfoResponse

        https://developer.work.weixin.qq.com/document/path/93026
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_info",
            json=self._checked_body(SpaceInfoBody, fields),
            result_processor=response_parser(SpaceInfoResponse),
        )

    async def space_rename(self, **fields: Unpack[SpaceRenameBody]) -> StatusResponse:
        """接口英文名：space_rename

        该接口用于重命名空间。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SpaceRenameBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93024
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_rename",
            json=self._checked_body(SpaceRenameBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def space_setting(self, **fields: Unpack[SpaceSettingBody]) -> StatusResponse:
        """接口英文名：space_setting

        该接口用于修改微盘空间权限。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SpaceSettingBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93029
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_setting",
            json=self._checked_body(SpaceSettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def space_share(self, **fields: Unpack[SpaceShareBody]) -> SpaceShareResponse:
        """接口英文名：space_share

        该接口用于获取邀请链接。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SpaceShareBody]
        :returns: SpaceShareResponse 对象，保留微信返回的业务字段。
        :rtype: SpaceShareResponse

        https://developer.work.weixin.qq.com/document/path/93030
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_share",
            json=self._checked_body(SpaceShareBody, fields),
            result_processor=response_parser(SpaceShareResponse),
        )


WedriveAPI = WeDriveAPI
