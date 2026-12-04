"""مولّد تلقائياً — مكتبة mkdocs_monorepo_plugin لـ APL.

مكتبة mkdocs_monorepo_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_monorepo_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_MONOREPO_PLUGIN_FUNCS = {
    "مكدوكس_مونوريبو_بلوجين_بارسير_بارسير": "mkdocs_monorepo_plugin.parser.Parser",
    "مكدوكس_مونوريبو_بلوجين_بارسير_بارسير_جلب_ريسولفيد_باثس": "mkdocs_monorepo_plugin.parser.Parser.getResolvedPaths",
    "مكدوكس_مونوريبو_بلوجين_بارسير_بارسير_ريسولف": "mkdocs_monorepo_plugin.parser.Parser.resolve",
    "مكدوكس_مونوريبو_بلوجين_بارسير_تضمين_ناف_لودير": "mkdocs_monorepo_plugin.parser.IncludeNavLoader",
    "مكدوكس_مونوريبو_بلوجين_بارسير_تضمين_ناف_لودير_اقرأ": "mkdocs_monorepo_plugin.parser.IncludeNavLoader.read",
    "مكدوكس_مونوريبو_بلوجين_بارسير_تضمين_ناف_لودير_جلب_ابس_ناف_مسار": "mkdocs_monorepo_plugin.parser.IncludeNavLoader.getAbsNavPath",
    "مكدوكس_مونوريبو_بلوجين_بارسير_تضمين_ناف_لودير_جلب_الياس": "mkdocs_monorepo_plugin.parser.IncludeNavLoader.getAlias",
    "مكدوكس_مونوريبو_بلوجين_بارسير_تضمين_ناف_لودير_جلب_دوكس_دير": "mkdocs_monorepo_plugin.parser.IncludeNavLoader.getDocsDir",
    "مكدوكس_مونوريبو_بلوجين_بارسير_تضمين_ناف_لودير_جلب_ناف": "mkdocs_monorepo_plugin.parser.IncludeNavLoader.getNav",
    "مكدوكس_مونوريبو_بلوجين_بلوجين_مونوريبو_بلوجين": "mkdocs_monorepo_plugin.plugin.MonorepoPlugin",
    "مكدوكس_مونوريبو_بلوجين_بلوجين_مونوريبو_بلوجين_بوست_بويلد": "mkdocs_monorepo_plugin.plugin.MonorepoPlugin.post_build",
    "مكدوكس_مونوريبو_بلوجين_بلوجين_مونوريبو_بلوجين_عند_إعداد": "mkdocs_monorepo_plugin.plugin.MonorepoPlugin.on_config",
    "مكدوكس_مونوريبو_بلوجين_بلوجين_مونوريبو_بلوجين_عند_بر_باج": "mkdocs_monorepo_plugin.plugin.MonorepoPlugin.on_pre_page",
    "مكدوكس_مونوريبو_بلوجين_بلوجين_مونوريبو_بلوجين_عند_سيرف": "mkdocs_monorepo_plugin.plugin.MonorepoPlugin.on_serve",
    "مكدوكس_مونوريبو_بلوجين_ميرجير_ميرجير": "mkdocs_monorepo_plugin.merger.Merger",
    "مكدوكس_مونوريبو_بلوجين_ميرجير_ميرجير_ألحق": "mkdocs_monorepo_plugin.merger.Merger.append",
    "مكدوكس_مونوريبو_بلوجين_ميرجير_ميرجير_جلب_فيليس_ساورك_فولدير": "mkdocs_monorepo_plugin.merger.Merger.getFilesSourceFolder",
    "مكدوكس_مونوريبو_بلوجين_ميرجير_ميرجير_كلينوب": "mkdocs_monorepo_plugin.merger.Merger.cleanup",
    "مكدوكس_مونوريبو_بلوجين_ميرجير_ميرجير_ميرج": "mkdocs_monorepo_plugin.merger.Merger.merge",
    "مكدوكس_مونوريبو_بلوجين_يديت_وري_ضبط_يديت_ورل": "mkdocs_monorepo_plugin.edit_uri.set_edit_url",
    "مكدوكس_مونوريبو_بلوجين_يديت_وري_يديت_ورل": "mkdocs_monorepo_plugin.edit_uri.EditUrl",
    "مكدوكس_مونوريبو_بلوجين_يديت_وري_يديت_ورل_بويلد": "mkdocs_monorepo_plugin.edit_uri.EditUrl.build",
}

MKDOCS_MONOREPO_PLUGIN_CONSTS = {
    "مكدوكس_مونوريبو_بلوجين_بارسير_تضمين_ستاتيمينت": "mkdocs_monorepo_plugin.parser.INCLUDE_STATEMENT",
    "مكدوكس_مونوريبو_بلوجين_بارسير_ويلدكارد_تضمين_ستاتيمينت": "mkdocs_monorepo_plugin.parser.WILDCARD_INCLUDE_STATEMENT",
}

IMPORT_MODULES = ['mkdocs_monorepo_plugin', 'mkdocs_monorepo_plugin.edit_uri', 'mkdocs_monorepo_plugin.merger', 'mkdocs_monorepo_plugin.parser', 'mkdocs_monorepo_plugin.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_monorepo_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_MONOREPO_PLUGIN_HELP = [
    "# mkdocs_monorepo_plugin - مكتبة mkdocs_monorepo_plugin للغة APL",
]

_MKDOCS_MONOREPO_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_monorepo_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_MONOREPO_PLUGIN_CONSTS:
        return MKDOCS_MONOREPO_PLUGIN_CONSTS[word]
    if word in MKDOCS_MONOREPO_PLUGIN_FUNCS:
        return MKDOCS_MONOREPO_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_MONOREPO_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_MONOREPO_PLUGIN_TOKEN.sub(_mkdocs_monorepo_plugin_replace, text)
