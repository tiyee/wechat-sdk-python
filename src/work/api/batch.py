from typing_extensions import Unpack

from wechat_sdk.core.request import renamed_keywords
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.batch import (
    GetresultResponse,
    InviteBody,
    InviteResponse,
    OpenuseridToUseridBody,
    OpenuseridToUseridResponse,
    ReplacepartyBody,
    ReplacepartyResponse,
    ReplaceuserBody,
    ReplaceuserResponse,
    SyncuserBody,
    SyncuserResponse,
    UseridToOpenuseridBody,
    UseridToOpenuseridResponse,
)


class BatchAPI(WorkAPI):
    @renamed_keywords(jobid="job_id")
    def get_result(self, *, job_id: str) -> GetresultResponse:
        """接口英文名：getresult

        该接口用于获取异步任务结果。

        :type job_id: str
        :returns: GetresultResponse 对象，保留微信返回的业务字段。
        :rtype: GetresultResponse

        https://developer.work.weixin.qq.com/document/path/90983
        """
        return self._request(
            "GET",
            "/cgi-bin/batch/getresult",
            params={"jobid": job_id},
            result_processor=response_parser(GetresultResponse),
        )

    def invite(self, **fields: Unpack[InviteBody]) -> InviteResponse:
        """接口英文名：invite

        该接口用于邀请成员。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[InviteBody]
        :returns: InviteResponse 对象，保留微信返回的业务字段。
        :rtype: InviteResponse

        https://developer.work.weixin.qq.com/document/path/90975
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/invite",
            json=wire_body(InviteBody, fields),
            result_processor=response_parser(InviteResponse),
        )

    def open_user_id_to_user_id(
        self, **fields: Unpack[OpenuseridToUseridBody]
    ) -> OpenuseridToUseridResponse:
        """接口英文名：openuserid_to_userid

        该接口用于将服务商或机器人的密文成员 ID 转为企业 userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[OpenuseridToUseridBody]
        代开发应用、第三方应用暂不支持此接口。

        :returns: OpenuseridToUseridResponse 对象，保留微信返回的业务字段。
        :rtype: OpenuseridToUseridResponse

        https://developer.work.weixin.qq.com/document/path/95884
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/openuserid_to_userid",
            json=self._checked_body(OpenuseridToUseridBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(OpenuseridToUseridResponse),
        )

    def replace_party(self, **fields: Unpack[ReplacepartyBody]) -> ReplacepartyResponse:
        """接口英文名：replaceparty

        该接口用于全量覆盖部门。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ReplacepartyBody]
        :returns: ReplacepartyResponse 对象，保留微信返回的业务字段。
        :rtype: ReplacepartyResponse

        https://developer.work.weixin.qq.com/document/path/90982
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/replaceparty",
            json=self._checked_body(ReplacepartyBody, fields),
            result_processor=response_parser(ReplacepartyResponse),
        )

    def replace_user(self, **fields: Unpack[ReplaceuserBody]) -> ReplaceuserResponse:
        """接口英文名：replaceuser

        该接口用于全量覆盖成员。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ReplaceuserBody]
        :returns: ReplaceuserResponse 对象，保留微信返回的业务字段。
        :rtype: ReplaceuserResponse

        https://developer.work.weixin.qq.com/document/path/90981
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/replaceuser",
            json=self._checked_body(ReplaceuserBody, fields),
            result_processor=response_parser(ReplaceuserResponse),
        )

    def sync_user(self, **fields: Unpack[SyncuserBody]) -> SyncuserResponse:
        """接口英文名：syncuser

        该接口用于增量更新成员。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SyncuserBody]
        :returns: SyncuserResponse 对象，保留微信返回的业务字段。
        :rtype: SyncuserResponse

        https://developer.work.weixin.qq.com/document/path/90980
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/syncuser",
            json=self._checked_body(SyncuserBody, fields),
            result_processor=response_parser(SyncuserResponse),
        )

    def user_id_to_open_user_id(
        self, **fields: Unpack[UseridToOpenuseridBody]
    ) -> UseridToOpenuseridResponse:
        """接口英文名：userid_to_openuserid

        该接口用于将企业 userid 转为服务商的 open_userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UseridToOpenuseridBody]
        自建应用暂不支持此接口。

        :returns: UseridToOpenuseridResponse 对象，保留微信返回的业务字段。
        :rtype: UseridToOpenuseridResponse

        https://developer.work.weixin.qq.com/document/path/96516
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/userid_to_openuserid",
            json=self._checked_body(UseridToOpenuseridBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(UseridToOpenuseridResponse),
        )

    getresult = get_result
    openuserid_to_userid = open_user_id_to_user_id
    replaceparty = replace_party
    replaceuser = replace_user
    syncuser = sync_user
    userid_to_openuserid = user_id_to_open_user_id
