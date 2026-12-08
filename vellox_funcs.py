"""مولّد تلقائياً — مكتبة vellox لـ APL.

مكتبة vellox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vellox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VELLOX_FUNCS = {
    "فيلوكس_أنواع_ASGI": "vellox.types.ASGI",
    "فيلوكس_أنواع_إعداد": "vellox.types.Config",
    "فيلوكس_أنواع_ريسبونس": "vellox.types.Response",
    "فيلوكس_أنواع_هاندلير": "vellox.types.Handler",
    "فيلوكس_أنواع_هاندلير_ينفير": "vellox.types.Handler.infer",
    "فيلوكس_ادابتير_فيلوكس": "vellox.adapter.Vellox",
    "فيلوكس_ادابتير_فيلوكس_هاندلير": "vellox.adapter.Vellox.handler",
    "فيلوكس_ادابتير_فيلوكس_ينفير": "vellox.adapter.Vellox.infer",
    "فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة": "vellox.protocols.lifespan.LifespanCycle",
    "فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_حالة": "vellox.protocols.lifespan.LifespanCycleState",
    "فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_ريسيف": "vellox.protocols.lifespan.LifespanCycle.receive",
    "فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_ستارتوب": "vellox.protocols.lifespan.LifespanCycle.startup",
    "فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_سيند": "vellox.protocols.lifespan.LifespanCycle.send",
    "فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_شغّل": "vellox.protocols.lifespan.LifespanCycle.run",
    "فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_شوتدون": "vellox.protocols.lifespan.LifespanCycle.shutdown",
    "فيلوكس_بروتوكولس_هتب_HTTP_دورة": "vellox.protocols.http.HTTPCycle",
    "فيلوكس_بروتوكولس_هتب_HTTP_دورة_حالة": "vellox.protocols.http.HTTPCycleState",
    "فيلوكس_بروتوكولس_هتب_HTTP_دورة_ريسيف": "vellox.protocols.http.HTTPCycle.receive",
    "فيلوكس_بروتوكولس_هتب_HTTP_دورة_سيند": "vellox.protocols.http.HTTPCycle.send",
    "فيلوكس_بروتوكولس_هتب_HTTP_دورة_شغّل": "vellox.protocols.http.HTTPCycle.run",
    "فيلوكس_هاندليرس_جكب_GCP": "vellox.handlers.gcp.GCP",
    "فيلوكس_هاندليرس_جكب_GCP_ينفير": "vellox.handlers.gcp.GCP.infer",
    "فيلوكس_هاندليرس_وتيلس_جلب_سيرفير_اند_بورت": "vellox.handlers.utils.get_server_and_port",
    "فيلوكس_هاندليرس_وتيلس_ستريب_مسار": "vellox.handlers.utils.strip_path",
    "فيلوكس_هاندليرس_وتيلس_هاندل_استثناء_هيديرس": "vellox.handlers.utils.handle_exclude_headers",
    "فيلوكس_يكسيبتيونس_كونفيجوراتيون_خطأ": "vellox.exceptions.ConfigurationError",
    "فيلوكس_يكسيبتيونس_ليفيسبان_فيلور": "vellox.exceptions.LifespanFailure",
    "فيلوكس_يكسيبتيونس_ليفيسبان_ونسوبورتيد": "vellox.exceptions.LifespanUnsupported",
    "فيلوكس_يكسيبتيونس_ونيكسبيكتيد_ميساج": "vellox.exceptions.UnexpectedMessage",
}

VELLOX_CONSTS = {
}

IMPORT_MODULES = ['vellox', 'vellox.adapter', 'vellox.exceptions', 'vellox.handlers.gcp', 'vellox.handlers.utils', 'vellox.protocols.http', 'vellox.protocols.lifespan', 'vellox.types']
IMPORT_CHECK = r"(?<![\w.])(?:vellox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VELLOX_HELP = [
    "# vellox - مكتبة vellox للغة APL",
]

_VELLOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vellox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VELLOX_CONSTS:
        return VELLOX_CONSTS[word]
    if word in VELLOX_FUNCS:
        return VELLOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VELLOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VELLOX_TOKEN.sub(_vellox_replace, text)
