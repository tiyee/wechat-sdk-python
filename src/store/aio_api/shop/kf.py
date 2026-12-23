# Generated from src/store/api/shop/kf.py by tools/generate_aio_api.py.
"""微信小店客服接口."""

from typing import Optional

from ....core.request import JSON, validate_request
from ....core.responses import response_parser
from ...models.shop.kf import (
    CosUploadForm,
    CosUploadResponse,
    SendMsgRequest,
    SendMsgResponse,
)
from .._api import StoreAPI, Upload


class KfAPI(StoreAPI):
    """微信小店客服接口.

    Attributes:
        DOWNLOAD_HOST: 允许下载的主机名。
    """

    DOWNLOAD_HOST = "channels.weixin.qq.com"

    @validate_request
    async def cos_upload(
        self, *, msg_type: str, open_id: str, file: Upload
    ) -> CosUploadResponse:
        """接口英文名：cosupload.

        该接口用于上传客服消息使用的多媒体文件。

        Args:
            msg_type (str): 文件类型，目前支持的文件类型有（video/file/image）。
            open_id (str): 用户的 open_id，用于标识上传资源的用户。
            file (Upload): 需要上传的视频/图片/文件。

        Returns:
            CosUploadResponse: cos_url 表示多媒体cos_url。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/kf/api_cosupload.md
        """
        return await self._upload(
            "/channels/ec/commkf/cosupload",
            "file",
            file,
            data=CosUploadForm(msg_type=msg_type, open_id=open_id).to_payload(),
            result_processor=self._download_response_parser(
                CosUploadResponse, self.DOWNLOAD_HOST, "cos_url"
            ),
        )

    @validate_request
    async def send_msg(
        self,
        *,
        open_id: str,
        msg_type: str,
        request_id: Optional[str] = None,
        text: Optional[JSON] = None,
        image: Optional[JSON] = None,
        video: Optional[JSON] = None,
        product_share: Optional[JSON] = None,
        order_share: Optional[JSON] = None,
        file: Optional[JSON] = None,
    ) -> SendMsgResponse:
        """接口英文名：sendmsg.

        该接口用于向用户发送微信小店客服消息。

        Args:
            open_id (str): 用户的 open_id，用于标识上传资源的用户。
            msg_type (str): 文件类型。
            request_id (Optional[str]): 唯一任务ID，如果填写则以该任务ID进行去重。
            text (Optional[JSON]): msg_type 为 text 时必填，包含消息内容。

                - content（str，msg_type 为 text 时，必填写的消息）
            image (Optional[JSON]): msg_type 为 image 时必填，包含消息内容。

                - cos_url（str，msg_type 为 image 时，必填写的消息）
            video (Optional[JSON]): msg_type 为 video 时必填，包含消息内容。

                - cos_url（str，msg_type 为 video时，必填写的消息）
            product_share (Optional[JSON]): msg_type 为 product_share 时必填，包含消息内容。

                - product_id（str，msg_type 为 product_share 时，必填写的消息）
            order_share (Optional[JSON]): msg_type 为 order_share 时必填，包含消息内容。

                - order_id（str，msg_type 为 order_share 时，必填写的消息）
            file (Optional[JSON]): msg_type 为 file 时必填，包含消息内容。

                - cos_url（str，msg_type 为 file 时，必填写的消息）

        Returns:
            SendMsgResponse: msg_id 表示消息的单调自增msg_id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/kf/api_sendmsg.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/commkf/sendmsg",
            json=SendMsgRequest(
                request_id=request_id,
                open_id=open_id,
                msg_type=msg_type,
                text=text,
                image=image,
                video=video,
                product_share=product_share,
                order_share=order_share,
                file=file,
            ).to_payload(),
            result_processor=response_parser(SendMsgResponse),
        )
