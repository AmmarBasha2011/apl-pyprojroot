"""مولّد تلقائياً — مكتبة pyprojroot لـ APL.

مكتبة pyprojroot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyprojroot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPROJROOT_FUNCS = {
    "بيبروجروت_بيبروجروت_بي_بروجيكت_روت": "pyprojroot.pyprojroot.py_project_root",
    "بيبروجروت_بيبروجروت_هير": "pyprojroot.pyprojroot.here",
    "بيبروجروت_روت_اس_بدء_مسار": "pyprojroot.root.as_start_path",
    "بيبروجروت_روت_جد_روت": "pyprojroot.root.find_root",
    "بيبروجروت_روت_جد_روت_ويث_ريسون": "pyprojroot.root.find_root_with_reason",
    "بيبروجروت_كريتيريون_اس_روت_كريتيريون": "pyprojroot.criterion.as_root_criterion",
    "بيبروجروت_كريتيريون_مطابقات_جلوب": "pyprojroot.criterion.matches_glob",
    "بيبروجروت_كريتيريون_يملك_دير": "pyprojroot.criterion.has_dir",
    "بيبروجروت_كريتيريون_يملك_ملف": "pyprojroot.criterion.has_file",
}

PYPROJROOT_CONSTS = {
}

IMPORT_MODULES = ['pyprojroot', 'pyprojroot.criterion', 'pyprojroot.here', 'pyprojroot.pyprojroot', 'pyprojroot.root']
IMPORT_CHECK = r"(?<![\w.])(?:pyprojroot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPROJROOT_HELP = [
    "# pyprojroot - مكتبة pyprojroot للغة APL",
]

_PYPROJROOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyprojroot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPROJROOT_CONSTS:
        return PYPROJROOT_CONSTS[word]
    if word in PYPROJROOT_FUNCS:
        return PYPROJROOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPROJROOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPROJROOT_TOKEN.sub(_pyprojroot_replace, text)
