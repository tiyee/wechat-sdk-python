# Generated from src/work/api/report/report.py by tools/generate_aio_api.py.
from .. import WorkAPI
from .grid import GridAPI
from .patrol import PatrolAPI
from .resident import ResidentAPI


class ReportAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.grid = GridAPI(client)
        self.patrol = PatrolAPI(client)
        self.resident = ResidentAPI(client)
