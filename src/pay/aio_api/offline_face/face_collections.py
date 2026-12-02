# Generated from src/pay/api/offline_face/face_collections.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay.models.offline_face.face_collections import (
    GetCollectionResponse,
    GetCollectionsParams,
    GetCollectionsResponse,
)


class FaceCollectionsAPI(PayResource):
    @validate_request
    async def get_collection(self, *, collection_id: str) -> GetCollectionResponse:
        """接口英文名：GET /v3/offlineface/face-collections/{collection_id}

        该接口用于查询人脸重采请求。

        :param collection_id: 重采ID。
        :type collection_id: str
        :returns: GetCollectionResponse 对象，包含 collection_id、user_id、organization_id、collection_state 等字段。
        :rtype: GetCollectionResponse

        https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "GET",
            f"/v3/offlineface/face-collections/{segment(collection_id)}",
            result_processor=response_parser(GetCollectionResponse),
        )

    @validate_request
    async def get_collections(
        self,
        *,
        organization_id: str,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> GetCollectionsResponse:
        """接口英文名：GET /v3/offlineface/face-collections

        该接口用于查询机构重采用户列表。

        :param organization_id: 机构ID。
        :type organization_id: str
        :param offset: 列表偏移。
        :type offset: Optional[int]
        :param limit: 资源个数。
        :type limit: Optional[int]
        :returns: GetCollectionsResponse 对象中的 face_collections 表示重采列表。
        :rtype: GetCollectionsResponse

        https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "GET",
            "/v3/offlineface/face-collections",
            params=parse_query(
                GetCollectionsParams,
                {
                    "organization_id": organization_id,
                    "offset": offset,
                    "limit": limit,
                },
            ),
            result_processor=response_parser(GetCollectionsResponse),
        )
