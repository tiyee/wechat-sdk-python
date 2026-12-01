from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.service.school import Getuserinfo3rdResponse


class SchoolAPI(WorkAPI):
    def get_user_info_3rd(self, *, code: str) -> Getuserinfo3rdResponse:
        """接口英文名：getuserinfo3rd

        该接口用于获取家校访问用户身份。

        :type code: str
        :returns: Getuserinfo3rdResponse 对象，保留微信返回的业务字段。
        :rtype: Getuserinfo3rdResponse

        https://developer.work.weixin.qq.com/document/path/95790
        """
        return self._request(
            "GET",
            "/cgi-bin/service/school/getuserinfo3rd",
            params={"code": code},
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(Getuserinfo3rdResponse),
        )

    getuserinfo3rd = get_user_info_3rd
