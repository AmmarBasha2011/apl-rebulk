"""مولّد تلقائياً — مكتبة rebulk لـ APL.

مكتبة rebulk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rebulk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REBULK_FUNCS = {
    "ريبولك_باتيرن_أساس_باتيرن": "rebulk.pattern.BasePattern",
    "ريبولك_باتيرن_أساس_باتيرن_مطابقات": "rebulk.pattern.BasePattern.matches",
    "ريبولك_باتيرن_باتيرن": "rebulk.pattern.Pattern",
    "ريبولك_باتيرن_باتيرن_مطابقات": "rebulk.pattern.Pattern.matches",
    "ريبولك_باتيرن_ري_باتيرن": "rebulk.pattern.RePattern",
    "ريبولك_باتيرن_صفّي_طابق_كوارجس": "rebulk.pattern.filter_match_kwargs",
    "ريبولك_باتيرن_فونكتيونال_باتيرن": "rebulk.pattern.FunctionalPattern",
    "ريبولك_باتيرن_نص_باتيرن": "rebulk.pattern.StringPattern",
    "ريبولك_بروسيسورس_بريفات_ريموفير": "rebulk.processors.PrivateRemover",
    "ريبولك_بروسيسورس_بريفات_ريموفير_وهين": "rebulk.processors.PrivateRemover.when",
    "ريبولك_بروسيسورس_كونفليكت_سولفير": "rebulk.processors.ConflictSolver",
    "ريبولك_بروسيسورس_كونفليكت_سولفير_وهين": "rebulk.processors.ConflictSolver.when",
    "ريبولك_بويلدير_باتيرن_فاكتوري": "rebulk.builder.PatternFactory",
    "ريبولك_بويلدير_باتيرن_فاكتوري_بويلد_ري": "rebulk.builder.PatternFactory.build_re",
    "ريبولك_بويلدير_باتيرن_فاكتوري_بويلد_سلسلة": "rebulk.builder.PatternFactory.build_chain",
    "ريبولك_بويلدير_باتيرن_فاكتوري_بويلد_فونكتيونال": "rebulk.builder.PatternFactory.build_functional",
    "ريبولك_بويلدير_باتيرن_فاكتوري_بويلد_نص": "rebulk.builder.PatternFactory.build_string",
    "ريبولك_بويلدير_باتيرن_فاكتوري_ديفاولتس": "rebulk.builder.PatternFactory.defaults",
    "ريبولك_بويلدير_باتيرن_فاكتوري_ديكلار_مفاتيح": "rebulk.builder.PatternFactory.declare_keys",
    "ريبولك_بويلدير_باتيرن_فاكتوري_ريجيكس_ديفاولتس": "rebulk.builder.PatternFactory.regex_defaults",
    "ريبولك_بويلدير_باتيرن_فاكتوري_سلسلة_ديفاولتس": "rebulk.builder.PatternFactory.chain_defaults",
    "ريبولك_بويلدير_باتيرن_فاكتوري_فونكتيونال_ديفاولتس": "rebulk.builder.PatternFactory.functional_defaults",
    "ريبولك_بويلدير_باتيرن_فاكتوري_نص_ديفاولتس": "rebulk.builder.PatternFactory.string_defaults",
    "ريبولك_بويلدير_بويلدير": "rebulk.builder.Builder",
    "ريبولك_بويلدير_بويلدير_باتيرن": "rebulk.builder.Builder.pattern",
    "ريبولك_بويلدير_بويلدير_ريجيكس": "rebulk.builder.Builder.regex",
    "ريبولك_بويلدير_بويلدير_ريسيت": "rebulk.builder.Builder.reset",
    "ريبولك_بويلدير_بويلدير_سلسلة": "rebulk.builder.Builder.chain",
    "ريبولك_بويلدير_بويلدير_فونكتيونال": "rebulk.builder.Builder.functional",
    "ريبولك_بويلدير_بويلدير_نص": "rebulk.builder.Builder.string",
    "ريبولك_بويلدير_سلسلة_بويلدير": "rebulk.builder.ChainBuilder",
    "ريبولك_بويلدير_سلسلة_بويلدير_أغلق": "rebulk.builder.ChainBuilder.close",
    "ريبولك_بويلدير_سلسلة_بويلدير_ريجيكس": "rebulk.builder.ChainBuilder.regex",
    "ريبولك_بويلدير_سلسلة_بويلدير_سلسلة": "rebulk.builder.ChainBuilder.chain",
    "ريبولك_بويلدير_سلسلة_بويلدير_فونكتيونال": "rebulk.builder.ChainBuilder.functional",
    "ريبولك_بويلدير_سلسلة_بويلدير_نص": "rebulk.builder.ChainBuilder.string",
    "ريبولك_بويلدير_وفيريديس": "rebulk.builder.overrides",
    "ريبولك_توبوسورت_توبوسورت": "rebulk.toposort.toposort",
    "ريبولك_توبوسورت_توبوسورت_سطّح": "rebulk.toposort.toposort_flatten",
    "ريبولك_توبوسورت_سيكليك_ديبيندينسي": "rebulk.toposort.CyclicDependency",
    "ريبولك_ديبوج_ديفينيد_عند": "rebulk.debug.defined_at",
    "ريبولك_ديبوج_فرام": "rebulk.debug.Frame",
    "ريبولك_روليس_ألحق_تاجس": "rebulk.rules.AppendTags",
    "ريبولك_روليس_ألحق_تاجس_ثين": "rebulk.rules.AppendTags.then",
    "ريبولك_روليس_ألحق_طابق": "rebulk.rules.AppendMatch",
    "ريبولك_روليس_ألحق_طابق_ثين": "rebulk.rules.AppendMatch.then",
    "ريبولك_روليس_احذف_تاجس": "rebulk.rules.RemoveTags",
    "ريبولك_روليس_احذف_تاجس_ثين": "rebulk.rules.RemoveTags.then",
    "ريبولك_روليس_احذف_طابق": "rebulk.rules.RemoveMatch",
    "ريبولك_روليس_احذف_طابق_ثين": "rebulk.rules.RemoveMatch.then",
    "ريبولك_روليس_توبوسورت_روليس": "rebulk.rules.toposort_rules",
    "ريبولك_روليس_رول": "rebulk.rules.Rule",
    "ريبولك_روليس_رول_ثين": "rebulk.rules.Rule.then",
    "ريبولك_روليس_روليس": "rebulk.rules.Rules",
    "ريبولك_روليس_روليس_حمّل": "rebulk.rules.Rules.load",
    "ريبولك_روليس_روليس_حمّل_كلاس": "rebulk.rules.Rules.load_class",
    "ريبولك_روليس_روليس_حمّل_مودول": "rebulk.rules.Rules.load_module",
    "ريبولك_روليس_روليس_يكسيكوت_كل_روليس": "rebulk.rules.Rules.execute_all_rules",
    "ريبولك_روليس_رينام_طابق": "rebulk.rules.RenameMatch",
    "ريبولك_روليس_رينام_طابق_ثين": "rebulk.rules.RenameMatch.then",
    "ريبولك_روليس_شرط": "rebulk.rules.Condition",
    "ريبولك_روليس_شرط_وهين": "rebulk.rules.Condition.when",
    "ريبولك_روليس_كوستوم_رول": "rebulk.rules.CustomRule",
    "ريبولك_روليس_كوستوم_رول_ينابليد": "rebulk.rules.CustomRule.enabled",
    "ريبولك_روليس_كونسيكوينك": "rebulk.rules.Consequence",
    "ريبولك_روليس_كونسيكوينك_ثين": "rebulk.rules.Consequence.then",
    "ريبولك_روليس_يكسيكوت_رول": "rebulk.rules.execute_rule",
    "ريبولك_ريبولك_ريبولك": "rebulk.rebulk.Rebulk",
    "ريبولك_ريبولك_ريبولك_باتيرن": "rebulk.rebulk.Rebulk.pattern",
    "ريبولك_ريبولك_ريبولك_تشيك_مفاتيح": "rebulk.rebulk.Rebulk.check_keys",
    "ريبولك_ريبولك_ريبولك_روليس": "rebulk.rebulk.Rebulk.rules",
    "ريبولك_ريبولك_ريبولك_ريبولك": "rebulk.rebulk.Rebulk.rebulk",
    "ريبولك_ريبولك_ريبولك_مطابقات": "rebulk.rebulk.Rebulk.matches",
    "ريبولك_ريبولك_ريبولك_يفيكتيف_باتيرنس": "rebulk.rebulk.Rebulk.effective_patterns",
    "ريبولك_ريبولك_ريبولك_يفيكتيف_روليس": "rebulk.rebulk.Rebulk.effective_rules",
    "ريبولك_ريبولك_ريبولك_يفيكتيف_مفاتيح": "rebulk.rebulk.Rebulk.effective_keys",
    "ريبولك_سلسلة_سلسلة": "rebulk.chain.Chain",
    "ريبولك_سلسلة_سلسلة_جزء": "rebulk.chain.ChainPart",
    "ريبولك_سلسلة_سلسلة_جزء_أغلق": "rebulk.chain.ChainPart.close",
    "ريبولك_سلسلة_سلسلة_جزء_ريبيتير": "rebulk.chain.ChainPart.repeater",
    "ريبولك_سلسلة_سلسلة_جزء_ريجيكس": "rebulk.chain.ChainPart.regex",
    "ريبولك_سلسلة_سلسلة_جزء_سلسلة": "rebulk.chain.ChainPart.chain",
    "ريبولك_سلسلة_سلسلة_جزء_فونكتيونال": "rebulk.chain.ChainPart.functional",
    "ريبولك_سلسلة_سلسلة_جزء_مطابقات": "rebulk.chain.ChainPart.matches",
    "ريبولك_سلسلة_سلسلة_جزء_نص": "rebulk.chain.ChainPart.string",
    "ريبولك_سلسلة_سلسلة_جزء_هيدين": "rebulk.chain.ChainPart.hidden",
    "ريبولك_طابق_طابق": "rebulk.match.Match",
    "ريبولك_طابق_طابق_تاجيد": "rebulk.match.Match.tagged",
    "ريبولك_طابق_طابق_قسّم": "rebulk.match.Match.split",
    "ريبولك_طابق_طابق_كروب": "rebulk.match.Match.crop",
    "ريبولك_طابق_طابق_ناميد": "rebulk.match.Match.named",
    "ريبولك_طابق_ماركيرس": "rebulk.match.Markers",
    "ريبولك_طابق_مطابقات": "rebulk.match.Matches",
    "ريبولك_طابق_مطابقات_قاموس": "rebulk.match.MatchesDict",
    "ريبولك_فاليداتورس_الويس_صحيح": "rebulk.validators.allways_true",
    "ريبولك_فاليداتورس_تشارس_بعد": "rebulk.validators.chars_after",
    "ريبولك_فاليداتورس_تشارس_سوراوند": "rebulk.validators.chars_surround",
    "ريبولك_فاليداتورس_تشارس_قبل": "rebulk.validators.chars_before",
    "ريبولك_فاليداتورس_فاليداتورس": "rebulk.validators.validators",
    "ريبولك_فورماتيرس_افتراضي_فورماتير": "rebulk.formatters.default_formatter",
    "ريبولك_فورماتيرس_فورماتيرس": "rebulk.formatters.formatters",
    "ريبولك_لوس_ارجسبيك_ارجس": "rebulk.loose.argspec_args",
    "ريبولك_لوس_استدعاء": "rebulk.loose.call",
    "ريبولك_لوس_جيتفولارجسبيك": "rebulk.loose.getfullargspec",
    "ريبولك_لوس_صفّي_فهرس": "rebulk.loose.filter_index",
    "ريبولك_لوس_ضبط_ديفاولتس": "rebulk.loose.set_defaults",
    "ريبولك_لوس_فونكتيون_ارجس": "rebulk.loose.function_args",
    "ريبولك_لوس_كونستروكتور_ارجس": "rebulk.loose.constructor_args",
    "ريبولك_لوس_ينسور_قائمة": "rebulk.loose.ensure_list",
    "ريبولك_لوس_ينسور_قاموس": "rebulk.loose.ensure_dict",
    "ريبولك_مفتاح_مفتاح": "rebulk.key.Key",
    "ريبولك_وتيلس_جد_كل": "rebulk.utils.find_all",
    "ريبولك_وتيلس_جلب_أول_ديفينيد": "rebulk.utils.get_first_defined",
    "ريبولك_وتيلس_مدّد_ساف": "rebulk.utils.extend_safe",
    "ريبولك_وتيلس_هل_يتيرابل": "rebulk.utils.is_iterable",
    "ريبولك_وتيلس_يدينتيتي_ضبط": "rebulk.utils.IdentitySet",
    "ريبولك_وتيلس_يدينتيتي_ضبط_أضف": "rebulk.utils.IdentitySet.add",
    "ريبولك_وتيلس_يدينتيتي_ضبط_تجاهل": "rebulk.utils.IdentitySet.discard",
    "ريبولك_وتيلس_يدينتيتي_ضبط_حدّث": "rebulk.utils.IdentitySet.update",
    "ريبولك_ينتروسبيكتور_باتيرن_ديسكريبتيون": "rebulk.introspector.PatternDescription",
    "ريبولك_ينتروسبيكتور_ديسكريبتيون": "rebulk.introspector.Description",
    "ريبولك_ينتروسبيكتور_رول_ديسكريبتيون": "rebulk.introspector.RuleDescription",
    "ريبولك_ينتروسبيكتور_ينتروسبيكت": "rebulk.introspector.introspect",
    "ريبولك_ينتروسبيكتور_ينتروسبيكتيون": "rebulk.introspector.Introspection",
}

REBULK_CONSTS = {
    "ريبولك_POST_بروسيس": "rebulk.POST_PROCESS",
    "ريبولك_PRE_بروسيس": "rebulk.PRE_PROCESS",
    "ريبولك_REGEX_ينابليد": "rebulk.REGEX_ENABLED",
    "ريبولك_باتيرن_REGEX_ينابليد": "rebulk.pattern.REGEX_ENABLED",
    "ريبولك_باتيرن_TYPE_تشيكينج": "rebulk.pattern.TYPE_CHECKING",
    "ريبولك_بروسيسورس_POST_بروسيس": "rebulk.processors.POST_PROCESS",
    "ريبولك_بروسيسورس_PRE_بروسيس": "rebulk.processors.PRE_PROCESS",
    "ريبولك_بروسيسورس_TYPE_تشيكينج": "rebulk.processors.TYPE_CHECKING",
    "ريبولك_بروسيسورس_افتراضي": "rebulk.processors.DEFAULT",
    "ريبولك_بويلدير_TYPE_تشيكينج": "rebulk.builder.TYPE_CHECKING",
    "ريبولك_توبوسورت_TYPE_تشيكينج": "rebulk.toposort.TYPE_CHECKING",
    "ريبولك_ديبوج_CHECK_ديكلاريد_KEYS": "rebulk.debug.CHECK_DECLARED_KEYS",
    "ريبولك_ديبوج_DEBUG": "rebulk.debug.DEBUG",
    "ريبولك_ديبوج_LOG_LEVEL": "rebulk.debug.LOG_LEVEL",
    "ريبولك_ديبوج_TYPE_تشيكينج": "rebulk.debug.TYPE_CHECKING",
    "ريبولك_روليس_TYPE_تشيكينج": "rebulk.rules.TYPE_CHECKING",
    "ريبولك_ريبولك_TYPE_تشيكينج": "rebulk.rebulk.TYPE_CHECKING",
    "ريبولك_ريمودول_REGEX_ينابليد": "rebulk.remodule.REGEX_ENABLED",
    "ريبولك_سلسلة_TYPE_تشيكينج": "rebulk.chain.TYPE_CHECKING",
    "ريبولك_طابق_TYPE_تشيكينج": "rebulk.match.TYPE_CHECKING",
    "ريبولك_فاليداتورس_TYPE_تشيكينج": "rebulk.validators.TYPE_CHECKING",
    "ريبولك_فورماتيرس_TYPE_تشيكينج": "rebulk.formatters.TYPE_CHECKING",
    "ريبولك_لوس_TYPE_تشيكينج": "rebulk.loose.TYPE_CHECKING",
    "ريبولك_مفتاح_TYPE_تشيكينج": "rebulk.key.TYPE_CHECKING",
    "ريبولك_ينتروسبيكتور_TYPE_تشيكينج": "rebulk.introspector.TYPE_CHECKING",
}

IMPORT_MODULES = ['rebulk', 'rebulk.builder', 'rebulk.chain', 'rebulk.debug', 'rebulk.formatters', 'rebulk.introspector', 'rebulk.key', 'rebulk.loose', 'rebulk.match', 'rebulk.pattern', 'rebulk.processors', 'rebulk.rebulk', 'rebulk.remodule', 'rebulk.rules', 'rebulk.toposort', 'rebulk.utils', 'rebulk.validators']
IMPORT_CHECK = r"(?<![\w.])(?:rebulk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REBULK_HELP = [
    "# rebulk - مكتبة rebulk للغة APL",
]

_REBULK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rebulk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REBULK_CONSTS:
        return REBULK_CONSTS[word]
    if word in REBULK_FUNCS:
        return REBULK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REBULK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REBULK_TOKEN.sub(_rebulk_replace, text)
