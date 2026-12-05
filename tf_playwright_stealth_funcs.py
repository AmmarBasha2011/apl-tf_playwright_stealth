"""مولّد تلقائياً — مكتبة tf_playwright_stealth لـ APL.

مكتبة playwright_stealth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية playwright_stealth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TF_PLAYWRIGHT_STEALTH_FUNCS = {
    "بليوريغت_ستيلث_ستيلث_جينيرات_ستيلث_هيديرس_اسينك": "playwright_stealth.stealth.generate_stealth_headers_async",
    "بليوريغت_ستيلث_ستيلث_جينيرات_ستيلث_هيديرس_تزامن": "playwright_stealth.stealth.generate_stealth_headers_sync",
    "بليوريغت_ستيلث_ستيلث_ستيلث_اسينك": "playwright_stealth.stealth.stealth_async",
    "بليوريغت_ستيلث_ستيلث_ستيلث_تزامن": "playwright_stealth.stealth.stealth_sync",
    "بليوريغت_ستيلث_ستيلث_كومبين_سكريبتس": "playwright_stealth.stealth.combine_scripts",
}

TF_PLAYWRIGHT_STEALTH_CONSTS = {
}

IMPORT_MODULES = ['playwright_stealth', 'playwright_stealth.stealth']
IMPORT_CHECK = r"(?<![\w.])(?:playwright_stealth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TF_PLAYWRIGHT_STEALTH_HELP = [
    "# tf_playwright_stealth - مكتبة playwright_stealth للغة APL",
]

_TF_PLAYWRIGHT_STEALTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tf_playwright_stealth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TF_PLAYWRIGHT_STEALTH_CONSTS:
        return TF_PLAYWRIGHT_STEALTH_CONSTS[word]
    if word in TF_PLAYWRIGHT_STEALTH_FUNCS:
        return TF_PLAYWRIGHT_STEALTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TF_PLAYWRIGHT_STEALTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TF_PLAYWRIGHT_STEALTH_TOKEN.sub(_tf_playwright_stealth_replace, text)
