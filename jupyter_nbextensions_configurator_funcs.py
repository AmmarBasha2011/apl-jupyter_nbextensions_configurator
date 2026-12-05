"""مولّد تلقائياً — مكتبة jupyter_nbextensions_configurator لـ APL.

مكتبة jupyter_nbextensions_configurator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_nbextensions_configurator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_NBEXTENSIONS_CONFIGURATOR_FUNCS = {
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_NB_يكستينسيون_هاندلير_JSON": "jupyter_nbextensions_configurator.NBExtensionHandlerJSON",
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_NB_يكستينسيون_هاندلير_JSON_جلب": "jupyter_nbextensions_configurator.NBExtensionHandlerJSON.get",
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_NB_يكستينسيون_هاندلير_باج": "jupyter_nbextensions_configurator.NBExtensionHandlerPage",
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_NB_يكستينسيون_هاندلير_باج_جلب": "jupyter_nbextensions_configurator.NBExtensionHandlerPage.get",
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_جسون_يرورس": "jupyter_nbextensions_configurator.json_errors",
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_جلب_كونفيجورابل_نبيكستينسيونس": "jupyter_nbextensions_configurator.get_configurable_nbextensions",
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_حمّل_جوبيتير_سيرفير_يكستينسيون": "jupyter_nbextensions_configurator.load_jupyter_server_extension",
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_ريندير_يكستينسيون_هاندلير": "jupyter_nbextensions_configurator.RenderExtensionHandler",
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_ريندير_يكستينسيون_هاندلير_جلب": "jupyter_nbextensions_configurator.RenderExtensionHandler.get",
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_كونفيجوراتور_لوجير": "jupyter_nbextensions_configurator.ConfiguratorLogger",
    "جوبيتير_نبيكستينسيونس_كونفيجوراتور_كونفيجوراتور_لوجير_بروسيس": "jupyter_nbextensions_configurator.ConfiguratorLogger.process",
}

JUPYTER_NBEXTENSIONS_CONFIGURATOR_CONSTS = {
}

IMPORT_MODULES = ['jupyter_nbextensions_configurator']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_nbextensions_configurator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_NBEXTENSIONS_CONFIGURATOR_HELP = [
    "# jupyter_nbextensions_configurator - مكتبة jupyter_nbextensions_configurator للغة APL",
]

_JUPYTER_NBEXTENSIONS_CONFIGURATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_nbextensions_configurator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_NBEXTENSIONS_CONFIGURATOR_CONSTS:
        return JUPYTER_NBEXTENSIONS_CONFIGURATOR_CONSTS[word]
    if word in JUPYTER_NBEXTENSIONS_CONFIGURATOR_FUNCS:
        return JUPYTER_NBEXTENSIONS_CONFIGURATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_NBEXTENSIONS_CONFIGURATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_NBEXTENSIONS_CONFIGURATOR_TOKEN.sub(_jupyter_nbextensions_configurator_replace, text)
