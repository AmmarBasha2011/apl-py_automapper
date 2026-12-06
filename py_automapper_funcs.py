"""مولّد تلقائياً — مكتبة py_automapper لـ APL.

مكتبة automapper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية automapper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_AUTOMAPPER_FUNCS = {
    "اوتومابير_مابير_ينيتياليزير_إنشاء_مابير": "automapper.mapper_initializer.create_mapper",
    "اوتومابير_وتيلس_هل_بريميتيف": "automapper.utils.is_primitive",
    "اوتومابير_وتيلس_هل_تسلسل": "automapper.utils.is_sequence",
    "اوتومابير_وتيلس_هل_ديكتيوناري": "automapper.utils.is_dictionary",
    "اوتومابير_وتيلس_هل_سوبسكريبتابل": "automapper.utils.is_subscriptable",
    "اوتومابير_وتيلس_هل_ينوم": "automapper.utils.is_enum",
    "اوتومابير_وتيلس_وبجيكت_يحتوي": "automapper.utils.object_contains",
    "اوتومابير_يكستينسيونس_افتراضي_مدّد": "automapper.extensions.default.extend",
    "اوتومابير_يكستينسيونس_بيدانتيك_سبيك_فونكتيون": "automapper.extensions.pydantic.spec_function",
    "اوتومابير_يكستينسيونس_بيدانتيك_مدّد": "automapper.extensions.pydantic.extend",
    "اوتومابير_يكستينسيونس_سقلالتشيمي_سبيك_فونكتيون": "automapper.extensions.sqlalchemy.spec_function",
    "اوتومابير_يكستينسيونس_سقلالتشيمي_سقلالتشيمي_سبيك_ديسيد": "automapper.extensions.sqlalchemy.sqlalchemy_spec_decide",
    "اوتومابير_يكستينسيونس_سقلالتشيمي_مدّد": "automapper.extensions.sqlalchemy.extend",
    "اوتومابير_يكسيبتيونس_دوبليكاتيد_ريجيستراتيون_خطأ": "automapper.exceptions.DuplicatedRegistrationError",
    "اوتومابير_يكسيبتيونس_سيركولار_ريفيرينك_خطأ": "automapper.exceptions.CircularReferenceError",
    "اوتومابير_يكسيبتيونس_مابينج_خطأ": "automapper.exceptions.MappingError",
}

PY_AUTOMAPPER_CONSTS = {
}

IMPORT_MODULES = ['automapper', 'automapper.exceptions', 'automapper.extensions.default', 'automapper.extensions.pydantic', 'automapper.extensions.sqlalchemy', 'automapper.mapper', 'automapper.mapper_initializer', 'automapper.utils']
IMPORT_CHECK = r"(?<![\w.])(?:automapper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_AUTOMAPPER_HELP = [
    "# py_automapper - مكتبة automapper للغة APL",
]

_PY_AUTOMAPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_automapper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_AUTOMAPPER_CONSTS:
        return PY_AUTOMAPPER_CONSTS[word]
    if word in PY_AUTOMAPPER_FUNCS:
        return PY_AUTOMAPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_AUTOMAPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_AUTOMAPPER_TOKEN.sub(_py_automapper_replace, text)
