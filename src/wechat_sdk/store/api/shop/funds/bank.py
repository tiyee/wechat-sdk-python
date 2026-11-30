from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.funds.bank import (
    EcgetbankbynumRequest,
    EcgetbankbynumResponse,
    EcGetBankListRequest,
    EcGetBankListResponse,
    EcGetCityRequest,
    EcGetCityResponse,
    EcGetProvinceResponse,
    EcGetSubBranchRequest,
    EcGetSubBranchResponse,
)


class BankAPI(StoreAPI):
    @validate_request
    def ecgetbankbynum(
        self, *, account_number: str
    ) -> AccountResponse[EcgetbankbynumResponse]:
        """接口英文名：ecgetbankbynum

        该接口用于根据卡号查银行信息。

        :param account_number: 银行卡号。
        :type account_number: str
        :returns: EcgetbankbynumResponse 对象，包含 data、total_count。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EcgetbankbynumResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetbankbynum.md
        """
        return self._request(
            "POST",
            "/shop/funds/getbankbynum",
            json=EcgetbankbynumRequest(account_number=account_number).to_payload(),
            result_processor=account_response_parser(EcgetbankbynumResponse),
        )

    @validate_request
    def ecgetbanklist(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        key_words: Optional[str] = None,
        bank_type: Optional[int] = 2,
    ) -> AccountResponse[EcGetBankListResponse]:
        """接口英文名：ecgetbanklist

        该接口用于搜索银行列表。

        :param offset: 偏移量。
        :type offset: Optional[int]
        :param limit: 每页数据大小。
        :type limit: Optional[int]
        :param key_words: 银行关键字。
        :type key_words: Optional[str]
        :param bank_type: 银行类型(1:对私银行,2:对公银行; 默认对公)。
        :type bank_type: Optional[int]
        :returns: EcGetBankListResponse 对象，业务结果位于 data，其中的字段有 bank_code、bank_id、bank_name。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EcGetBankListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetbanklist.md
        """
        return self._request(
            "POST",
            "/shop/funds/getbanklist",
            json=EcGetBankListRequest(
                offset=offset, limit=limit, key_words=key_words, bank_type=bank_type
            ).to_payload(),
            result_processor=account_response_parser(EcGetBankListResponse),
        )

    @validate_request
    def ecgetcity(self, *, province_code: int) -> AccountResponse[EcGetCityResponse]:
        """接口英文名：ecgetcity

        该接口用于查询城市列表。

        :param province_code: 省份编码。
        :type province_code: int
        :returns: EcGetCityResponse 对象，包含 data、total_count。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EcGetCityResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetcity.md
        """
        return self._request(
            "POST",
            "/shop/funds/getcity",
            json=EcGetCityRequest(province_code=province_code).to_payload(),
            result_processor=account_response_parser(EcGetCityResponse),
        )

    @validate_request
    def ecgetprovince(self) -> AccountResponse[EcGetProvinceResponse]:
        """接口英文名：ecgetprovince

        该接口用于查询大陆银行省份列表。

        :returns: EcGetProvinceResponse 对象，包含 data、total_count。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EcGetProvinceResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetprovince.md
        """
        return self._request(
            "POST",
            "/shop/funds/getprovince",
            result_processor=account_response_parser(EcGetProvinceResponse),
        )

    @validate_request
    def ecgetsubbranch(
        self,
        *,
        bank_code: str,
        city_code: int,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> AccountResponse[EcGetSubBranchResponse]:
        """接口英文名：ecgetsubbranch

        该接口用于查询支行列表。

        :param bank_code: 银行编码,通过查询银行信息或者搜索银行信息获取。
        :type bank_code: str
        :param city_code: 城市编号,通过查询城市列表获取。
        :type city_code: int
        :param offset: 偏移量。
        :type offset: Optional[int]
        :param limit: 限制个数。
        :type limit: Optional[int]
        :returns: EcGetSubBranchResponse 对象，包含 data、total_count、count、account_bank_code 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EcGetSubBranchResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetsubbranch.md
        """
        return self._request(
            "POST",
            "/shop/funds/getsubbranch",
            json=EcGetSubBranchRequest(
                bank_code=bank_code, city_code=city_code, offset=offset, limit=limit
            ).to_payload(),
            result_processor=account_response_parser(EcGetSubBranchResponse),
        )
