# Generated from src/store/api/_freight.py by tools/generate_aio_api.py.
"""微信小店运费接口."""

from ...core.request import JSON, validate_request
from ...core.responses import response_parser
from ..models._freight import (
    AddFreightTemplateRequest,
    AddFreightTemplateResponse,
    GetFreightTemplateDetailRequest,
    GetFreightTemplateDetailResponse,
    GetFreightTemplateListRequest,
    GetFreightTemplateListResponse,
    UpdateFreightTemplateRequest,
    UpdateFreightTemplateResponse,
)
from ._api import StoreAPI


class FreightAPI(StoreAPI):
    """微信小店运费接口."""

    @validate_request
    async def add_freight_template(
        self, *, freight_template: JSON
    ) -> AddFreightTemplateResponse:
        """接口英文名：addfreighttemplate.

        该接口用于增加运费模版。

        Args:
            freight_template (JSON): 运费模板详细信息。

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

        Returns:
            AddFreightTemplateResponse: template_id 表示运费模板id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_addfreighttemplate.md
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_addfreighttemplate.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/merchant/addfreighttemplate",
            json=AddFreightTemplateRequest(
                freight_template=freight_template
            ).to_payload(),
            result_processor=response_parser(AddFreightTemplateResponse),
        )

    @validate_request
    async def get_freight_template_detail(
        self, *, template_id: str
    ) -> GetFreightTemplateDetailResponse:
        """接口英文名：getfreighttemplatedetail.

        该接口用于查询运费模版。

        Args:
            template_id (str): 运费模板id。

        Returns:
            GetFreightTemplateDetailResponse: freight_template 表示运费模板详细信息。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_getfreighttemplatedetail.md
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_getfreighttemplatedetail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/merchant/getfreighttemplatedetail",
            json=GetFreightTemplateDetailRequest(template_id=template_id).to_payload(),
            result_processor=response_parser(GetFreightTemplateDetailResponse),
        )

    @validate_request
    async def get_freight_template_list(
        self, *, offset: int, limit: int
    ) -> GetFreightTemplateListResponse:
        """接口英文名：getfreighttemplatelist.

        该接口用于获取运费模板列表。

        Args:
            offset (int): 起始位置。
            limit (int): 获取个数。

        Returns:
            GetFreightTemplateListResponse: template_id_list 表示运费模板id列表。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_getfreighttemplatelist.md
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_getfreighttemplatelist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/merchant/getfreighttemplatelist",
            json=GetFreightTemplateListRequest(offset=offset, limit=limit).to_payload(),
            result_processor=response_parser(GetFreightTemplateListResponse),
        )

    @validate_request
    async def update_freight_template(
        self, *, freight_template: JSON
    ) -> UpdateFreightTemplateResponse:
        """接口英文名：updatefreighttemplate.

        该接口用于更新运费模版。

        Args:
            freight_template (JSON): 运费模板详细信息。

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

        Returns:
            UpdateFreightTemplateResponse: template_id 表示运费模板id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_updatefreighttemplate.md
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_updatefreighttemplate.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/merchant/updatefreighttemplate",
            json=UpdateFreightTemplateRequest(
                freight_template=freight_template
            ).to_payload(),
            result_processor=response_parser(UpdateFreightTemplateResponse),
        )
