from typing import List, Optional

from wechat_sdk.core.request import JSON, parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.livebroadcast.commodity_management import (
    AddGoodsRequest,
    AddGoodsResponse,
    DeleteGoodsInfoRequest,
    GetGoodsAuditInfoRequest,
    GetGoodsAuditInfoResponse,
    GetGoodsInfoParams,
    GetGoodsInfoResponse,
    ResetAuditRequest,
    ResubmitAuditRequest,
    ResubmitAuditResponse,
    StatusResponse,
    UpdateGoodsinfoRequest,
)


class CommodityManagementAPI(MiniAppAPI):
    @validate_request
    def addgoods(self, goodsInfo: JSON) -> AccountResponse[AddGoodsResponse]:
        """接口英文名：addGoods

        该接口用于添加并提审商品。

        :param goodsInfo: 商品信息。

            - coverImgUrl（str）
            - name（str，商品名称，最长14个汉字，1个汉字相当于2个字符）
            - priceType（数值）
            - price（数值，数字，最多保留两位小数，单位元）
            - price2（数值，数字，最多保留两位小数，单位元）
            - url（str）
            - thirdPartyAppid（str，当商品为第三方小程序的商品则填写为对应第三方小程序的appid，自身小程序商品则填空）

        :type goodsInfo: JSON
        :returns: AddGoodsResponse 对象，包含 goodsId、auditId。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddGoodsResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_addgoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_addgoods.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/add",
            json=AddGoodsRequest(goodsInfo=goodsInfo).to_payload(),
            result_processor=account_response_parser(AddGoodsResponse),
        )

    @validate_request
    def deletegoodsinfo(self, goodsId: int) -> StatusResponse:
        """接口英文名：deleteGoodsInfo

        该接口用于删除商品。

        :param goodsId: 商品ID。
        :type goodsId: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_deletegoodsinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_deletegoodsinfo.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/delete",
            json=DeleteGoodsInfoRequest(goodsId=goodsId).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getgoodsauditinfo(
        self, goods_ids: List[int]
    ) -> AccountResponse[GetGoodsAuditInfoResponse]:
        """接口英文名：getGoodsAuditInfo

        该接口用于获取商品的信息与审核状态。

        :param goods_ids: 商品ID。
        :type goods_ids: List[int]
        :returns: GetGoodsAuditInfoResponse 对象，包含 goods、total。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetGoodsAuditInfoResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_getgoodsauditinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_getgoodsauditinfo.md
        """
        return self._request(
            "POST",
            "/wxa/business/getgoodswarehouse",
            json=GetGoodsAuditInfoRequest(goods_ids=goods_ids).to_payload(),
            result_processor=account_response_parser(GetGoodsAuditInfoResponse),
        )

    @validate_request
    def getgoodsinfo(
        self,
        offset: int,
        status: int,
        *,
        limit: Optional[int] = 30,
    ) -> AccountResponse[GetGoodsInfoResponse]:
        """接口英文名：getGoodsInfo

        该接口用于获取商品列表。

        :param offset: 分页条数起点。
        :type offset: int
        :param status: 商品状态，0：未审核。1：审核中，2：审核通过，3：审核驳回。
        :type status: int
        :param limit: 分页大小，默认30，不超过100。
        :type limit: Optional[int]
        :returns: GetGoodsInfoResponse 对象，包含 goods、total。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetGoodsInfoResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_getgoodsinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_getgoodsinfo.md
        """
        return self._request(
            "GET",
            "/wxaapi/broadcast/goods/getapproved",
            params=parse_query(
                GetGoodsInfoParams, {"offset": offset, "limit": limit, "status": status}
            ),
            result_processor=account_response_parser(GetGoodsInfoResponse),
        )

    @validate_request
    def resetaudit(self, goodsId: int, auditId: int) -> StatusResponse:
        """接口英文名：resetAudit

        该接口用于撤回商品审核。

        :param goodsId: 商品ID。
        :type goodsId: int
        :param auditId: 审核单ID。
        :type auditId: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_resetaudit.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_resetaudit.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/resetaudit",
            json=ResetAuditRequest(goodsId=goodsId, auditId=auditId).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def resubmitaudit(self, goodsId: int) -> AccountResponse[ResubmitAuditResponse]:
        """接口英文名：resubmitAudit

        该接口用于重新提交商品审核。

        :param goodsId: 商品ID。
        :type goodsId: int
        :returns: ResubmitAuditResponse 对象中的 auditId 表示审核单ID。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ResubmitAuditResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_resubmitaudit.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_resubmitaudit.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/audit",
            json=ResubmitAuditRequest(goodsId=goodsId).to_payload(),
            result_processor=account_response_parser(ResubmitAuditResponse),
        )

    @validate_request
    def updategoodsinfo(self, goodsInfo: JSON) -> StatusResponse:
        """接口英文名：updateGoodsinfo

        该接口用于更新商品。

        :param goodsInfo: 商品信息。

            - coverImgUrl（str）
            - name（str，商品名称，最长14个汉字，1个汉字相当于2个字符）
            - priceType（数值）
            - price（数值，数字，最多保留两位小数，单位元）
            - price2（数值，数字，最多保留两位小数，单位元）
            - url（str）
            - thirdPartyAppid（str，当商品为第三方小程序的商品则填写为对应第三方小程序的appid，自身小程序商品则填空）
            - goodsId（数值，商品ID）

        :type goodsInfo: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_updategoodsinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_updategoodsinfo.md
        """
        return self._request(
            "POST",
            "/wxaapi/broadcast/goods/update",
            json=UpdateGoodsinfoRequest(goodsInfo=goodsInfo).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
