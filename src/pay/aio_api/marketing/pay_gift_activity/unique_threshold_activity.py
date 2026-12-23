# Generated from src/pay/api/marketing/pay_gift_activity/unique_threshold_activity.py by tools/generate_aio_api.py.
"""微信支付有礼满额赠送活动接口."""

from typing import Optional

from .....core.request import validate_request
from .....core.responses import response_parser
from ...._resource import JSON, PayResource
from ....models.marketing.pay_gift_activity.unique_threshold_activity import (
    CreateActivityRequest,
    CreateActivityResponse,
)


class UniqueThresholdActivityAPI(PayResource):
    """微信支付有礼满额赠送活动接口."""

    @validate_request
    async def create_activity(
        self,
        *,
        activity_base_info: JSON,
        award_send_rule: JSON,
        advanced_setting: Optional[JSON] = None,
    ) -> CreateActivityResponse:
        """接口英文名：POST /v3/marketing/paygiftactivity/unique-threshold-activity.

        该接口用于创建全场满额送活动。

        Args:
            activity_base_info (JSON): 活动基本信息。

                - activity_name（str，活动名称）
                - activity_second_title（str，活动副标题）
                - merchant_logo_url（str，商户logo）
                - background_color（str，背景颜色）
                - begin_time（str，活动开始时间）
                - end_time（str，活动结束时间）
                - available_periods（对象，可用时间段）
                - out_request_no（str，商户请求单号）
                - delivery_purpose（str，投放目的）
                - mini_programs_appid（str，商家小程序appid）
                - mini_programs_path（str，商家小程序path）
            award_send_rule (JSON): 活动奖品发放规则。

                - transaction_amount_minimum（int，消费金额门槛）
                - send_content（str，发放内容）
                - award_type（str，奖品类型）
                - award_list（对象列表，奖品基本信息列表）
                - merchant_option（str，发券商户号选项）
                - merchant_id_list（list[str]，发券商户号）
            advanced_setting (Optional[JSON]): 活动高级设置。

                - delivery_user_category（str，投放用户类别）
                - merchant_member_appid（str，商家会员appid）
                - payment_mode（对象，支付模式）
                - payment_method_information（对象，支付方式信息）
                - goods_tags（list[str]，订单优惠标记）

        Returns:
            CreateActivityResponse: 包含 activity_id、create_time。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012487898.md
        """
        return await self._arequest(
            "POST",
            "/v3/marketing/paygiftactivity/unique-threshold-activity",
            json=CreateActivityRequest(
                activity_base_info=activity_base_info,
                award_send_rule=award_send_rule,
                advanced_setting=advanced_setting,
            ).to_payload(),
            result_processor=response_parser(CreateActivityResponse),
        )
