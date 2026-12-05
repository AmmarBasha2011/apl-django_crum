"""مولّد تلقائياً — مكتبة django_crum لـ APL.

مكتبة crum للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crum، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_CRUM_FUNCS = {
    "كروم_جلب_كورينت_ريكويست": "crum.get_current_request",
    "كروم_جلب_كورينت_وسير": "crum.get_current_user",
    "كروم_ضبط_كورينت_ريكويست": "crum.set_current_request",
    "كروم_ضبط_كورينت_وسير": "crum.set_current_user",
    "كروم_كورينت_ريكويست_وسير_ميدليوار": "crum.CurrentRequestUserMiddleware",
    "كروم_كورينت_ريكويست_وسير_ميدليوار_بروسيس_استثناء": "crum.CurrentRequestUserMiddleware.process_exception",
    "كروم_كورينت_ريكويست_وسير_ميدليوار_بروسيس_ريسبونس": "crum.CurrentRequestUserMiddleware.process_response",
    "كروم_كورينت_ريكويست_وسير_ميدليوار_بروسيس_ريكويست": "crum.CurrentRequestUserMiddleware.process_request",
    "كروم_يمبيرسونات": "crum.impersonate",
}

DJANGO_CRUM_CONSTS = {
}

IMPORT_MODULES = ['crum']
IMPORT_CHECK = r"(?<![\w.])(?:crum)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_CRUM_HELP = [
    "# django_crum - مكتبة crum للغة APL",
]

_DJANGO_CRUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_crum_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_CRUM_CONSTS:
        return DJANGO_CRUM_CONSTS[word]
    if word in DJANGO_CRUM_FUNCS:
        return DJANGO_CRUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_CRUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_CRUM_TOKEN.sub(_django_crum_replace, text)
