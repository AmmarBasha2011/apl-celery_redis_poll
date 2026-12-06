"""مولّد تلقائياً — مكتبة celery_redis_poll لـ APL.

مكتبة celery_redis_poll_backend للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية celery_redis_poll_backend، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CELERY_REDIS_POLL_FUNCS = {
    "سيليري_ريديس_بول_باكيند_باكيند_بولينج_ريديس_باكيند": "celery_redis_poll_backend.backend.PollingRedisBackend",
    "سيليري_ريديس_بول_باكيند_باكيند_بولينج_ريديس_باكيند_عند_تاسك_استدعاء": "celery_redis_poll_backend.backend.PollingRedisBackend.on_task_call",
    "سيليري_ريديس_بول_باكيند_باكيند_بولينج_ريديس_كلوستير_باكيند": "celery_redis_poll_backend.backend.PollingRedisClusterBackend",
    "سيليري_ريديس_بول_باكيند_باكيند_تشوس_باكيند": "celery_redis_poll_backend.backend.choose_backend",
    "سيليري_ريديس_بول_باكيند_باكيند_تشوس_ريديس_باكيند": "celery_redis_poll_backend.backend.choose_redis_backend",
    "سيليري_ريديس_بول_باكيند_باكيند_تشوس_ريديس_باكيند_2": "celery_redis_poll_backend.backend.choose_rediss_backend",
}

CELERY_REDIS_POLL_CONSTS = {
}

IMPORT_MODULES = ['celery_redis_poll_backend', 'celery_redis_poll_backend.backend']
IMPORT_CHECK = r"(?<![\w.])(?:celery_redis_poll_backend)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CELERY_REDIS_POLL_HELP = [
    "# celery_redis_poll - مكتبة celery_redis_poll_backend للغة APL",
]

_CELERY_REDIS_POLL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _celery_redis_poll_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CELERY_REDIS_POLL_CONSTS:
        return CELERY_REDIS_POLL_CONSTS[word]
    if word in CELERY_REDIS_POLL_FUNCS:
        return CELERY_REDIS_POLL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CELERY_REDIS_POLL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CELERY_REDIS_POLL_TOKEN.sub(_celery_redis_poll_replace, text)
