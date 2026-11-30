from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.face import (
    GetVerifyIdRequest,
    GetVerifyIdResponse,
    QueryVerifyInfoRequest,
    QueryVerifyInfoResponse,
)


class FaceAPI(MiniAppAPI):
    @validate_request
    def getverifyid(
        self, out_seq_no: str, cert_info: JSON, openid: str
    ) -> AccountResponse[GetVerifyIdResponse]:
        """接口英文名：getVerifyId

        该接口用于获取用户人脸核身会话唯一标识。

        :param out_seq_no: 业务方系统内部流水号，要求5-32个字符内，只能包含数字、大小写字母和_-字符，且在同一个appid下唯一。
        :type out_seq_no: str
        :param cert_info: 用户身份信息。

            - cert_type（str，证件类型，身份证填 IDENTITY_CARD）
            - cert_name（str，证件姓名）
            - cert_no（str，证件号码）

        :type cert_info: JSON
        :param openid: 用户身份标识。
        :type openid: str
        :returns: GetVerifyIdResponse 对象，包含 verify_id、expires_in。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetVerifyIdResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/face/api_getverifyid.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/face/api_getverifyid.md
        """
        return self._request(
            "POST",
            "/cityservice/face/identify/getverifyid",
            json=GetVerifyIdRequest(
                out_seq_no=out_seq_no, cert_info=cert_info, openid=openid
            ).to_payload(),
            result_processor=account_response_parser(GetVerifyIdResponse),
        )

    @validate_request
    def queryverifyinfo(
        self, verify_id: str, out_seq_no: str, cert_hash: str, openid: str
    ) -> AccountResponse[QueryVerifyInfoResponse]:
        """接口英文名：queryVerifyInfo

        该接口用于查询用户人脸核身真实验证结果。

        :param verify_id: getVerifyId 接口返回的人脸核身会话唯一标识。
        :type verify_id: str
        :param out_seq_no: 业务方系统外部流水号，必须和 getVerifyId 接口传入的一致。
        :type out_seq_no: str
        :param cert_hash: 根据 getVerifyId 中传入的证件信息生成的信息摘要，计算方式见注意事项。
        :type cert_hash: str
        :param openid: 用户身份标识，必须和 getVerifyId 接口传入的一致。
        :type openid: str
        :returns: QueryVerifyInfoResponse 对象中的 verify_ret 表示人脸核身验证结果。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryVerifyInfoResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/face/api_queryverifyinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/face/api_queryverifyinfo.md
        """
        return self._request(
            "POST",
            "/cityservice/face/identify/queryverifyinfo",
            json=QueryVerifyInfoRequest(
                verify_id=verify_id,
                out_seq_no=out_seq_no,
                cert_hash=cert_hash,
                openid=openid,
            ).to_payload(),
            result_processor=account_response_parser(QueryVerifyInfoResponse),
        )
