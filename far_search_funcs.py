"""مولّد تلقائياً — مكتبة far_search لـ APL.

مكتبة far_search_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية far_search_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAR_SEARCH_FUNCS = {
    "فار_سيرتش_كور_كلينت_FAR_سيرتش_كلينت": "far_search_core.client.FARSearchClient",
    "فار_سيرتش_كور_كلينت_FAR_سيرتش_كلينت_جلب_كلاوس": "far_search_core.client.FARSearchClient.get_clause",
    "فار_سيرتش_كور_كلينت_FAR_سيرتش_كلينت_سيرتش": "far_search_core.client.FARSearchClient.search",
    "فار_سيرتش_كور_كلينت_FAR_سيرتش_كلينت_سيرتش_نص": "far_search_core.client.FARSearchClient.search_text",
    "فار_سيرتش_كور_كلينت_FAR_كلاوس": "far_search_core.client.FARClause",
    "فار_سيرتش_كور_كلينت_FAR_كلاوس_فروم_قاموس": "far_search_core.client.FARClause.from_dict",
    "فار_سيرتش_كور_كلينت_سيرتش_فار": "far_search_core.client.search_far",
    "فار_سيرتش_كور_يكسيبتيونس_FAR_سيرتش_خطأ": "far_search_core.exceptions.FARSearchError",
    "فار_سيرتش_كور_يكسيبتيونس_FAR_معدل_حد_خطأ": "far_search_core.exceptions.FARRateLimitError",
    "فار_سيرتش_كور_يكسيبتيونس_فارابي_خطأ": "far_search_core.exceptions.FARAPIError",
}

FAR_SEARCH_CONSTS = {
    "فار_سيرتش_كور_كلينت_FAR_API_URL": "far_search_core.client.FAR_API_URL",
    "فار_سيرتش_كور_كلينت_رابيدابي_HOST": "far_search_core.client.RAPIDAPI_HOST",
    "فار_سيرتش_كور_كلينت_رابيدابي_URL": "far_search_core.client.RAPIDAPI_URL",
}

IMPORT_MODULES = ['far_search_core', 'far_search_core.client', 'far_search_core.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:far_search_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAR_SEARCH_HELP = [
    "# far_search - مكتبة far_search_core للغة APL",
]

_FAR_SEARCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _far_search_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAR_SEARCH_CONSTS:
        return FAR_SEARCH_CONSTS[word]
    if word in FAR_SEARCH_FUNCS:
        return FAR_SEARCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAR_SEARCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAR_SEARCH_TOKEN.sub(_far_search_replace, text)
