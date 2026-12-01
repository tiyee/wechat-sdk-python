from wechat_sdk.work.api.advanced_api import AdvancedApiAPI
from wechat_sdk.work.api.advanced_feature import AdvancedFeatureAPI
from wechat_sdk.work.api.agent import AgentAPI
from wechat_sdk.work.api.ai_bot.ai_bot import AiBotAPI
from wechat_sdk.work.api.app_chat import AppChatAPI
from wechat_sdk.work.api.auth import AuthAPI
from wechat_sdk.work.api.batch import BatchAPI
from wechat_sdk.work.api.card.card import CardAPI
from wechat_sdk.work.api.cgi_bin import CgiBinAPI
from wechat_sdk.work.api.chat_data import ChatDataAPI
from wechat_sdk.work.api.check_in import CheckInAPI
from wechat_sdk.work.api.contact_rule import ContactRuleAPI
from wechat_sdk.work.api.corp import CorpAPI
from wechat_sdk.work.api.corp_group.corp_group import CorpGroupAPI
from wechat_sdk.work.api.department import DepartmentAPI
from wechat_sdk.work.api.device_data import DeviceDataAPI
from wechat_sdk.work.api.dial import DialAPI
from wechat_sdk.work.api.doc_data import DocDataAPI
from wechat_sdk.work.api.exmail.exmail import ExmailAPI
from wechat_sdk.work.api.export import ExportAPI
from wechat_sdk.work.api.external_contact.external_contact import ExternalContactAPI
from wechat_sdk.work.api.external_pay import ExternalPayAPI
from wechat_sdk.work.api.hardware import HardwareAPI
from wechat_sdk.work.api.health import HealthAPI
from wechat_sdk.work.api.hr import HrAPI
from wechat_sdk.work.api.id_convert.id_convert import IdConvertAPI
from wechat_sdk.work.api.kf.kf import KfAPI
from wechat_sdk.work.api.license import LicenseAPI
from wechat_sdk.work.api.living import LivingAPI
from wechat_sdk.work.api.media.media import MediaAPI
from wechat_sdk.work.api.meeting.meeting import MeetingAPI
from wechat_sdk.work.api.menu import MenuAPI
from wechat_sdk.work.api.message import MessageAPI
from wechat_sdk.work.api.mini_app_pay import MiniAppPayAPI
from wechat_sdk.work.api.mini_program import MiniProgramAPI
from wechat_sdk.work.api.msg_audit.msg_audit import MsgAuditAPI
from wechat_sdk.work.api.oa.oa import OaAPI
from wechat_sdk.work.api.open_hw.open_hw import OpenHwAPI
from wechat_sdk.work.api.pay_tool import PayToolAPI
from wechat_sdk.work.api.pstn_cc import PstnCcAPI
from wechat_sdk.work.api.report.report import ReportAPI
from wechat_sdk.work.api.school.school import SchoolAPI
from wechat_sdk.work.api.security.security import SecurityAPI
from wechat_sdk.work.api.service.service import ServiceAPI
from wechat_sdk.work.api.sync import SyncAPI
from wechat_sdk.work.api.tag import TagAPI
from wechat_sdk.work.api.ticket import TicketAPI
from wechat_sdk.work.api.todo import TodoAPI
from wechat_sdk.work.api.user import UserAPI
from wechat_sdk.work.api.we_doc.we_doc import WeDocAPI
from wechat_sdk.work.api.we_drive.we_drive import WeDriveAPI
from wechat_sdk.work.api.webhook import WebhookAPI


class WorkResources:
    def _init_resources(self):
        self.advanced_api = AdvancedApiAPI(self)
        self.advanced_feature = AdvancedFeatureAPI(self)
        self.agent = AgentAPI(self)
        self.ai_bot = self.aibot = AiBotAPI(self)
        self.app_chat = self.appchat = AppChatAPI(self)
        self.auth = AuthAPI(self)
        self.batch = BatchAPI(self)
        self.card = CardAPI(self)
        self.cgi_bin = CgiBinAPI(self)
        self.chat_data = self.chatdata = ChatDataAPI(self)
        self.check_in = self.checkin = CheckInAPI(self)
        self.contact_rule = self.contactrule = ContactRuleAPI(self)
        self.corp = CorpAPI(self)
        self.corp_group = self.corpgroup = CorpGroupAPI(self)
        self.department = DepartmentAPI(self)
        self.device_data = self.devicedata = DeviceDataAPI(self)
        self.dial = DialAPI(self)
        self.doc_data = self.docdata = DocDataAPI(self)
        self.exmail = ExmailAPI(self)
        self.export = ExportAPI(self)
        self.external_contact = self.externalcontact = ExternalContactAPI(self)
        self.external_pay = self.externalpay = ExternalPayAPI(self)
        self.hardware = HardwareAPI(self)
        self.health = HealthAPI(self)
        self.hr = HrAPI(self)
        self.id_convert = self.idconvert = IdConvertAPI(self)
        self.kf = KfAPI(self)
        self.license = LicenseAPI(self)
        self.living = LivingAPI(self)
        self.media = MediaAPI(self)
        self.meeting = MeetingAPI(self)
        self.menu = MenuAPI(self)
        self.message = MessageAPI(self)
        self.mini_app_pay = self.miniapppay = MiniAppPayAPI(self)
        self.mini_program = self.miniprogram = MiniProgramAPI(self)
        self.msg_audit = self.msgaudit = MsgAuditAPI(self)
        self.oa = OaAPI(self)
        self.open_hw = self.openhw = OpenHwAPI(self)
        self.pay_tool = self.paytool = PayToolAPI(self)
        self.pstn_cc = self.pstncc = PstnCcAPI(self)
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
        self.we_doc = self.wedoc = WeDocAPI(self)
        self.we_drive = self.wedrive = WeDriveAPI(self)
