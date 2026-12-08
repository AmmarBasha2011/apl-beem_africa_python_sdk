"""مولّد تلقائياً — مكتبة beem_africa_python_sdk لـ APL.

مكتبة beem_africa_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية beem_africa_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BEEM_AFRICA_PYTHON_SDK_FUNCS = {
    "بيم_افريكا_سدك_سمس_SMS_ميكسين": "beem_africa_sdk.sms.SMSMixin",
    "بيم_افريكا_سدك_سمس_SMS_ميكسين_جلب_بالانك": "beem_africa_sdk.sms.SMSMixin.get_balance",
    "بيم_افريكا_سدك_سمس_SMS_ميكسين_جلب_ديليفيري_ريبورت": "beem_africa_sdk.sms.SMSMixin.get_delivery_report",
    "بيم_افريكا_سدك_سمس_SMS_ميكسين_سيند_سمس": "beem_africa_sdk.sms.SMSMixin.send_sms",
    "بيم_افريكا_سدك_كلينت_بيم_كلينت": "beem_africa_sdk.client.BeemClient",
    "بيم_افريكا_سدك_كلينت_بيم_كلينت_أضف_ابروفيد_سيندير": "beem_africa_sdk.client.BeemClient.add_approved_sender",
    "بيم_افريكا_سدك_كلينت_بيم_كلينت_أغلق": "beem_africa_sdk.client.BeemClient.close",
    "بيم_افريكا_سدك_كلينت_بيم_كلينت_جلب_ابروفيد_سينديرس": "beem_africa_sdk.client.BeemClient.get_approved_senders",
    "بيم_افريكا_سدك_كلينت_بيم_كلينت_ضبط_ابروفيد_سينديرس": "beem_africa_sdk.client.BeemClient.set_approved_senders",
    "بيم_افريكا_سدك_كلينت_بيم_كلينت_فاليدات_سيندير_يد": "beem_africa_sdk.client.BeemClient.validate_sender_id",
    "بيم_افريكا_سدك_كلينت_بيم_كلينت_هل_هيلثي": "beem_africa_sdk.client.BeemClient.is_healthy",
    "بيم_افريكا_سدك_كومبليت_بيم_كلينت": "beem_africa_sdk.CompleteBeemClient",
    "بيم_افريكا_سدك_وتب_OTP_ميكسين": "beem_africa_sdk.otp.OTPMixin",
    "بيم_افريكا_سدك_وتب_OTP_ميكسين_سيند_وتب": "beem_africa_sdk.otp.OTPMixin.send_otp",
    "بيم_افريكا_سدك_وتب_OTP_ميكسين_فيريفي_وتب": "beem_africa_sdk.otp.OTPMixin.verify_otp",
    "بيم_افريكا_سدك_يكسيبتيونس_بيم_API_خطأ": "beem_africa_sdk.exceptions.BeemAPIError",
    "بيم_افريكا_سدك_يكسيبتيونس_بيم_اوثينتيكاتيون_خطأ": "beem_africa_sdk.exceptions.BeemAuthenticationError",
    "بيم_افريكا_سدك_يكسيبتيونس_بيم_خطأ": "beem_africa_sdk.exceptions.BeemError",
    "بيم_افريكا_سدك_يكسيبتيونس_بيم_سيرفير_خطأ": "beem_africa_sdk.exceptions.BeemServerError",
    "بيم_افريكا_سدك_يكسيبتيونس_بيم_فاليداتيون_خطأ": "beem_africa_sdk.exceptions.BeemValidationError",
    "بيم_افريكا_سدك_يكسيبتيونس_بيم_كونيكتيون_خطأ": "beem_africa_sdk.exceptions.BeemConnectionError",
    "بيم_افريكا_سدك_يكسيبتيونس_بيم_معدل_حد_خطأ": "beem_africa_sdk.exceptions.BeemRateLimitError",
    "بيم_افريكا_سدك_يكسيبتيونس_بيم_ينسوفيسينت_بالانك_خطأ": "beem_africa_sdk.exceptions.BeemInsufficientBalanceError",
    "بيم_افريكا_سدك_يكسيبتيونس_بيم_ينفاليد_سيندير_خطأ": "beem_africa_sdk.exceptions.BeemInvalidSenderError",
}

BEEM_AFRICA_PYTHON_SDK_CONSTS = {
}

IMPORT_MODULES = ['beem_africa_sdk', 'beem_africa_sdk.client', 'beem_africa_sdk.exceptions', 'beem_africa_sdk.otp', 'beem_africa_sdk.sms']
IMPORT_CHECK = r"(?<![\w.])(?:beem_africa_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BEEM_AFRICA_PYTHON_SDK_HELP = [
    "# beem_africa_python_sdk - مكتبة beem_africa_sdk للغة APL",
]

_BEEM_AFRICA_PYTHON_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _beem_africa_python_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BEEM_AFRICA_PYTHON_SDK_CONSTS:
        return BEEM_AFRICA_PYTHON_SDK_CONSTS[word]
    if word in BEEM_AFRICA_PYTHON_SDK_FUNCS:
        return BEEM_AFRICA_PYTHON_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BEEM_AFRICA_PYTHON_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BEEM_AFRICA_PYTHON_SDK_TOKEN.sub(_beem_africa_python_sdk_replace, text)
