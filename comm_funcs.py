"""مولّد تلقائياً — مكتبة comm لـ APL.

مكتبة comm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية comm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMM_FUNCS = {
    "كوم_أساس_كوم_أساس_كوم": "comm.base_comm.BaseComm",
    "كوم_أساس_كوم_أساس_كوم_أغلق": "comm.base_comm.BaseComm.close",
    "كوم_أساس_كوم_أساس_كوم_افتح": "comm.base_comm.BaseComm.open",
    "كوم_أساس_كوم_أساس_كوم_بوبليش_مسج": "comm.base_comm.BaseComm.publish_msg",
    "كوم_أساس_كوم_أساس_كوم_سيند": "comm.base_comm.BaseComm.send",
    "كوم_أساس_كوم_أساس_كوم_عند_أغلق": "comm.base_comm.BaseComm.on_close",
    "كوم_أساس_كوم_أساس_كوم_عند_مسج": "comm.base_comm.BaseComm.on_msg",
    "كوم_أساس_كوم_أساس_كوم_هاندل_أغلق": "comm.base_comm.BaseComm.handle_close",
    "كوم_أساس_كوم_أساس_كوم_هاندل_مسج": "comm.base_comm.BaseComm.handle_msg",
    "كوم_أساس_كوم_كوم_ماناجير": "comm.base_comm.CommManager",
    "كوم_أساس_كوم_كوم_ماناجير_جلب_كوم": "comm.base_comm.CommManager.get_comm",
    "كوم_أساس_كوم_كوم_ماناجير_ريجيستير_تارجيت": "comm.base_comm.CommManager.register_target",
    "كوم_أساس_كوم_كوم_ماناجير_ريجيستير_كوم": "comm.base_comm.CommManager.register_comm",
    "كوم_أساس_كوم_كوم_ماناجير_كوم_أغلق": "comm.base_comm.CommManager.comm_close",
    "كوم_أساس_كوم_كوم_ماناجير_كوم_افتح": "comm.base_comm.CommManager.comm_open",
    "كوم_أساس_كوم_كوم_ماناجير_كوم_مسج": "comm.base_comm.CommManager.comm_msg",
    "كوم_أساس_كوم_كوم_ماناجير_ونريجيستير_تارجيت": "comm.base_comm.CommManager.unregister_target",
    "كوم_أساس_كوم_كوم_ماناجير_ونريجيستير_كوم": "comm.base_comm.CommManager.unregister_comm",
    "كوم_دومي_كوم": "comm.DummyComm",
    "كوم_دومي_كوم_بوبليش_مسج": "comm.DummyComm.publish_msg",
}

COMM_CONSTS = {
}

IMPORT_MODULES = ['comm', 'comm.base_comm']
IMPORT_CHECK = r"(?<![\w.])(?:comm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMM_HELP = [
    "# comm - مكتبة comm للغة APL",
]

_COMM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _comm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMM_CONSTS:
        return COMM_CONSTS[word]
    if word in COMM_FUNCS:
        return COMM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMM_TOKEN.sub(_comm_replace, text)
