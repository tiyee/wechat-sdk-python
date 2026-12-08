# Generated from src/pay/api/business_circle/users/__init__.py by tools/generate_aio_api.py.
from ...._resource import PayResource
from .points import PointsAPI


class UsersAPI(PayResource):
    def _init_children(self) -> None:
        self.points = PointsAPI(self.client)
