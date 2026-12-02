# Generated from src/work/api/meeting/webinar/enroll.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.webinar.enroll import (
    ApproveBody,
    ApproveResponse,
    DeleteBody,
    DeleteResponse,
    GetConfigBody,
    GetConfigResponse,
    ImportBody,
    ImportResponse,
    ListBody,
    ListResponse,
    QueryByTmpOpenIdBody,
    QueryByTmpOpenIdResponse,
    SetConfigBody,
    SetConfigResponse,
)


class EnrollAPI(WorkAPI):
    async def approve(self, **fields: Unpack[ApproveBody]) -> ApproveResponse:
        """接口英文名：approve

        该接口用于审批网络研讨会报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ApproveBody]
        :returns: ApproveResponse 对象，保留微信返回的业务字段。
        :rtype: ApproveResponse

        https://developer.work.weixin.qq.com/document/path/98877
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/approve",
            json=self._checked_body(ApproveBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ApproveResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> DeleteResponse:
        """接口英文名：delete

        该接口用于删除网络研讨会报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteBody]
        :returns: DeleteResponse 对象，保留微信返回的业务字段。
        :rtype: DeleteResponse

        https://developer.work.weixin.qq.com/document/path/98881
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/delete",
            json=self._checked_body(DeleteBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(DeleteResponse),
        )

    async def get_config(self, **fields: Unpack[GetConfigBody]) -> GetConfigResponse:
        """接口英文名：get_config

        该接口用于获取网络研讨会报名配置。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetConfigBody]
        :returns: GetConfigResponse 对象，保留微信返回的业务字段。
        :rtype: GetConfigResponse

        https://developer.work.weixin.qq.com/document/path/98874
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/get_config",
            json=self._checked_body(GetConfigBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetConfigResponse),
        )

    async def import_(self, **fields: Unpack[ImportBody]) -> ImportResponse:
        """接口英文名：import

        该接口用于导入网络研讨会报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ImportBody]
        :returns: ImportResponse 对象，保留微信返回的业务字段。
        :rtype: ImportResponse

        https://developer.work.weixin.qq.com/document/path/98880
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/import",
            json=self._checked_body(ImportBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ImportResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取网络研讨会报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/98876
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/list",
            json=self._checked_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    async def query_by_tmp_open_id(
        self, **fields: Unpack[QueryByTmpOpenIdBody]
    ) -> QueryByTmpOpenIdResponse:
        """接口英文名：query_by_tmp_openid

        该接口用于获取网络研讨会成员报名 ID。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[QueryByTmpOpenIdBody]
        :returns: QueryByTmpOpenIdResponse 对象，保留微信返回的业务字段。
        :rtype: QueryByTmpOpenIdResponse

        https://developer.work.weixin.qq.com/document/path/98873
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/query_by_tmp_openid",
            json=self._checked_body(QueryByTmpOpenIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(QueryByTmpOpenIdResponse),
        )

    async def set_config(self, **fields: Unpack[SetConfigBody]) -> SetConfigResponse:
        """接口英文名：set_config

        该接口用于修改网络研讨会报名配置。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetConfigBody]
        :returns: SetConfigResponse 对象，保留微信返回的业务字段。
        :rtype: SetConfigResponse

        https://developer.work.weixin.qq.com/document/path/98875
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/set_config",
            json=self._checked_body(SetConfigBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(SetConfigResponse),
        )

    query_by_tmp_openid = query_by_tmp_open_id
