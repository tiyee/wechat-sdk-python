# Generated from src/work/api/service/school.py by tools/generate_aio_api.py.
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.service.school import GetUserInfo3rdResponse


class SchoolAPI(WorkAPI):
    async def get_user_info_3rd(self, *, code: str) -> GetUserInfo3rdResponse:
        """接口英文名：getuserinfo3rd

        该接口用于获取家校访问用户身份。

        :type code: str
        :returns: GetUserInfo3rdResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserInfo3rdResponse

        https://developer.work.weixin.qq.com/document/path/95790
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/school/getuserinfo3rd",
            params={"code": code},
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetUserInfo3rdResponse),
        )

    getuserinfo3rd = get_user_info_3rd
