from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI, Upload
from wechat_sdk.store.models.shop.kf import (
    CosUploadResponse,
    SendMsgRequest,
    SendMsgResponse,
)


class KfAPI(StoreAPI):
    DOWNLOAD_HOST = "channels.weixin.qq.com"

    @validate_request
    def cosupload(
        self, *, msg_type: str, open_id: str, file: Upload
    ) -> AccountResponse[CosUploadResponse]:
        """接口英文名：cosupload

        该接口用于上传客服消息使用的多媒体文件。

        :param msg_type: 文件类型，目前支持的文件类型有（video/file/image）。
        :type msg_type: str
        :param open_id: 用户的 open_id，用于标识上传资源的用户。
        :type open_id: str
        :param file: 需要上传的视频/图片/文件。
        :type file: Upload
        :returns: CosUploadResponse 对象中的 cos_url 表示多媒体cos_url。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CosUploadResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/kf/api_cosupload.md
        """
        return self._upload(
            "/channels/ec/commkf/cosupload",
            "file",
            file,
            data={"msg_type": msg_type, "open_id": open_id},
            result_processor=self._download_response_parser(
                CosUploadResponse, self.DOWNLOAD_HOST, "cos_url"
            ),
        )

    @validate_request
    def sendmsg(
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
    ) -> AccountResponse[SendMsgResponse]:
        """接口英文名：sendmsg

        该接口用于向用户发送微信小店客服消息。

        :param open_id: 用户的 open_id，用于标识上传资源的用户。
        :type open_id: str
        :param msg_type: 文件类型。
        :type msg_type: str
        :param request_id: 唯一任务ID，如果填写则以该任务ID进行去重。
        :type request_id: Optional[str]
        :param text: msg_type 为 text 时必填，包含消息内容。

            - content（str，msg_type 为 text 时，必填写的消息）

        :type text: Optional[JSON]
        :param image: msg_type 为 image 时必填，包含消息内容。

            - cos_url（str，msg_type 为 image 时，必填写的消息）

        :type image: Optional[JSON]
        :param video: msg_type 为 video 时必填，包含消息内容。

            - cos_url（str，msg_type 为 video时，必填写的消息）

        :type video: Optional[JSON]
        :param product_share: msg_type 为 product_share 时必填，包含消息内容。

            - product_id（str，msg_type 为 product_share 时，必填写的消息）

        :type product_share: Optional[JSON]
        :param order_share: msg_type 为 order_share 时必填，包含消息内容。

            - order_id（str，msg_type 为 order_share 时，必填写的消息）

        :type order_share: Optional[JSON]
        :param file: msg_type 为 file 时必填，包含消息内容。

            - cos_url（str，msg_type 为 file 时，必填写的消息）

        :type file: Optional[JSON]
        :returns: SendMsgResponse 对象中的 msg_id 表示消息的单调自增msg_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[SendMsgResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/kf/api_sendmsg.md
        """
        return self._request(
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
            result_processor=account_response_parser(SendMsgResponse),
        )
