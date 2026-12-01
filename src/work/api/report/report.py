from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.api.report.grid import GridAPI
from wechat_sdk.work.api.report.patrol import PatrolAPI
from wechat_sdk.work.api.report.resident import ResidentAPI


class ReportAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.grid = GridAPI(client)
        self.patrol = PatrolAPI(client)
        self.resident = ResidentAPI(client)
