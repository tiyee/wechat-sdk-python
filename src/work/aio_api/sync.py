# Generated from src/work/api/sync.py by tools/generate_aio_api.py.
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ..models.query import AccessTokenParams
from . import WorkAPI


class SyncAPI(WorkAPI):
    async def contact_sync_success(self, *, access_token: str) -> StatusResponse:
        """接口英文名：contact_sync_success

        该接口用于设置通讯录同步完成。

        :param access_token: 查询新企业注册状态返回的 contact_sync.access_token。
        :type access_token: str
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90584
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/sync/contact_sync_success",
            allow_retry=False,
            credential=None,
            params=AccessTokenParams(access_token=access_token).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
