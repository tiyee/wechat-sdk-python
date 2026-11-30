from wechat_sdk.pay._resource import PayResource

from .parkings import ParkingsAPI
from .points import PointsAPI
from .user_authorizations import UserAuthorizationsAPI
from .users import UsersAPI


class BusinesscircleAPI(PayResource):
    def _init_children(self) -> None:
        self.parkings = ParkingsAPI(self.client)
        self.points = PointsAPI(self.client)
        self.user_authorizations = UserAuthorizationsAPI(self.client)
        self.users = UsersAPI(self.client)
