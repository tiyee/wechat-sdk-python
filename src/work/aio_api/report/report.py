# Generated from src/work/api/report/report.py by tools/generate_aio_api.py.
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.report.grid import GridAPI
from wechat_sdk.work.aio_api.report.patrol import PatrolAPI
from wechat_sdk.work.aio_api.report.resident import ResidentAPI


class ReportAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.grid = GridAPI(client)
        self.patrol = PatrolAPI(client)
        self.resident = ResidentAPI(client)
