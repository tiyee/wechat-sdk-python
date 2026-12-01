from wechat_sdk.work.api.advanced_api import AdvancedApiAPI
from wechat_sdk.work.api.advanced_feature import AdvancedFeatureAPI
from wechat_sdk.work.api.agent import AgentAPI
from wechat_sdk.work.api.aibot.aibot import AibotAPI
from wechat_sdk.work.api.appchat import AppchatAPI
from wechat_sdk.work.api.auth import AuthAPI
from wechat_sdk.work.api.batch import BatchAPI
from wechat_sdk.work.api.card.card import CardAPI
from wechat_sdk.work.api.cgi_bin import CgiBinAPI
from wechat_sdk.work.api.chatdata import ChatdataAPI
from wechat_sdk.work.api.checkin import CheckinAPI
from wechat_sdk.work.api.contactrule import ContactruleAPI
from wechat_sdk.work.api.corp import CorpAPI
from wechat_sdk.work.api.corpgroup.corpgroup import CorpgroupAPI
from wechat_sdk.work.api.department import DepartmentAPI
from wechat_sdk.work.api.devicedata import DevicedataAPI
from wechat_sdk.work.api.dial import DialAPI
from wechat_sdk.work.api.docdata import DocdataAPI
from wechat_sdk.work.api.exmail.exmail import ExmailAPI
from wechat_sdk.work.api.export import ExportAPI
from wechat_sdk.work.api.externalcontact.externalcontact import ExternalcontactAPI
from wechat_sdk.work.api.externalpay import ExternalpayAPI
from wechat_sdk.work.api.hardware import HardwareAPI
from wechat_sdk.work.api.health import HealthAPI
from wechat_sdk.work.api.hr import HrAPI
from wechat_sdk.work.api.idconvert.idconvert import IdconvertAPI
from wechat_sdk.work.api.kf.kf import KfAPI
from wechat_sdk.work.api.license import LicenseAPI
from wechat_sdk.work.api.living import LivingAPI
from wechat_sdk.work.api.media.media import MediaAPI
from wechat_sdk.work.api.meeting.meeting import MeetingAPI
from wechat_sdk.work.api.menu import MenuAPI
from wechat_sdk.work.api.message import MessageAPI
from wechat_sdk.work.api.miniapppay import MiniapppayAPI
from wechat_sdk.work.api.miniprogram import MiniprogramAPI
from wechat_sdk.work.api.msgaudit.msgaudit import MsgauditAPI
from wechat_sdk.work.api.oa.oa import OaAPI
from wechat_sdk.work.api.openhw.openhw import OpenhwAPI
from wechat_sdk.work.api.paytool import PaytoolAPI
from wechat_sdk.work.api.pstncc import PstnccAPI
from wechat_sdk.work.api.report.report import ReportAPI
from wechat_sdk.work.api.school.school import SchoolAPI
from wechat_sdk.work.api.security.security import SecurityAPI
from wechat_sdk.work.api.service.service import ServiceAPI
from wechat_sdk.work.api.sync import SyncAPI
from wechat_sdk.work.api.tag import TagAPI
from wechat_sdk.work.api.ticket import TicketAPI
from wechat_sdk.work.api.todo import TodoAPI
from wechat_sdk.work.api.user import UserAPI
from wechat_sdk.work.api.webhook import WebhookAPI
from wechat_sdk.work.api.wedoc.wedoc import WedocAPI
from wechat_sdk.work.api.wedrive.wedrive import WedriveAPI


class WorkResources:
    def _init_resources(self):
        self.advanced_api = AdvancedApiAPI(self)
        self.advanced_feature = AdvancedFeatureAPI(self)
        self.agent = AgentAPI(self)
        self.aibot = AibotAPI(self)
        self.appchat = AppchatAPI(self)
        self.auth = AuthAPI(self)
        self.batch = BatchAPI(self)
        self.card = CardAPI(self)
        self.cgi_bin = CgiBinAPI(self)
        self.chatdata = ChatdataAPI(self)
        self.checkin = CheckinAPI(self)
        self.contactrule = ContactruleAPI(self)
        self.corp = CorpAPI(self)
        self.corpgroup = CorpgroupAPI(self)
        self.department = DepartmentAPI(self)
        self.devicedata = DevicedataAPI(self)
        self.dial = DialAPI(self)
        self.docdata = DocdataAPI(self)
        self.exmail = ExmailAPI(self)
        self.export = ExportAPI(self)
        self.externalcontact = ExternalcontactAPI(self)
        self.externalpay = ExternalpayAPI(self)
        self.hardware = HardwareAPI(self)
        self.health = HealthAPI(self)
        self.hr = HrAPI(self)
        self.idconvert = IdconvertAPI(self)
        self.kf = KfAPI(self)
        self.license = LicenseAPI(self)
        self.living = LivingAPI(self)
        self.media = MediaAPI(self)
        self.meeting = MeetingAPI(self)
        self.menu = MenuAPI(self)
        self.message = MessageAPI(self)
        self.miniapppay = MiniapppayAPI(self)
        self.miniprogram = MiniprogramAPI(self)
        self.msgaudit = MsgauditAPI(self)
        self.oa = OaAPI(self)
        self.openhw = OpenhwAPI(self)
        self.paytool = PaytoolAPI(self)
        self.pstncc = PstnccAPI(self)
        self.report = ReportAPI(self)
        self.school = SchoolAPI(self)
        self.security = SecurityAPI(self)
        self.service = ServiceAPI(self)
        self.sync = SyncAPI(self)
        self.tag = TagAPI(self)
        self.ticket = TicketAPI(self)
        self.todo = TodoAPI(self)
        self.user = UserAPI(self)
        self.webhook = WebhookAPI(self)
        self.wedoc = WedocAPI(self)
        self.wedrive = WedriveAPI(self)
