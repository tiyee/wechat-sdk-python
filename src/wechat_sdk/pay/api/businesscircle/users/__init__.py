from wechat_sdk.pay._resource import PayResource

from .points import PointsAPI


class UsersAPI(PayResource):
    def _init_children(self) -> None:
        self.points = PointsAPI(self.client)
