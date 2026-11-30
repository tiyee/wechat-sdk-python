from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models._freight import (
    AddFreightTemplateRequest,
    AddFreightTemplateResponse,
    GetFreightTemplateDetailRequest,
    GetFreightTemplateDetailResponse,
    GetFreightTemplateListRequest,
    GetFreightTemplateListResponse,
    UpdateFreightTemplateRequest,
    UpdateFreightTemplateResponse,
)


class FreightAPI(StoreAPI):
    @validate_request
    def addfreighttemplate(
        self, *, freight_template: JSON
    ) -> AccountResponse[AddFreightTemplateResponse]:
        """接口英文名：addfreighttemplate

        该接口用于增加运费模版。

        :param freight_template: 运费模板详细信息。

            - template_id（数值，模板id）
            - name（str，模板名称）
            - valuation_type（数值）
            - send_time（str）
            - address_info（对象，发货地址）
            - delivery_type（数值）
            - shipping_method（数值）
            - all_condition_free_detail（对象，条件包邮详情）
            - all_freight_calc_method（对象，具体计费方法，默认运费，指定地区运费等）
            - create_time（数值，创建时间戳）
            - update_time（数值，更新时间戳）
            - is_default（bool，是否默认模板）
            - not_send_area（对象，不发货区域）

        :type freight_template: JSON
        :returns: AddFreightTemplateResponse 对象中的 template_id 表示运费模板id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddFreightTemplateResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_addfreighttemplate.md
        https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_addfreighttemplate.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/addfreighttemplate",
            json=AddFreightTemplateRequest(
                freight_template=freight_template
            ).to_payload(),
            result_processor=account_response_parser(AddFreightTemplateResponse),
        )

    @validate_request
    def getfreighttemplatedetail(
        self, *, template_id: str
    ) -> AccountResponse[GetFreightTemplateDetailResponse]:
        """接口英文名：getfreighttemplatedetail

        该接口用于查询运费模版。

        :param template_id: 运费模板id。
        :type template_id: str
        :returns: GetFreightTemplateDetailResponse 对象中的 freight_template 表示运费模板详细信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFreightTemplateDetailResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_getfreighttemplatedetail.md
        https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_getfreighttemplatedetail.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/getfreighttemplatedetail",
            json=GetFreightTemplateDetailRequest(template_id=template_id).to_payload(),
            result_processor=account_response_parser(GetFreightTemplateDetailResponse),
        )

    @validate_request
    def getfreighttemplatelist(
        self, *, offset: int, limit: int
    ) -> AccountResponse[GetFreightTemplateListResponse]:
        """接口英文名：getfreighttemplatelist

        该接口用于获取运费模板列表。

        :param offset: 起始位置。
        :type offset: int
        :param limit: 获取个数。
        :type limit: int
        :returns: GetFreightTemplateListResponse 对象中的 template_id_list 表示运费模板id列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFreightTemplateListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_getfreighttemplatelist.md
        https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_getfreighttemplatelist.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/getfreighttemplatelist",
            json=GetFreightTemplateListRequest(offset=offset, limit=limit).to_payload(),
            result_processor=account_response_parser(GetFreightTemplateListResponse),
        )

    @validate_request
    def updatefreighttemplate(
        self, *, freight_template: JSON
    ) -> AccountResponse[UpdateFreightTemplateResponse]:
        """接口英文名：updatefreighttemplate

        该接口用于更新运费模版。

        :param freight_template: 运费模板详细信息。

            - template_id（str，模板id）
            - name（str，模板名称）
            - valuation_type（str）
            - send_time（str）
            - address_info（对象，发货地址）
            - delivery_type（str）
            - shipping_method（str）
            - all_condition_free_detail（对象，条件包邮详情）
            - all_freight_calc_method（对象，具体计费方法，默认运费，指定地区运费等）
            - create_time（数值，创建时间戳）
            - update_time（数值，更新时间戳）
            - is_default（bool，是否默认模板）
            - not_send_area（对象，不发货区域）

        :type freight_template: JSON
        :returns: UpdateFreightTemplateResponse 对象中的 template_id 表示运费模板id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UpdateFreightTemplateResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_updatefreighttemplate.md
        https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_updatefreighttemplate.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/updatefreighttemplate",
            json=UpdateFreightTemplateRequest(
                freight_template=freight_template
            ).to_payload(),
            result_processor=account_response_parser(UpdateFreightTemplateResponse),
        )
