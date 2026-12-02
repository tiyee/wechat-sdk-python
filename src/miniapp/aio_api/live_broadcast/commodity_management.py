# Generated from src/miniapp/api/live_broadcast/commodity_management.py by tools/generate_aio_api.py.
from typing import List, Optional

from wechat_sdk.core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.live_broadcast.commodity_management import (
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
    UpdateGoodsInfoRequest,
)


class CommodityManagementAPI(MiniAppAPI):
    @renamed_keywords(goodsInfo="goods_info")
    @validate_request
    async def add_goods(self, goods_info: JSON) -> AddGoodsResponse:
        """接口英文名：addGoods

        该接口用于添加并提审商品。

        :param goods_info: 商品信息。

            - coverImgUrl（str）
            - name（str，商品名称，最长14个汉字，1个汉字相当于2个字符）
            - priceType（数值）
            - price（数值，数字，最多保留两位小数，单位元）
            - price2（数值，数字，最多保留两位小数，单位元）
            - url（str）
            - thirdPartyAppid（str，当商品为第三方小程序的商品则填写为对应第三方小程序的appid，自身小程序商品则填空）

        :type goods_info: JSON
        :returns: AddGoodsResponse 对象，包含 goods_id、audit_id。
        :rtype: AddGoodsResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_addgoods.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_addgoods.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/add",
            json=AddGoodsRequest(goodsInfo=goods_info).to_payload(),
            result_processor=response_parser(AddGoodsResponse),
        )

    @renamed_keywords(goodsId="goods_id")
    @validate_request
    async def delete_goods_info(self, goods_id: int) -> StatusResponse:
        """接口英文名：deleteGoodsInfo

        该接口用于删除商品。

        :param goods_id: 商品ID。
        :type goods_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_deletegoodsinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_deletegoodsinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/delete",
            json=DeleteGoodsInfoRequest(goodsId=goods_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_goods_audit_info(
        self, goods_ids: List[int]
    ) -> GetGoodsAuditInfoResponse:
        """接口英文名：getGoodsAuditInfo

        该接口用于获取商品的信息与审核状态。

        :param goods_ids: 商品ID。
        :type goods_ids: List[int]
        :returns: GetGoodsAuditInfoResponse 对象，包含 goods、total。
        :rtype: GetGoodsAuditInfoResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_getgoodsauditinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_getgoodsauditinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/getgoodswarehouse",
            json=GetGoodsAuditInfoRequest(goods_ids=goods_ids).to_payload(),
            result_processor=response_parser(GetGoodsAuditInfoResponse),
        )

    @validate_request
    async def get_goods_info(
        self,
        offset: int,
        status: int,
        *,
        limit: Optional[int] = 30,
    ) -> GetGoodsInfoResponse:
        """接口英文名：getGoodsInfo

        该接口用于获取商品列表。

        :param offset: 分页条数起点。
        :type offset: int
        :param status: 商品状态，0：未审核。1：审核中，2：审核通过，3：审核驳回。
        :type status: int
        :param limit: 分页大小，默认30，不超过100。
        :type limit: Optional[int]
        :returns: GetGoodsInfoResponse 对象，包含 goods、total。
        :rtype: GetGoodsInfoResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_getgoodsinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_getgoodsinfo.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/broadcast/goods/getapproved",
            params=parse_query(
                GetGoodsInfoParams, {"offset": offset, "limit": limit, "status": status}
            ),
            result_processor=response_parser(GetGoodsInfoResponse),
        )

    @renamed_keywords(goodsId="goods_id", auditId="audit_id")
    @validate_request
    async def reset_audit(self, goods_id: int, audit_id: int) -> StatusResponse:
        """接口英文名：resetAudit

        该接口用于撤回商品审核。

        :param goods_id: 商品ID。
        :type goods_id: int
        :param audit_id: 审核单ID。
        :type audit_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_resetaudit.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_resetaudit.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/resetaudit",
            json=ResetAuditRequest(goodsId=goods_id, auditId=audit_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(goodsId="goods_id")
    @validate_request
    async def resubmit_audit(self, goods_id: int) -> ResubmitAuditResponse:
        """接口英文名：resubmitAudit

        该接口用于重新提交商品审核。

        :param goods_id: 商品ID。
        :type goods_id: int
        :returns: ResubmitAuditResponse 对象中的 audit_id 表示审核单ID。
        :rtype: ResubmitAuditResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_resubmitaudit.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_resubmitaudit.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/audit",
            json=ResubmitAuditRequest(goodsId=goods_id).to_payload(),
            result_processor=response_parser(ResubmitAuditResponse),
        )

    @renamed_keywords(goodsInfo="goods_info")
    @validate_request
    async def update_goods_info(self, goods_info: JSON) -> StatusResponse:
        """接口英文名：updateGoodsinfo

        该接口用于更新商品。

        :param goods_info: 商品信息。

            - coverImgUrl（str）
            - name（str，商品名称，最长14个汉字，1个汉字相当于2个字符）
            - priceType（数值）
            - price（数值，数字，最多保留两位小数，单位元）
            - price2（数值，数字，最多保留两位小数，单位元）
            - url（str）
            - thirdPartyAppid（str，当商品为第三方小程序的商品则填写为对应第三方小程序的appid，自身小程序商品则填空）
            - goodsId（数值，商品ID）

        :type goods_info: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_updategoodsinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/commodity-management/api_updategoodsinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/goods/update",
            json=UpdateGoodsInfoRequest(goodsInfo=goods_info).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
