from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.brand import (
    AddBrandLogicRequest,
    AddBrandLogicResponse,
    CancelauditbrandlogicRequest,
    DeletebrandlogicRequest,
    GetAllBrandsLogicRequest,
    GetAllBrandsLogicResponse,
    GetBrandListLogicRequest,
    GetBrandListLogicResponse,
    GetBrandLogicRequest,
    GetBrandLogicResponse,
    GetValidBrandListLogicRequest,
    GetValidBrandListLogicResponse,
    StatusResponse,
    UpdateBrandLogicRequest,
    UpdateBrandLogicResponse,
)


class BrandAPI(StoreAPI):
    @validate_request
    def addbrandlogic(self, *, brand: JSON) -> AccountResponse[AddBrandLogicResponse]:
        """接口英文名：addbrandlogic

        该接口用于新增品牌资质。

        :param brand: 品牌详情。

            - brand_id（数值，品牌库中的品牌编号）
            - ch_name（str，品牌商标中文名，从品牌库获取）
            - en_name（str，品牌商标英文名，从品牌库获取）
            - classification_no（str，商标分类号，取值范围 1-45）
            - trade_mark_symbol（数值，商标类型）
            - register_details（对象，注册信息）
            - application_details（对象，申请信息）
            - grant_type（数值，商标授权类型）
            - grant_details（对象，品牌信息）

        :type brand: JSON
        :returns: AddBrandLogicResponse 对象中的 audit_id 表示审核单 ID，提交审核成功后返回。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddBrandLogicResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/brand/api_addbrandlogic.md
        """
        return self._request(
            "POST",
            "/shop/ec/brand/add",
            json=AddBrandLogicRequest(brand=brand).to_payload(),
            result_processor=account_response_parser(AddBrandLogicResponse),
        )

    @validate_request
    def getallbrandslogic(
        self, *, page_size: int = 10, next_key: Optional[str] = None
    ) -> AccountResponse[GetAllBrandsLogicResponse]:
        """接口英文名：getallbrandslogic

        该接口用于获取品牌库列表。

        :param page_size: 每页数量，默认 10，不超过 50。
        :type page_size: int
        :param next_key: 由上次请求返回，记录翻页的上下文，传入时会从上次返回的结果往后翻一页，不传则默认获取第一页数据。
        :type next_key: Optional[str]
        :returns: GetAllBrandsLogicResponse 对象，包含 brands、next_key、continue_flag。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAllBrandsLogicResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getallbrandslogic.md
        """
        return self._request(
            "POST",
            "/shop/ec/brand/all",
            json=GetAllBrandsLogicRequest(
                page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=account_response_parser(GetAllBrandsLogicResponse),
        )

    @validate_request
    def cancelauditbrandlogic(self, *, brand_id: str, audit_id: str) -> StatusResponse:
        """接口英文名：cancelauditbrandlogic

        该接口用于撤回品牌资质审核。

        :param brand_id: 品牌库中的品牌编号。
        :type brand_id: str
        :param audit_id: 要撤销的审核单 ID，提交审核成功后返回。
        :type audit_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/brand/api_cancelauditbrandlogic.md
        """
        return self._request(
            "POST",
            "/shop/ec/brand/audit/cancel",
            json=CancelauditbrandlogicRequest(
                brand_id=brand_id, audit_id=audit_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def deletebrandlogic(self, *, brand_id: str) -> StatusResponse:
        """接口英文名：deletebrandlogic

        该接口用于删除品牌资质。

        :param brand_id: 品牌库中的品牌编号。
        :type brand_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/brand/api_deletebrandlogic.md
        """
        return self._request(
            "POST",
            "/channels/ec/brand/delete",
            json=DeletebrandlogicRequest(brand_id=brand_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getbrandlogic(self, *, brand_id: str) -> AccountResponse[GetBrandLogicResponse]:
        """接口英文名：getbrandlogic

        该接口用于获取品牌资质申请详情。

        :param brand_id: 品牌库中的品牌编号。
        :type brand_id: str
        :returns: GetBrandLogicResponse 对象中的 brand 表示品牌资质详情。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBrandLogicResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getbrandlogic.md
        """
        return self._request(
            "POST",
            "/channels/ec/brand/get",
            json=GetBrandLogicRequest(brand_id=brand_id).to_payload(),
            result_processor=account_response_parser(GetBrandLogicResponse),
        )

    @validate_request
    def getbrandlistlogic(
        self,
        *,
        page_size: int = 10,
        status: Optional[int] = 0,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetBrandListLogicResponse]:
        """接口英文名：getbrandlistlogic

        该接口用于获取品牌资质申请列表。

        :param page_size: 每页数量，默认 10，不超过 50。
        :type page_size: int
        :param status: 品牌资质申请单状态筛选，不传或传 0 时返回全部。
        :type status: Optional[int]
        :param next_key: 翻页游标，首次请求传空，后续传上一次返回的 next_key，当 next_key 返回空时表示已到最后一页。
        :type next_key: Optional[str]
        :returns: GetBrandListLogicResponse 对象，包含 brands、total_num、next_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBrandListLogicResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getbrandlistlogic.md
        """
        return self._request(
            "POST",
            "/channels/ec/brand/list/get",
            json=GetBrandListLogicRequest(
                page_size=page_size, status=status, next_key=next_key
            ).to_payload(),
            result_processor=account_response_parser(GetBrandListLogicResponse),
        )

    @validate_request
    def updatebrandlogic(
        self, *, brand: JSON
    ) -> AccountResponse[UpdateBrandLogicResponse]:
        """接口英文名：updatebrandlogic

        该接口用于更新品牌资质。

        :param brand: 品牌详情。

            - brand_id（数值，品牌库中的品牌编号）
            - ch_name（str，品牌商标中文名，从品牌库获取）
            - en_name（str，品牌商标英文名，从品牌库获取）
            - classification_no（str，商标分类号，取值范围 1-45）
            - trade_mark_symbol（数值，商标类型）
            - register_details（对象，注册信息）
            - application_details（对象，申请信息）
            - grant_type（数值，商标授权类型）
            - grant_details（对象，品牌信息）

        :type brand: JSON
        :returns: UpdateBrandLogicResponse 对象中的 audit_id 表示审核单 ID，提交审核成功后返回。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UpdateBrandLogicResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/brand/api_updatebrandlogic.md
        """
        return self._request(
            "POST",
            "/channels/ec/brand/update",
            json=UpdateBrandLogicRequest(brand=brand).to_payload(),
            result_processor=account_response_parser(UpdateBrandLogicResponse),
        )

    @validate_request
    def getvalidbrandlistlogic(
        self, *, page_size: int = 10, next_key: Optional[str] = None
    ) -> AccountResponse[GetValidBrandListLogicResponse]:
        """接口英文名：getvalidbrandlistlogic

        该接口用于获取生效中的品牌资质列表。

        :param page_size: 每页数量，默认 10，不超过 50。
        :type page_size: int
        :param next_key: 翻页游标，由上次请求返回，传入时从上次返回的结果往后翻一页，不传则默认获取第一页。
        :type next_key: Optional[str]
        :returns: GetValidBrandListLogicResponse 对象，包含 brands、total_num、next_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetValidBrandListLogicResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getvalidbrandlistlogic.md
        """
        return self._request(
            "POST",
            "/channels/ec/brand/valid/list/get",
            json=GetValidBrandListLogicRequest(
                page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=account_response_parser(GetValidBrandListLogicResponse),
        )
