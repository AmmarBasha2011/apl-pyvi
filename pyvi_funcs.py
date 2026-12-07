"""مولّد تلقائياً — مكتبة pyvi لـ APL.

مكتبة pyvi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyvi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVI_FUNCS = {
    "بيفي_في_بوس_تاجير_بوستاجينج": "pyvi.ViPosTagger.postagging",
    "بيفي_في_بوس_تاجير_بوستاجينج_توكينس": "pyvi.ViPosTagger.postagging_tokens",
    "بيفي_في_بوس_تاجير_في_بوس_تاجير": "pyvi.ViPosTagger.ViPosTagger",
    "بيفي_في_بوس_تاجير_في_بوس_تاجير_بوستاجينج": "pyvi.ViPosTagger.ViPosTagger.postagging",
    "بيفي_في_بوس_تاجير_في_بوس_تاجير_بوستاجينج_توكينس": "pyvi.ViPosTagger.ViPosTagger.postagging_tokens",
    "بيفي_في_بوس_تاجير_في_بوس_تاجير_سينت_2_فيتوريس": "pyvi.ViPosTagger.ViPosTagger.sent2features",
    "بيفي_في_بوس_تاجير_في_بوس_تاجير_كلمة_2_فيتوريس": "pyvi.ViPosTagger.ViPosTagger.word2features",
    "بيفي_في_توكينيزير_توكينيز": "pyvi.ViTokenizer.tokenize",
    "بيفي_في_توكينيزير_سباسي_توكينيز": "pyvi.ViTokenizer.spacy_tokenize",
    "بيفي_في_توكينيزير_في_توكينيزير": "pyvi.ViTokenizer.ViTokenizer",
    "بيفي_في_توكينيزير_في_توكينيزير_توكينيز": "pyvi.ViTokenizer.ViTokenizer.tokenize",
    "بيفي_في_توكينيزير_في_توكينيزير_سباسي_توكينيز": "pyvi.ViTokenizer.ViTokenizer.spacy_tokenize",
    "بيفي_في_توكينيزير_في_توكينيزير_سيلابيليز": "pyvi.ViTokenizer.ViTokenizer.sylabelize",
    "بيفي_في_توكينيزير_في_توكينيزير_سينت_2_فيتوريس": "pyvi.ViTokenizer.ViTokenizer.sent2features",
    "بيفي_في_توكينيزير_في_توكينيزير_كلمة_2_فيتوريس": "pyvi.ViTokenizer.ViTokenizer.word2features",
    "بيفي_في_دياك_أضف_اكسينتس": "pyvi.ViDiac.add_accents",
    "بيفي_في_دياك_في_دياك": "pyvi.ViDiac.ViDiac",
    "بيفي_في_دياك_في_دياك_بريبار_بيانات": "pyvi.ViDiac.ViDiac.prepare_data",
    "بيفي_في_دياك_في_دياك_دويت": "pyvi.ViDiac.ViDiac.doit",
    "بيفي_في_دياك_في_دياك_سينت_2_فيتوريس": "pyvi.ViDiac.ViDiac.sent2features",
    "بيفي_في_دياك_في_دياك_كلمة_2_فيتوريس": "pyvi.ViDiac.ViDiac.word2features",
    "بيفي_في_وتيلس_أضف_اكسينتس": "pyvi.ViUtils.add_accents",
    "بيفي_في_وتيلس_احذف_اكسينتس": "pyvi.ViUtils.remove_accents",
}

PYVI_CONSTS = {
}

IMPORT_MODULES = ['pyvi', 'pyvi.ViDiac', 'pyvi.ViPosTagger', 'pyvi.ViTokenizer', 'pyvi.ViUtils']
IMPORT_CHECK = r"(?<![\w.])(?:pyvi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVI_HELP = [
    "# pyvi - مكتبة pyvi للغة APL",
]

_PYVI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyvi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVI_CONSTS:
        return PYVI_CONSTS[word]
    if word in PYVI_FUNCS:
        return PYVI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVI_TOKEN.sub(_pyvi_replace, text)
