from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.b2b.store_assistant import (
    BatchCreateRetailRequest,
    BatchCreateRetailResponse,
    GetRetailInfoRequest,
    GetRetailInfoResponse,
    GetRetailOpenidListRequest,
    GetRetailOpenIDListResponse,
    RetailBusinessApplyRequest,
    StatusResponse,
)


class StoreAssistantAPI(MiniAppAPI):
    @validate_request
    def batchcreateretail(
        self, retail_info_list: List[JSON]
    ) -> AccountResponse[BatchCreateRetailResponse]:
        """接口英文名：batchcreateretail

        该接口用于预录入门店信息。

        :param retail_info_list: 门店信息列表。
            每个元素使用以下字段。

            - mobile_phone（str，手机号）
            - retail_name（str，门店名称）
            - retail_type（str，一级门店类型）
            - sub_retail_type（str，二级门店类型）
            - address_province（str，门店地址，省）
            - address_city（str，门店地址，市）
            - address_region（str，门店地址，区县）
            - address_street（str，门店地址，街道详细地址）
            - registration_number（str，营业执照注册号）
            - biz_name（str，企业名称）
            - corporation_name（str，法人姓名）
            - latitude（数值，纬度）
            - longitude（数值，经度）
            - business_type（列表，一级主营商品）
            - other_business_type（str，二级主营商品）

        :type retail_info_list: List[JSON]
        :returns: BatchCreateRetailResponse 对象，包含 num_success、num_failure、failure_record_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BatchCreateRetailResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/store_assistant/api_batchcreateretail.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/store_assistant/api_batchcreateretail.md
        """
        return self._request(
            "POST",
            "/wxa/business/batchcreateretail",
            json=BatchCreateRetailRequest(
                retail_info_list=retail_info_list
            ).to_payload(),
            result_processor=account_response_parser(BatchCreateRetailResponse),
        )

    @validate_request
    def getretailinfo(
        self,
        *,
        openid: Optional[str] = None,
        mobile_phone: Optional[str] = None,
    ) -> AccountResponse[GetRetailInfoResponse]:
        """接口英文名：getRetailInfo

        该接口用于门店信息查询。

        :param openid: 门店管理员/员工 openid。与手机号二选一，若都填写，优先使用 openid。
        :type openid: Optional[str]
        :param mobile_phone: 手机号。
        :type mobile_phone: Optional[str]
        :returns: GetRetailInfoResponse 对象，包含 mobile_phone、retail_type、sub_retail_type、retail_address 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetRetailInfoResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/store_assistant/api_getretailinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/store_assistant/api_getretailinfo.md
        """
        return self._request(
            "POST",
            "/wxa/business/getretailinfo",
            json=GetRetailInfoRequest(
                openid=openid, mobile_phone=mobile_phone
            ).to_payload(),
            result_processor=account_response_parser(GetRetailInfoResponse),
        )

    @validate_request
    def getretailopenidlist(
        self, limit: int, page_context: str
    ) -> AccountResponse[GetRetailOpenIDListResponse]:
        """接口英文名：getRetailOpenidList

        该接口用于全量授权门店查询。

        :param limit: 分页拉取最大返回结果数。
        :type limit: int
        :param page_context: 分页上下文。
        :type page_context: str
        :returns: GetRetailOpenIDListResponse 对象，包含 openid_list、page_context。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetRetailOpenIDListResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/store_assistant/api_getretailopenidlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/store_assistant/api_getretailopenidlist.md
        """
        return self._request(
            "POST",
            "/wxa/business/getretailopenidlist",
            json=GetRetailOpenidListRequest(
                limit=limit, page_context=page_context
            ).to_payload(),
            result_processor=account_response_parser(GetRetailOpenIDListResponse),
        )

    @validate_request
    def retailbusinessapply(
        self,
        goods_type_list: List[Any],
        goods_sale_list: List[Any],
        cover_num: str,
        service_list: List[Any],
        description: str,
        contact_name: str,
        contact_phone: str,
        contact_email: str,
    ) -> StatusResponse:
        """接口英文名：retailBusinessApply

        该接口用于开通流程。

        :param goods_type_list: 主营商品类型。
        :type goods_type_list: List[Any]
        :param goods_sale_list: 主要线下销售渠道。
        :type goods_sale_list: List[Any]
        :param cover_num: 门店覆盖数。
        :type cover_num: str
        :param service_list: 所需服务类型。
        :type service_list: List[Any]
        :param description: 小程序方案概述。
        :type description: str
        :param contact_name: 联系人姓名。
        :type contact_name: str
        :param contact_phone: 联系人手机号。
        :type contact_phone: str
        :param contact_email: 联系人邮箱。
        :type contact_email: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/store_assistant/api_retailbusinessapply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/store_assistant/api_retailbusinessapply.md
        """
        return self._request(
            "POST",
            "/wxa/business/retailbusinessapply",
            json=RetailBusinessApplyRequest(
                goods_type_list=goods_type_list,
                goods_sale_list=goods_sale_list,
                cover_num=cover_num,
                service_list=service_list,
                description=description,
                contact_name=contact_name,
                contact_phone=contact_phone,
                contact_email=contact_email,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
