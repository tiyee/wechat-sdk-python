# Generated from src/pay/api/offline_face/face_collections.py by tools/generate_aio_api.py.
"""微信支付线下刷脸收款接口."""

from typing import Optional

from ....core.request import parse_query, validate_request
from ....core.responses import response_parser
from ..._resource import PayResource, segment
from ...models.offline_face.face_collections import (
    GetCollectionResponse,
    GetCollectionsParams,
    GetCollectionsResponse,
)


class FaceCollectionsAPI(PayResource):
    """微信支付线下刷脸收款接口."""

    @validate_request
    async def get_collection(self, *, collection_id: str) -> GetCollectionResponse:
        """接口英文名：GET /v3/offlineface/face-collections/{collection_id}.

        该接口用于查询人脸重采请求。

        Args:
            collection_id (str): 重采ID。

        Returns:
            GetCollectionResponse: 包含 collection_id、user_id、organization_id、collection_state 等字段。

        Notes:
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
        """接口英文名：GET /v3/offlineface/face-collections.

        该接口用于查询机构重采用户列表。

        Args:
            organization_id (str): 机构ID。
            offset (Optional[int]): 列表偏移。
            limit (Optional[int]): 资源个数。

        Returns:
            GetCollectionsResponse: face_collections 表示重采列表。

        Notes:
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
