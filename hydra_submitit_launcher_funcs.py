"""مولّد تلقائياً — مكتبة hydra_submitit_launcher لـ APL.

مكتبة hydra_plugins للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hydra_plugins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HYDRA_SUBMITIT_LAUNCHER_FUNCS = {
    "هيدرا_بلوجينس_هيدرا_سوبميتيت_لاونتشير_إعداد_أساس_كويوي_كونف": "hydra_plugins.hydra_submitit_launcher.config.BaseQueueConf",
    "هيدرا_بلوجينس_هيدرا_سوبميتيت_لاونتشير_إعداد_سلورم_كويوي_كونف": "hydra_plugins.hydra_submitit_launcher.config.SlurmQueueConf",
    "هيدرا_بلوجينس_هيدرا_سوبميتيت_لاونتشير_إعداد_لوكال_كويوي_كونف": "hydra_plugins.hydra_submitit_launcher.config.LocalQueueConf",
    "هيدرا_بلوجينس_هيدرا_سوبميتيت_لاونتشير_سوبميتيت_لاونتشير_أساس_سوبميتيت_لاونتشير": "hydra_plugins.hydra_submitit_launcher.submitit_launcher.BaseSubmititLauncher",
    "هيدرا_بلوجينس_هيدرا_سوبميتيت_لاونتشير_سوبميتيت_لاونتشير_أساس_سوبميتيت_لاونتشير_تشيكبوينت": "hydra_plugins.hydra_submitit_launcher.submitit_launcher.BaseSubmititLauncher.checkpoint",
    "هيدرا_بلوجينس_هيدرا_سوبميتيت_لاونتشير_سوبميتيت_لاونتشير_أساس_سوبميتيت_لاونتشير_سيتوب": "hydra_plugins.hydra_submitit_launcher.submitit_launcher.BaseSubmititLauncher.setup",
    "هيدرا_بلوجينس_هيدرا_سوبميتيت_لاونتشير_سوبميتيت_لاونتشير_أساس_سوبميتيت_لاونتشير_لاونتش": "hydra_plugins.hydra_submitit_launcher.submitit_launcher.BaseSubmititLauncher.launch",
    "هيدرا_بلوجينس_هيدرا_سوبميتيت_لاونتشير_سوبميتيت_لاونتشير_سلورم_لاونتشير": "hydra_plugins.hydra_submitit_launcher.submitit_launcher.SlurmLauncher",
    "هيدرا_بلوجينس_هيدرا_سوبميتيت_لاونتشير_سوبميتيت_لاونتشير_لوكال_لاونتشير": "hydra_plugins.hydra_submitit_launcher.submitit_launcher.LocalLauncher",
}

HYDRA_SUBMITIT_LAUNCHER_CONSTS = {
}

IMPORT_MODULES = ['hydra_plugins', 'hydra_plugins.hydra_submitit_launcher.config', 'hydra_plugins.hydra_submitit_launcher.submitit_launcher']
IMPORT_CHECK = r"(?<![\w.])(?:hydra_plugins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HYDRA_SUBMITIT_LAUNCHER_HELP = [
    "# hydra_submitit_launcher - مكتبة hydra_plugins للغة APL",
]

_HYDRA_SUBMITIT_LAUNCHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hydra_submitit_launcher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HYDRA_SUBMITIT_LAUNCHER_CONSTS:
        return HYDRA_SUBMITIT_LAUNCHER_CONSTS[word]
    if word in HYDRA_SUBMITIT_LAUNCHER_FUNCS:
        return HYDRA_SUBMITIT_LAUNCHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HYDRA_SUBMITIT_LAUNCHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HYDRA_SUBMITIT_LAUNCHER_TOKEN.sub(_hydra_submitit_launcher_replace, text)
