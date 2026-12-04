"""مولّد تلقائياً — مكتبة crypto لـ APL.

مكتبة crypto للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crypto، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRYPTO_FUNCS = {
    "كريبتو_اب_مين": "crypto.app.main",
    "كريبتو_ديكريبتوب_مين": "crypto.decryptoapp.main",
    "كريبتو_ليبراري_باكاج_احذف_تار_فيليس": "crypto.library.package.remove_tar_files",
    "كريبتو_ليبراري_باكاج_جينيرات_تار_فيليس": "crypto.library.package.generate_tar_files",
    "كريبتو_ليبراري_كريبتور_كريبتور": "crypto.library.cryptor.Cryptor",
    "كريبتو_ليبراري_كريبتور_كريبتور_كلينوب": "crypto.library.cryptor.Cryptor.cleanup",
    "كريبتو_ليبراري_كريبتور_كريبتور_ينكريبت_فيليس": "crypto.library.cryptor.Cryptor.encrypt_files",
    "كريبتو_ليبراري_كريبتور_كريبتور_ينكريبت_ملف": "crypto.library.cryptor.Cryptor.encrypt_file",
    "كريبتو_ليبراري_هاش_جينيرات_هاش": "crypto.library.hash.generate_hash",
}

CRYPTO_CONSTS = {
}

IMPORT_MODULES = ['crypto', 'crypto.app', 'crypto.decryptoapp', 'crypto.library.cryptor', 'crypto.library.hash', 'crypto.library.package']
IMPORT_CHECK = r"(?<![\w.])(?:crypto)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRYPTO_HELP = [
    "# crypto - مكتبة crypto للغة APL",
]

_CRYPTO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crypto_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRYPTO_CONSTS:
        return CRYPTO_CONSTS[word]
    if word in CRYPTO_FUNCS:
        return CRYPTO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRYPTO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRYPTO_TOKEN.sub(_crypto_replace, text)
