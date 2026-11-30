from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.nearby_poi import (
    AddNearbyPoiRequest,
    AddNearbyPoiResponse,
    DeleteNearbyPoiRequest,
    GetNearbyPoiListRequest,
    GetNearbyPoiListResponse,
    SetShowStatusRequest,
    StatusResponse,
)


class NearbyPoiAPI(MiniAppAPI):
    @validate_request
    def addnearbypoi(
        self,
        pic_list: str,
        service_infos: str,
        store_name: str,
        contract_phone: str,
        hour: str,
        company_name: str,
        credential: str,
        address: str,
        qualification_list: str,
        is_comm_nearby: str,
        *,
        kf_info: Optional[str] = None,
        poi_id: Optional[str] = None,
        map_poi_id: Optional[str] = None,
    ) -> AccountResponse[AddNearbyPoiResponse]:
        """接口英文名：addNearbyPoi

        该接口用于在「附近的小程序」中添加门店地点，或更新指定地点的门店资料。

        :param pic_list: 门店图片的 JSON 字符串，例如 ``'{"list":["https://example.com/store.jpg"]}'``。
            ``list`` 为 1 至 9 个图片 URL，取自微信图文消息图片上传接口。
            支持 BMP、PNG、JPEG、JPG 和 GIF，每张不超过 5 MB。
        :type pic_list: str
        :param service_infos: 服务标签的 JSON 字符串。对象的 ``service_infos`` 字段是数组，
            例如 ``'{"service_infos":[{"id":"1","type":"1","name":"外卖","appid":"wx123","path":"pages/order"}]}'``。
            每项填写标签 ID、类型、名称、提供服务的小程序 AppID 和对应服务页面路径。
            标准服务还可填写 ``desc``（字符串，最多 10 个字符）。
        :type service_infos: str
        :param store_name: 所选腾讯地图地点的门店名称，须与地图记录一致。
        :type store_name: str
        :param contract_phone: 门店电话。
        :type contract_phone: str
        :param hour: 每日营业时段，例如 ``09:00-18:00``。
        :type hour: str
        :param company_name: 门店经营主体名称。
        :type company_name: str
        :param credential: 门店经营主体的资质证件号，例如 15 位营业执照注册号或 9 位组织机构代码。
        :type credential: str
        :param address: 门店的详细地址。
        :type address: str
        :param qualification_list: 经营主体与小程序主体关系的证明材料标识。两者不一致时须提供证明材料。
        :type qualification_list: str
        :param is_comm_nearby: 附近地点标记，传字符串 ``"1"``。
        :type is_comm_nearby: str
        :param kf_info: 客服配置的 JSON 字符串，可省略。``open_kf`` 为布尔值，
            例如 ``'{"open_kf":false}'``。开启时可用 ``kf_headimg`` 和 ``kf_name``
            分别指定客服头像 URL 和昵称，两者均为字符串。
        :type kf_info: Optional[str]
        :param poi_id: 微信附近地点 ID。新建时可省略，更新时传已有地点 ID 的字符串形式。
        :type poi_id: Optional[str]
        :param map_poi_id: 腾讯地图搜索门店返回的 ``sosomap_poi_uid``。微信建议提交此值以匹配地图地点。
        :type map_poi_id: Optional[str]
        :returns: AddNearbyPoiResponse 对象，属性如下。仅返回操作状态时为 StatusResponse。

            - ``errcode`` (Optional[Union[int, str]])：微信状态码，0 表示成功。
            - ``errmsg`` (Optional[str])：微信返回的状态说明。
            - ``data`` (Optional[AddNearbyPoiData])：本次提交的地点和审核信息。
              有值时可通过以下属性读取。

              - ``data.audit_id`` (Optional[int])：本次提交的审核单 ID。
              - ``data.poi_id`` (Optional[int])：门店在「附近的小程序」中的地点 ID。
              - ``data.related_credential`` (Optional[str])：关联经营主体的资质证件号，未返回时为 None。

        :rtype: AccountResponse[AddNearbyPoiResponse]

        同一账号请串行提交地点，微信建议两次请求至少间隔 1 秒。
        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/nearby-poi/api_addnearbypoi.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/nearby-poi/api_addnearbypoi.md
        """
        return self._request(
            "POST",
            "/wxa/addnearbypoi",
            json=AddNearbyPoiRequest(
                kf_info=kf_info,
                pic_list=pic_list,
                service_infos=service_infos,
                store_name=store_name,
                contract_phone=contract_phone,
                hour=hour,
                company_name=company_name,
                credential=credential,
                address=address,
                qualification_list=qualification_list,
                is_comm_nearby=is_comm_nearby,
                poi_id=poi_id,
                map_poi_id=map_poi_id,
            ).to_payload(),
            result_processor=account_response_parser(AddNearbyPoiResponse),
        )

    @validate_request
    def deletenearbypoi(self, poi_id: str) -> StatusResponse:
        """接口英文名：deleteNearbyPoi

        该接口用于按附近地点 ID 删除当前小程序已添加的门店地点。

        :param poi_id: 附近地点 ID。
        :type poi_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/nearby-poi/api_deletenearbypoi.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/nearby-poi/api_deletenearbypoi.md
        """
        return self._request(
            "POST",
            "/wxa/delnearbypoi",
            json=DeleteNearbyPoiRequest(poi_id=poi_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getnearbypoilist(
        self, page: int, page_rows: int
    ) -> AccountResponse[GetNearbyPoiListResponse]:
        """接口英文名：getNearbyPoiList

        该接口用于分页查询当前小程序的附近门店和剩余可添加地点数。

        :param page: 起始页id（从1开始计数）。
        :type page: int
        :param page_rows: 每页展示个数（最多1000个）。
        :type page_rows: int
        :returns: GetNearbyPoiListResponse 对象。data（Optional[GetNearbyPoiListData]）有值时， 仅返回操作状态时为 StatusResponse。
            max_apply_num 和 left_apply_num 分别是地点上限和剩余名额。内层 data（Optional[str]）是 JSON 字符串；
            有值时用 ``json.loads(result.data.data)["poi_list"]`` 读取门店列表，各项包含 poi_id 和审核、展示状态。
        :rtype: AccountResponse[GetNearbyPoiListResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/nearby-poi/api_getnearbypoilist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/nearby-poi/api_getnearbypoilist.md
        """
        return self._request(
            "POST",
            "/wxa/getnearbypoilist",
            json=GetNearbyPoiListRequest(page=page, page_rows=page_rows).to_payload(),
            result_processor=account_response_parser(GetNearbyPoiListResponse),
        )

    @validate_request
    def setshowstatus(self, poi_id: str, status: int) -> StatusResponse:
        """接口英文名：setShowStatus

        该接口用于显示或隐藏当前小程序在「附近的小程序」中的指定门店。

        :param poi_id: 附近地点 ID。
        :type poi_id: str
        :param status: 是否展示,0表示不展示，1表示展示。
        :type status: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/nearby-poi/api_setshowstatus.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/nearby-poi/api_setshowstatus.md
        """
        return self._request(
            "POST",
            "/wxa/setnearbypoishowstatus",
            json=SetShowStatusRequest(poi_id=poi_id, status=status).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
