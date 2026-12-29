Last updated: 2026-12-07

# مكتبة rebulk للغة APL

مكتبة rebulk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rebulk`.

## التثبيت

```
عمار مكتبة تحميل rebulk
```

أو من داخل مشروعك:

```apl
استورد rebulk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rebulk`، فلازم تكون متسطبة:

```
pip install rebulk
```

## الكلمات اللي بتضيفها

**149 عنصراً عربياً** (الدوال: 124، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريبولك_باتيرن_أساس_باتيرن` | `rebulk.pattern.BasePattern` | دالة |
| `ريبولك_باتيرن_أساس_باتيرن_مطابقات` | `rebulk.pattern.BasePattern.matches` | دالة |
| `ريبولك_باتيرن_باتيرن` | `rebulk.pattern.Pattern` | دالة |
| `ريبولك_باتيرن_باتيرن_مطابقات` | `rebulk.pattern.Pattern.matches` | دالة |
| `ريبولك_باتيرن_ري_باتيرن` | `rebulk.pattern.RePattern` | دالة |
| `ريبولك_باتيرن_صفّي_طابق_كوارجس` | `rebulk.pattern.filter_match_kwargs` | دالة |
| `ريبولك_باتيرن_فونكتيونال_باتيرن` | `rebulk.pattern.FunctionalPattern` | دالة |
| `ريبولك_باتيرن_نص_باتيرن` | `rebulk.pattern.StringPattern` | دالة |
| `ريبولك_بروسيسورس_بريفات_ريموفير` | `rebulk.processors.PrivateRemover` | دالة |
| `ريبولك_بروسيسورس_بريفات_ريموفير_وهين` | `rebulk.processors.PrivateRemover.when` | دالة |
| `ريبولك_بروسيسورس_كونفليكت_سولفير` | `rebulk.processors.ConflictSolver` | دالة |
| `ريبولك_بروسيسورس_كونفليكت_سولفير_وهين` | `rebulk.processors.ConflictSolver.when` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري` | `rebulk.builder.PatternFactory` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري_بويلد_ري` | `rebulk.builder.PatternFactory.build_re` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري_بويلد_سلسلة` | `rebulk.builder.PatternFactory.build_chain` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري_بويلد_فونكتيونال` | `rebulk.builder.PatternFactory.build_functional` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري_بويلد_نص` | `rebulk.builder.PatternFactory.build_string` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري_ديفاولتس` | `rebulk.builder.PatternFactory.defaults` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري_ديكلار_مفاتيح` | `rebulk.builder.PatternFactory.declare_keys` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري_ريجيكس_ديفاولتس` | `rebulk.builder.PatternFactory.regex_defaults` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري_سلسلة_ديفاولتس` | `rebulk.builder.PatternFactory.chain_defaults` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري_فونكتيونال_ديفاولتس` | `rebulk.builder.PatternFactory.functional_defaults` | دالة |
| `ريبولك_بويلدير_باتيرن_فاكتوري_نص_ديفاولتس` | `rebulk.builder.PatternFactory.string_defaults` | دالة |
| `ريبولك_بويلدير_بويلدير` | `rebulk.builder.Builder` | دالة |
| `ريبولك_بويلدير_بويلدير_باتيرن` | `rebulk.builder.Builder.pattern` | دالة |
| `ريبولك_بويلدير_بويلدير_ريجيكس` | `rebulk.builder.Builder.regex` | دالة |
| `ريبولك_بويلدير_بويلدير_ريسيت` | `rebulk.builder.Builder.reset` | دالة |
| `ريبولك_بويلدير_بويلدير_سلسلة` | `rebulk.builder.Builder.chain` | دالة |
| `ريبولك_بويلدير_بويلدير_فونكتيونال` | `rebulk.builder.Builder.functional` | دالة |
| `ريبولك_بويلدير_بويلدير_نص` | `rebulk.builder.Builder.string` | دالة |
| `ريبولك_بويلدير_سلسلة_بويلدير` | `rebulk.builder.ChainBuilder` | دالة |
| `ريبولك_بويلدير_سلسلة_بويلدير_أغلق` | `rebulk.builder.ChainBuilder.close` | دالة |
| `ريبولك_بويلدير_سلسلة_بويلدير_ريجيكس` | `rebulk.builder.ChainBuilder.regex` | دالة |
| `ريبولك_بويلدير_سلسلة_بويلدير_سلسلة` | `rebulk.builder.ChainBuilder.chain` | دالة |
| `ريبولك_بويلدير_سلسلة_بويلدير_فونكتيونال` | `rebulk.builder.ChainBuilder.functional` | دالة |
| `ريبولك_بويلدير_سلسلة_بويلدير_نص` | `rebulk.builder.ChainBuilder.string` | دالة |
| `ريبولك_بويلدير_وفيريديس` | `rebulk.builder.overrides` | دالة |
| `ريبولك_توبوسورت_توبوسورت` | `rebulk.toposort.toposort` | دالة |
| `ريبولك_توبوسورت_توبوسورت_سطّح` | `rebulk.toposort.toposort_flatten` | دالة |
| `ريبولك_توبوسورت_سيكليك_ديبيندينسي` | `rebulk.toposort.CyclicDependency` | دالة |
| `ريبولك_ديبوج_ديفينيد_عند` | `rebulk.debug.defined_at` | دالة |
| `ريبولك_ديبوج_فرام` | `rebulk.debug.Frame` | دالة |
| `ريبولك_روليس_ألحق_تاجس` | `rebulk.rules.AppendTags` | دالة |
| `ريبولك_روليس_ألحق_تاجس_ثين` | `rebulk.rules.AppendTags.then` | دالة |
| `ريبولك_روليس_ألحق_طابق` | `rebulk.rules.AppendMatch` | دالة |
| `ريبولك_روليس_ألحق_طابق_ثين` | `rebulk.rules.AppendMatch.then` | دالة |
| `ريبولك_روليس_احذف_تاجس` | `rebulk.rules.RemoveTags` | دالة |
| `ريبولك_روليس_احذف_تاجس_ثين` | `rebulk.rules.RemoveTags.then` | دالة |
| `ريبولك_روليس_احذف_طابق` | `rebulk.rules.RemoveMatch` | دالة |
| `ريبولك_روليس_احذف_طابق_ثين` | `rebulk.rules.RemoveMatch.then` | دالة |
| `ريبولك_روليس_توبوسورت_روليس` | `rebulk.rules.toposort_rules` | دالة |
| `ريبولك_روليس_رول` | `rebulk.rules.Rule` | دالة |
| `ريبولك_روليس_رول_ثين` | `rebulk.rules.Rule.then` | دالة |
| `ريبولك_روليس_روليس` | `rebulk.rules.Rules` | دالة |
| `ريبولك_روليس_روليس_حمّل` | `rebulk.rules.Rules.load` | دالة |
| `ريبولك_روليس_روليس_حمّل_كلاس` | `rebulk.rules.Rules.load_class` | دالة |
| `ريبولك_روليس_روليس_حمّل_مودول` | `rebulk.rules.Rules.load_module` | دالة |
| `ريبولك_روليس_روليس_يكسيكوت_كل_روليس` | `rebulk.rules.Rules.execute_all_rules` | دالة |
| `ريبولك_روليس_رينام_طابق` | `rebulk.rules.RenameMatch` | دالة |
| `ريبولك_روليس_رينام_طابق_ثين` | `rebulk.rules.RenameMatch.then` | دالة |
| `ريبولك_روليس_شرط` | `rebulk.rules.Condition` | دالة |
| `ريبولك_روليس_شرط_وهين` | `rebulk.rules.Condition.when` | دالة |
| `ريبولك_روليس_كوستوم_رول` | `rebulk.rules.CustomRule` | دالة |
| `ريبولك_روليس_كوستوم_رول_ينابليد` | `rebulk.rules.CustomRule.enabled` | دالة |
| `ريبولك_روليس_كونسيكوينك` | `rebulk.rules.Consequence` | دالة |
| `ريبولك_روليس_كونسيكوينك_ثين` | `rebulk.rules.Consequence.then` | دالة |
| `ريبولك_روليس_يكسيكوت_رول` | `rebulk.rules.execute_rule` | دالة |
| `ريبولك_ريبولك_ريبولك` | `rebulk.rebulk.Rebulk` | دالة |
| `ريبولك_ريبولك_ريبولك_باتيرن` | `rebulk.rebulk.Rebulk.pattern` | دالة |
| `ريبولك_ريبولك_ريبولك_تشيك_مفاتيح` | `rebulk.rebulk.Rebulk.check_keys` | دالة |
| `ريبولك_ريبولك_ريبولك_روليس` | `rebulk.rebulk.Rebulk.rules` | دالة |
| `ريبولك_ريبولك_ريبولك_ريبولك` | `rebulk.rebulk.Rebulk.rebulk` | دالة |
| `ريبولك_ريبولك_ريبولك_مطابقات` | `rebulk.rebulk.Rebulk.matches` | دالة |
| `ريبولك_ريبولك_ريبولك_يفيكتيف_باتيرنس` | `rebulk.rebulk.Rebulk.effective_patterns` | دالة |
| `ريبولك_ريبولك_ريبولك_يفيكتيف_روليس` | `rebulk.rebulk.Rebulk.effective_rules` | دالة |
| `ريبولك_ريبولك_ريبولك_يفيكتيف_مفاتيح` | `rebulk.rebulk.Rebulk.effective_keys` | دالة |
| `ريبولك_سلسلة_سلسلة` | `rebulk.chain.Chain` | دالة |
| `ريبولك_سلسلة_سلسلة_جزء` | `rebulk.chain.ChainPart` | دالة |
| `ريبولك_سلسلة_سلسلة_جزء_أغلق` | `rebulk.chain.ChainPart.close` | دالة |
| `ريبولك_سلسلة_سلسلة_جزء_ريبيتير` | `rebulk.chain.ChainPart.repeater` | دالة |
| `ريبولك_سلسلة_سلسلة_جزء_ريجيكس` | `rebulk.chain.ChainPart.regex` | دالة |
| `ريبولك_سلسلة_سلسلة_جزء_سلسلة` | `rebulk.chain.ChainPart.chain` | دالة |
| `ريبولك_سلسلة_سلسلة_جزء_فونكتيونال` | `rebulk.chain.ChainPart.functional` | دالة |
| `ريبولك_سلسلة_سلسلة_جزء_مطابقات` | `rebulk.chain.ChainPart.matches` | دالة |
| `ريبولك_سلسلة_سلسلة_جزء_نص` | `rebulk.chain.ChainPart.string` | دالة |
| `ريبولك_سلسلة_سلسلة_جزء_هيدين` | `rebulk.chain.ChainPart.hidden` | دالة |
| `ريبولك_طابق_طابق` | `rebulk.match.Match` | دالة |
| `ريبولك_طابق_طابق_تاجيد` | `rebulk.match.Match.tagged` | دالة |
| `ريبولك_طابق_طابق_قسّم` | `rebulk.match.Match.split` | دالة |
| `ريبولك_طابق_طابق_كروب` | `rebulk.match.Match.crop` | دالة |
| `ريبولك_طابق_طابق_ناميد` | `rebulk.match.Match.named` | دالة |
| `ريبولك_طابق_ماركيرس` | `rebulk.match.Markers` | دالة |
| `ريبولك_طابق_مطابقات` | `rebulk.match.Matches` | دالة |
| `ريبولك_طابق_مطابقات_قاموس` | `rebulk.match.MatchesDict` | دالة |
| `ريبولك_فاليداتورس_الويس_صحيح` | `rebulk.validators.allways_true` | دالة |
| `ريبولك_فاليداتورس_تشارس_بعد` | `rebulk.validators.chars_after` | دالة |
| `ريبولك_فاليداتورس_تشارس_سوراوند` | `rebulk.validators.chars_surround` | دالة |
| `ريبولك_فاليداتورس_تشارس_قبل` | `rebulk.validators.chars_before` | دالة |
| `ريبولك_فاليداتورس_فاليداتورس` | `rebulk.validators.validators` | دالة |
| `ريبولك_فورماتيرس_افتراضي_فورماتير` | `rebulk.formatters.default_formatter` | دالة |
| `ريبولك_فورماتيرس_فورماتيرس` | `rebulk.formatters.formatters` | دالة |
| `ريبولك_لوس_ارجسبيك_ارجس` | `rebulk.loose.argspec_args` | دالة |
| `ريبولك_لوس_استدعاء` | `rebulk.loose.call` | دالة |
| `ريبولك_لوس_جيتفولارجسبيك` | `rebulk.loose.getfullargspec` | دالة |
| `ريبولك_لوس_صفّي_فهرس` | `rebulk.loose.filter_index` | دالة |
| `ريبولك_لوس_ضبط_ديفاولتس` | `rebulk.loose.set_defaults` | دالة |
| `ريبولك_لوس_فونكتيون_ارجس` | `rebulk.loose.function_args` | دالة |
| `ريبولك_لوس_كونستروكتور_ارجس` | `rebulk.loose.constructor_args` | دالة |
| `ريبولك_لوس_ينسور_قائمة` | `rebulk.loose.ensure_list` | دالة |
| `ريبولك_لوس_ينسور_قاموس` | `rebulk.loose.ensure_dict` | دالة |
| `ريبولك_مفتاح_مفتاح` | `rebulk.key.Key` | دالة |
| `ريبولك_وتيلس_جد_كل` | `rebulk.utils.find_all` | دالة |
| `ريبولك_وتيلس_جلب_أول_ديفينيد` | `rebulk.utils.get_first_defined` | دالة |
| `ريبولك_وتيلس_مدّد_ساف` | `rebulk.utils.extend_safe` | دالة |
| `ريبولك_وتيلس_هل_يتيرابل` | `rebulk.utils.is_iterable` | دالة |
| `ريبولك_وتيلس_يدينتيتي_ضبط` | `rebulk.utils.IdentitySet` | دالة |
| `ريبولك_وتيلس_يدينتيتي_ضبط_أضف` | `rebulk.utils.IdentitySet.add` | دالة |
| `ريبولك_وتيلس_يدينتيتي_ضبط_تجاهل` | `rebulk.utils.IdentitySet.discard` | دالة |
| `ريبولك_وتيلس_يدينتيتي_ضبط_حدّث` | `rebulk.utils.IdentitySet.update` | دالة |
| `ريبولك_ينتروسبيكتور_باتيرن_ديسكريبتيون` | `rebulk.introspector.PatternDescription` | دالة |
| `ريبولك_ينتروسبيكتور_ديسكريبتيون` | `rebulk.introspector.Description` | دالة |
| `ريبولك_ينتروسبيكتور_رول_ديسكريبتيون` | `rebulk.introspector.RuleDescription` | دالة |
| `ريبولك_ينتروسبيكتور_ينتروسبيكت` | `rebulk.introspector.introspect` | دالة |
| `ريبولك_ينتروسبيكتور_ينتروسبيكتيون` | `rebulk.introspector.Introspection` | دالة |
| `ريبولك_POST_بروسيس` | `rebulk.POST_PROCESS` | ثابت |
| `ريبولك_PRE_بروسيس` | `rebulk.PRE_PROCESS` | ثابت |
| `ريبولك_REGEX_ينابليد` | `rebulk.REGEX_ENABLED` | ثابت |
| `ريبولك_باتيرن_REGEX_ينابليد` | `rebulk.pattern.REGEX_ENABLED` | ثابت |
| `ريبولك_باتيرن_TYPE_تشيكينج` | `rebulk.pattern.TYPE_CHECKING` | ثابت |
| `ريبولك_بروسيسورس_POST_بروسيس` | `rebulk.processors.POST_PROCESS` | ثابت |
| `ريبولك_بروسيسورس_PRE_بروسيس` | `rebulk.processors.PRE_PROCESS` | ثابت |
| `ريبولك_بروسيسورس_TYPE_تشيكينج` | `rebulk.processors.TYPE_CHECKING` | ثابت |
| `ريبولك_بروسيسورس_افتراضي` | `rebulk.processors.DEFAULT` | ثابت |
| `ريبولك_بويلدير_TYPE_تشيكينج` | `rebulk.builder.TYPE_CHECKING` | ثابت |
| `ريبولك_توبوسورت_TYPE_تشيكينج` | `rebulk.toposort.TYPE_CHECKING` | ثابت |
| `ريبولك_ديبوج_CHECK_ديكلاريد_KEYS` | `rebulk.debug.CHECK_DECLARED_KEYS` | ثابت |
| `ريبولك_ديبوج_DEBUG` | `rebulk.debug.DEBUG` | ثابت |
| `ريبولك_ديبوج_LOG_LEVEL` | `rebulk.debug.LOG_LEVEL` | ثابت |
| `ريبولك_ديبوج_TYPE_تشيكينج` | `rebulk.debug.TYPE_CHECKING` | ثابت |
| `ريبولك_روليس_TYPE_تشيكينج` | `rebulk.rules.TYPE_CHECKING` | ثابت |
| `ريبولك_ريبولك_TYPE_تشيكينج` | `rebulk.rebulk.TYPE_CHECKING` | ثابت |
| `ريبولك_ريمودول_REGEX_ينابليد` | `rebulk.remodule.REGEX_ENABLED` | ثابت |
| `ريبولك_سلسلة_TYPE_تشيكينج` | `rebulk.chain.TYPE_CHECKING` | ثابت |
| `ريبولك_طابق_TYPE_تشيكينج` | `rebulk.match.TYPE_CHECKING` | ثابت |
| `ريبولك_فاليداتورس_TYPE_تشيكينج` | `rebulk.validators.TYPE_CHECKING` | ثابت |
| `ريبولك_فورماتيرس_TYPE_تشيكينج` | `rebulk.formatters.TYPE_CHECKING` | ثابت |
| `ريبولك_لوس_TYPE_تشيكينج` | `rebulk.loose.TYPE_CHECKING` | ثابت |
| `ريبولك_مفتاح_TYPE_تشيكينج` | `rebulk.key.TYPE_CHECKING` | ثابت |
| `ريبولك_ينتروسبيكتور_TYPE_تشيكينج` | `rebulk.introspector.TYPE_CHECKING` | ثابت |
