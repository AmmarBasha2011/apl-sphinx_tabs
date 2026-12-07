"""مولّد تلقائياً — مكتبة sphinx_tabs لـ APL.

مكتبة sphinx_tabs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_tabs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_TABS_FUNCS = {
    "سفينكس_تابس_تابس_تاب_ديريكتيف": "sphinx_tabs.tabs.TabDirective",
    "سفينكس_تابس_تابس_تاب_ديريكتيف_شغّل": "sphinx_tabs.tabs.TabDirective.run",
    "سفينكس_تابس_تابس_تابس_ديريكتيف": "sphinx_tabs.tabs.TabsDirective",
    "سفينكس_تابس_تابس_تابس_ديريكتيف_شغّل": "sphinx_tabs.tabs.TabsDirective.run",
    "سفينكس_تابس_تابس_جلب_كومباتيبل_بويلديرس": "sphinx_tabs.tabs.get_compatible_builders",
    "سفينكس_تابس_تابس_جمّع_تاب_ديريكتيف": "sphinx_tabs.tabs.GroupTabDirective",
    "سفينكس_تابس_تابس_جمّع_تاب_ديريكتيف_شغّل": "sphinx_tabs.tabs.GroupTabDirective.run",
    "سفينكس_تابس_تابس_حدّث_كونتيكست": "sphinx_tabs.tabs.update_context",
    "سفينكس_تابس_تابس_ديبارت": "sphinx_tabs.tabs.depart",
    "سفينكس_تابس_تابس_سفينكس_تابس_بانيل": "sphinx_tabs.tabs.SphinxTabsPanel",
    "سفينكس_تابس_تابس_سفينكس_تابس_تاب": "sphinx_tabs.tabs.SphinxTabsTab",
    "سفينكس_تابس_تابس_سفينكس_تابس_تابليست": "sphinx_tabs.tabs.SphinxTabsTablist",
    "سفينكس_تابس_تابس_سفينكس_تابس_كونتينير": "sphinx_tabs.tabs.SphinxTabsContainer",
    "سفينكس_تابس_تابس_سيتوب": "sphinx_tabs.tabs.setup",
    "سفينكس_تابس_تابس_فيسيت": "sphinx_tabs.tabs.visit",
    "سفينكس_تابس_تابس_كود_تاب_ديريكتيف": "sphinx_tabs.tabs.CodeTabDirective",
    "سفينكس_تابس_تابس_كود_تاب_ديريكتيف_شغّل": "sphinx_tabs.tabs.CodeTabDirective.run",
}

SPHINX_TABS_CONSTS = {
}

IMPORT_MODULES = ['sphinx_tabs', 'sphinx_tabs.tabs']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_tabs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_TABS_HELP = [
    "# sphinx_tabs - مكتبة sphinx_tabs للغة APL",
]

_SPHINX_TABS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_tabs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_TABS_CONSTS:
        return SPHINX_TABS_CONSTS[word]
    if word in SPHINX_TABS_FUNCS:
        return SPHINX_TABS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_TABS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_TABS_TOKEN.sub(_sphinx_tabs_replace, text)
