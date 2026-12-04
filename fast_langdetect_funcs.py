"""مولّد تلقائياً — مكتبة fast_langdetect لـ APL.

مكتبة fast_langdetect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fast_langdetect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAST_LANGDETECT_FUNCS = {
    "فاست_لانجديتيكت_ديتيكت_لانجواج": "fast_langdetect.detect_language",
    "فاست_لانجديتيكت_هل_جابانيس": "fast_langdetect.is_japanese",
    "فاست_لانجديتيكت_ينفير_ديتيكت": "fast_langdetect.infer.detect",
    "فاست_لانجديتيكت_ينفير_فاست_لانجديتيكت_خطأ": "fast_langdetect.infer.FastLangdetectError",
    "فاست_لانجديتيكت_ينفير_لانج_ديتيكت_إعداد": "fast_langdetect.infer.LangDetectConfig",
    "فاست_لانجديتيكت_ينفير_لانج_ديتيكتور": "fast_langdetect.infer.LangDetector",
    "فاست_لانجديتيكت_ينفير_لانج_ديتيكتور_ديتيكت": "fast_langdetect.infer.LangDetector.detect",
    "فاست_لانجديتيكت_ينفير_موديل_حمّل_خطأ": "fast_langdetect.infer.ModelLoadError",
    "فاست_لانجديتيكت_ينفير_موديل_دونلودير": "fast_langdetect.infer.ModelDownloader",
    "فاست_لانجديتيكت_ينفير_موديل_دونلودير_دونلود": "fast_langdetect.infer.ModelDownloader.download",
    "فاست_لانجديتيكت_ينفير_موديل_لودير": "fast_langdetect.infer.ModelLoader",
    "فاست_لانجديتيكت_ينفير_موديل_لودير_حمّل_لوكال": "fast_langdetect.infer.ModelLoader.load_local",
    "فاست_لانجديتيكت_ينفير_موديل_لودير_حمّل_ويث_دونلود": "fast_langdetect.infer.ModelLoader.load_with_download",
}

FAST_LANGDETECT_CONSTS = {
    "فاست_لانجديتيكت_ينفير_CACHE_ديريكتوري": "fast_langdetect.infer.CACHE_DIRECTORY",
    "فاست_لانجديتيكت_ينفير_افتراضي_فاستيكست_LARGE_MODEL_URL": "fast_langdetect.infer.DEFAULT_FASTTEXT_LARGE_MODEL_URL",
    "فاست_لانجديتيكت_ينفير_فاستيكست_LARGE_MODEL_MD5": "fast_langdetect.infer.FASTTEXT_LARGE_MODEL_MD5",
    "فاست_لانجديتيكت_ينفير_فاستيكست_LARGE_MODEL_NAME": "fast_langdetect.infer.FASTTEXT_LARGE_MODEL_NAME",
    "فاست_لانجديتيكت_ينفير_فاستيكست_LARGE_MODEL_ميرور_URL": "fast_langdetect.infer.FASTTEXT_LARGE_MODEL_MIRROR_URL",
    "فاست_لانجديتيكت_ينفير_لانج_ديتيكتور_فيريفي_فاستيكست_LARGE_MODEL": "fast_langdetect.infer.LangDetector.VERIFY_FASTTEXT_LARGE_MODEL",
}

IMPORT_MODULES = ['fast_langdetect', 'fast_langdetect.infer']
IMPORT_CHECK = r"(?<![\w.])(?:fast_langdetect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAST_LANGDETECT_HELP = [
    "# fast_langdetect - مكتبة fast_langdetect للغة APL",
]

_FAST_LANGDETECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fast_langdetect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAST_LANGDETECT_CONSTS:
        return FAST_LANGDETECT_CONSTS[word]
    if word in FAST_LANGDETECT_FUNCS:
        return FAST_LANGDETECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAST_LANGDETECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAST_LANGDETECT_TOKEN.sub(_fast_langdetect_replace, text)
