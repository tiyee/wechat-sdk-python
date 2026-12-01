from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import Upload, WorkAPI
from wechat_sdk.work.models.multipart import MediaUploadResponse


class WebhookAPI(WorkAPI):
    def send(self, *, key: str, **fields: JSONValue) -> StatusResponse:
        """接口英文名：send

        该接口用于通过群机器人 Webhook 发送消息。

        :type key: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99110
        """
        return self._request(
            "POST",
            "/cgi-bin/webhook/send",
            params={"key": key},
            json=fields,
            credential=None,
            result_processor=response_parser(StatusResponse),
        )

    def upload_media(
        self, *, key: str, type: str, media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload_media

        该接口用于为群机器人上传临时文件或语音素材。

        :type key: str
        :type type: str
        :type media: Upload
        :returns: MediaUploadResponse 对象，保留微信返回的业务字段。
        :rtype: MediaUploadResponse

        https://developer.work.weixin.qq.com/document/path/99110
        """
        return self._upload(
            "/cgi-bin/webhook/upload_media",
            params={"key": key, "type": type},
            media=media,
            credential=None,
            result_processor=response_parser(MediaUploadResponse),
        )
