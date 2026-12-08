from ..._resource import PayResource
from .guides import GuidesAPI


class SmartGuideAPI(PayResource):
    def _init_children(self) -> None:
        self.guides = GuidesAPI(self.client)
