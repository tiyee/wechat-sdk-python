from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.user_info.basic_info import (
    CheckEncryptedDataRequest,
    CheckEncryptedDataResponse,
    GetPaidUnionidParams,
    GetPaidUnionidResponse,
    GetPluginOpenPIdRequest,
    GetPluginOpenPIdResponse,
)


class BasicInfoAPI(MiniAppAPI):
    @validate_request
    def checkencrypteddata(
        self, encrypted_msg_hash: str
    ) -> AccountResponse[CheckEncryptedDataResponse]:
        """接口英文名：checkEncryptedData

        该接口用于检查加密信息。

        :param encrypted_msg_hash: 加密数据的sha256，通过Hex（Base16）编码后的字符串。
        :type encrypted_msg_hash: str
        :returns: CheckEncryptedDataResponse 对象，包含 vaild、create_time。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CheckEncryptedDataResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/basic-info/api_checkencrypteddata.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/basic-info/api_checkencrypteddata.md
        """
        return self._encryptable_request(
            "POST",
            "/wxa/business/checkencryptedmsg",
            json=CheckEncryptedDataRequest(
                encrypted_msg_hash=encrypted_msg_hash
            ).to_payload(),
            result_processor=account_response_parser(CheckEncryptedDataResponse),
        )

    @validate_request
    def getpaidunionid(
        self,
        openid: str,
        *,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
    ) -> AccountResponse[GetPaidUnionidResponse]:
        """接口英文名：getPaidUnionid

        该接口用于支付后获取Unionid。

        :param openid: 支付用户唯一标识。
        :type openid: str
        :param transaction_id: 微信支付订单号。
        :type transaction_id: Optional[str]
        :param out_trade_no: 微信支付商户订单号，和商户号配合使用。
        :type out_trade_no: Optional[str]
        :returns: GetPaidUnionidResponse 对象中的 unionid 表示用户唯一标识，调用成功后返回。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPaidUnionidResponse]

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/basic-info/api_getpaidunionid.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/basic-info/api_getpaidunionid.md
        """
        return self._request(
            "GET",
            "/wxa/getpaidunionid",
            params=parse_query(
                GetPaidUnionidParams,
                {
                    "openid": openid,
                    "transaction_id": transaction_id,
                    "mch_id": self.client._require_credential("mch_id")
                    if out_trade_no is not None
                    else None,
                    "out_trade_no": out_trade_no,
                },
            ),
            result_processor=account_response_parser(GetPaidUnionidResponse),
        )

    @validate_request
    def getpluginopenpid(self, code: str) -> AccountResponse[GetPluginOpenPIdResponse]:
        """接口英文名：getPluginOpenPId

        该接口用于获取插件用户openpid。

        :param code: 通过 wx.pluginLogin 获得的插件用户标志凭证 code，有效时间为5分钟，一个 code 只能获取一次 openpid。
        :type code: str
        :returns: GetPluginOpenPIdResponse 对象中的 openpid 表示插件用户的唯一标识。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPluginOpenPIdResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/basic-info/api_getpluginopenpid.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/basic-info/api_getpluginopenpid.md
        """
        return self._encryptable_request(
            "POST",
            "/wxa/getpluginopenpid",
            json=GetPluginOpenPIdRequest(code=code).to_payload(),
            result_processor=account_response_parser(GetPluginOpenPIdResponse),
        )
