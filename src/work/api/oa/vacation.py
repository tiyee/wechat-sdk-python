from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.oa.vacation import (
    GetcorpconfResponse,
    GetuservacationquotaBody,
    GetuservacationquotaResponse,
    SetoneuserquotaBody,
)


class VacationAPI(WorkAPI):
    def getcorpconf(self) -> GetcorpconfResponse:
        """接口英文名：getcorpconf

        该接口用于获取企业假期管理配置。

        :returns: GetcorpconfResponse 对象，保留微信返回的业务字段。
        :rtype: GetcorpconfResponse

        https://developer.work.weixin.qq.com/document/path/93375
        """
        return self._request(
            "GET",
            "/cgi-bin/oa/vacation/getcorpconf",
            result_processor=response_parser(GetcorpconfResponse),
        )

    def getuservacationquota(
        self, **fields: Unpack[GetuservacationquotaBody]
    ) -> GetuservacationquotaResponse:
        """接口英文名：getuservacationquota

        该接口用于获取成员假期余额。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetuservacationquotaBody]
        :returns: GetuservacationquotaResponse 对象，保留微信返回的业务字段。
        :rtype: GetuservacationquotaResponse

        https://developer.work.weixin.qq.com/document/path/93376
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/vacation/getuservacationquota",
            json=self._checked_body(GetuservacationquotaBody, fields),
            result_processor=response_parser(GetuservacationquotaResponse),
        )

    def setoneuserquota(self, **fields: Unpack[SetoneuserquotaBody]) -> StatusResponse:
        """接口英文名：setoneuserquota

        该接口用于修改成员假期余额。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[SetoneuserquotaBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93377
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/vacation/setoneuserquota",
            json=self._checked_body(SetoneuserquotaBody, fields),
            result_processor=response_parser(StatusResponse),
        )
