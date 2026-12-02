# Generated from src/miniapp/api/face.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import JSON, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.face import (
    GetVerifyIdRequest,
    GetVerifyIdResponse,
    QueryVerifyInfoRequest,
    QueryVerifyInfoResponse,
)


class FaceAPI(MiniAppAPI):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_verify_id(
        self, out_seq_no: str, cert_info: JSON, open_id: str
    ) -> GetVerifyIdResponse:
        """接口英文名：getVerifyId

        该接口用于获取用户人脸核身会话唯一标识。

        :param out_seq_no: 业务方系统内部流水号，要求5-32个字符内，只能包含数字、大小写字母和_-字符，且在同一个appid下唯一。
        :type out_seq_no: str
        :param cert_info: 用户身份信息。

            - cert_type（str，证件类型，身份证填 IDENTITY_CARD）
            - cert_name（str，证件姓名）
            - cert_no（str，证件号码）

        :type cert_info: JSON
        :param open_id: 用户身份标识。
        :type open_id: str
        :returns: GetVerifyIdResponse 对象，包含 verify_id、expires_in。
        :rtype: GetVerifyIdResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/face/api_getverifyid.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/face/api_getverifyid.md
        """
        return await self._arequest(
            "POST",
            "/cityservice/face/identify/getverifyid",
            json=GetVerifyIdRequest(
                out_seq_no=out_seq_no, cert_info=cert_info, openid=open_id
            ).to_payload(),
            result_processor=response_parser(GetVerifyIdResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def query_verify_info(
        self, verify_id: str, out_seq_no: str, cert_hash: str, open_id: str
    ) -> QueryVerifyInfoResponse:
        """接口英文名：queryVerifyInfo

        该接口用于查询用户人脸核身真实验证结果。

        :param verify_id: getVerifyId 接口返回的人脸核身会话唯一标识。
        :type verify_id: str
        :param out_seq_no: 业务方系统外部流水号，必须和 getVerifyId 接口传入的一致。
        :type out_seq_no: str
        :param cert_hash: 根据 getVerifyId 中传入的证件信息生成的信息摘要，计算方式见注意事项。
        :type cert_hash: str
        :param open_id: 用户身份标识，必须和 getVerifyId 接口传入的一致。
        :type open_id: str
        :returns: QueryVerifyInfoResponse 对象中的 verify_ret 表示人脸核身验证结果。
        :rtype: QueryVerifyInfoResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/face/api_queryverifyinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/face/api_queryverifyinfo.md
        """
        return await self._arequest(
            "POST",
            "/cityservice/face/identify/queryverifyinfo",
            json=QueryVerifyInfoRequest(
                verify_id=verify_id,
                out_seq_no=out_seq_no,
                cert_hash=cert_hash,
                openid=open_id,
            ).to_payload(),
            result_processor=response_parser(QueryVerifyInfoResponse),
        )
