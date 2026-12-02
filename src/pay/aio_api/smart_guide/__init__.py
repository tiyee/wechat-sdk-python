# Generated from src/pay/api/smart_guide/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .guides import GuidesAPI


class SmartGuideAPI(PayResource):
    def _init_children(self) -> None:
        self.guides = GuidesAPI(self.client)
