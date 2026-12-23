# Generated from src/store/api/shop/funds/bank.py by tools/generate_aio_api.py.
"""微信小店资金管理银行接口."""

from typing import Optional

from .....core.request import validate_request
from .....core.responses import response_parser
from ....models.shop.funds.bank import (
    EcGetBankByNumRequest,
    EcGetBankByNumResponse,
    EcGetBankListRequest,
    EcGetBankListResponse,
    EcGetCityRequest,
    EcGetCityResponse,
    EcGetProvinceResponse,
    EcGetSubBranchRequest,
    EcGetSubBranchResponse,
)
from ..._api import StoreAPI


class BankAPI(StoreAPI):
    """微信小店资金管理银行接口."""

    @validate_request
    async def ec_get_bank_by_num(
        self, *, account_number: str
    ) -> EcGetBankByNumResponse:
        """接口英文名：ecgetbankbynum.

        该接口用于根据卡号查银行信息。

        Args:
            account_number (str): 银行卡号。

        Returns:
            EcGetBankByNumResponse: 包含 data、total_count。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetbankbynum.md
        """
        return await self._arequest(
            "POST",
            "/shop/funds/getbankbynum",
            json=EcGetBankByNumRequest(account_number=account_number).to_payload(),
            result_processor=response_parser(EcGetBankByNumResponse),
        )

    @validate_request
    async def ec_get_bank_list(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        key_words: Optional[str] = None,
        bank_type: Optional[int] = 2,
    ) -> EcGetBankListResponse:
        """接口英文名：ecgetbanklist.

        该接口用于搜索银行列表。

        Args:
            offset (Optional[int]): 偏移量。
            limit (Optional[int]): 每页数据大小。
            key_words (Optional[str]): 银行关键字。
            bank_type (Optional[int]): 银行类型(1:对私银行,2:对公银行; 默认对公)。

        Returns:
            EcGetBankListResponse: 业务结果位于 data，其中的字段有 bank_code、bank_id、bank_name。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetbanklist.md
        """
        return await self._arequest(
            "POST",
            "/shop/funds/getbanklist",
            json=EcGetBankListRequest(
                offset=offset, limit=limit, key_words=key_words, bank_type=bank_type
            ).to_payload(),
            result_processor=response_parser(EcGetBankListResponse),
        )

    @validate_request
    async def ec_get_city(self, *, province_code: int) -> EcGetCityResponse:
        """接口英文名：ecgetcity.

        该接口用于查询城市列表。

        Args:
            province_code (int): 省份编码。

        Returns:
            EcGetCityResponse: 包含 data、total_count。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetcity.md
        """
        return await self._arequest(
            "POST",
            "/shop/funds/getcity",
            json=EcGetCityRequest(province_code=province_code).to_payload(),
            result_processor=response_parser(EcGetCityResponse),
        )

    @validate_request
    async def ec_get_province(self) -> EcGetProvinceResponse:
        """接口英文名：ecgetprovince.

        该接口用于查询大陆银行省份列表。

        Returns:
            EcGetProvinceResponse: 包含 data、total_count。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetprovince.md
        """
        return await self._arequest(
            "POST",
            "/shop/funds/getprovince",
            result_processor=response_parser(EcGetProvinceResponse),
        )

    @validate_request
    async def ec_get_sub_branch(
        self,
        *,
        bank_code: str,
        city_code: int,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> EcGetSubBranchResponse:
        """接口英文名：ecgetsubbranch.

        该接口用于查询支行列表。

        Args:
            bank_code (str): 银行编码,通过查询银行信息或者搜索银行信息获取。
            city_code (int): 城市编号,通过查询城市列表获取。
            offset (Optional[int]): 偏移量。
            limit (Optional[int]): 限制个数。

        Returns:
            EcGetSubBranchResponse: 包含 data、total_count、count、account_bank_code 等字段。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetsubbranch.md
        """
        return await self._arequest(
            "POST",
            "/shop/funds/getsubbranch",
            json=EcGetSubBranchRequest(
                bank_code=bank_code, city_code=city_code, offset=offset, limit=limit
            ).to_payload(),
            result_processor=response_parser(EcGetSubBranchResponse),
        )
