"""مولّد تلقائياً — مكتبة localstack_snapshot لـ APL.

مكتبة localstack_snapshot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية localstack_snapshot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOCALSTACK_SNAPSHOT_FUNCS = {
    "لوكالستاك_سنابشوت_بيتيست_سنابشوت_باكاج_سكوبيد_نوديد": "localstack_snapshot.pytest.snapshot.package_scoped_nodeid",
    "لوكالستاك_سنابشوت_بيتيست_سنابشوت_بيتيست_ادوبتيون": "localstack_snapshot.pytest.snapshot.pytest_addoption",
    "لوكالستاك_سنابشوت_بيتيست_سنابشوت_بيتيست_رونتيست_استدعاء": "localstack_snapshot.pytest.snapshot.pytest_runtest_call",
    "لوكالستاك_سنابشوت_بيتيست_سنابشوت_بيتيست_رونتيست_ماكيريبورت": "localstack_snapshot.pytest.snapshot.pytest_runtest_makereport",
    "لوكالستاك_سنابشوت_بيتيست_سنابشوت_بيتيست_كونفيجور": "localstack_snapshot.pytest.snapshot.pytest_configure",
    "لوكالستاك_سنابشوت_بيتيست_سنابشوت_هل_اوس": "localstack_snapshot.pytest.snapshot.is_aws",
    "لوكالستاك_سنابشوت_سنابشوتس_بروتوتيب_سنابشوت_اسيرتيون_خطأ": "localstack_snapshot.snapshots.prototype.SnapshotAssertionError",
    "لوكالستاك_سنابشوت_سنابشوتس_بروتوتيب_سنابشوت_سيسيون": "localstack_snapshot.snapshots.prototype.SnapshotSession",
    "لوكالستاك_سنابشوت_سنابشوتس_بروتوتيب_سنابشوت_سيسيون_أضف_ترانسفورمير": "localstack_snapshot.snapshots.prototype.SnapshotSession.add_transformer",
    "لوكالستاك_سنابشوت_سنابشوتس_بروتوتيب_سنابشوت_سيسيون_أضف_ترانسفورميرس_قائمة": "localstack_snapshot.snapshots.prototype.SnapshotSession.add_transformers_list",
    "لوكالستاك_سنابشوت_سنابشوتس_بروتوتيب_سنابشوت_سيسيون_ريبلاك_قيمة": "localstack_snapshot.snapshots.prototype.SnapshotSession.replace_value",
    "لوكالستاك_سنابشوت_سنابشوتس_بروتوتيب_سنابشوت_سيسيون_ريجيستير_ريبلاسيمينت": "localstack_snapshot.snapshots.prototype.SnapshotSession.register_replacement",
    "لوكالستاك_سنابشوت_سنابشوتس_بروتوتيب_سنابشوت_سيسيون_سكيب_مفتاح": "localstack_snapshot.snapshots.prototype.SnapshotSession.skip_key",
    "لوكالستاك_سنابشوت_سنابشوتس_بروتوتيب_سنابشوت_سيسيون_طابق": "localstack_snapshot.snapshots.prototype.SnapshotSession.match",
    "لوكالستاك_سنابشوت_سنابشوتس_بروتوتيب_سنابشوت_سيسيون_طابق_وبجيكت": "localstack_snapshot.snapshots.prototype.SnapshotSession.match_object",
    "لوكالستاك_سنابشوت_سنابشوتس_بروتوتيب_سنابشوت_طابق_نتيجة": "localstack_snapshot.snapshots.prototype.SnapshotMatchResult",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ترانسفورم_كونتيكست": "localstack_snapshot.snapshots.transformer.TransformContext",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ترانسفورم_كونتيكست_جديد_سكوب": "localstack_snapshot.snapshots.transformer.TransformContext.new_scope",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ترانسفورم_كونتيكست_ريجيستير_سيرياليزيد_ريبلاسيمينت": "localstack_snapshot.snapshots.transformer.TransformContext.register_serialized_replacement",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ترانسفورمير": "localstack_snapshot.snapshots.transformer.Transformer",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ترانسفورمير_استثناء": "localstack_snapshot.snapshots.transformer.TransformerException",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ترانسفورمير_ترانسفورم": "localstack_snapshot.snapshots.transformer.Transformer.transform",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_تيميستامب_ترانسفورمير": "localstack_snapshot.snapshots.transformer.TimestampTransformer",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_تيميستامب_ترانسفورمير_ترانسفورم": "localstack_snapshot.snapshots.transformer.TimestampTransformer.transform",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_جسون_نص_ترانسفورمير": "localstack_snapshot.snapshots.transformer.JsonStringTransformer",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_جسون_نص_ترانسفورمير_ترانسفورم": "localstack_snapshot.snapshots.transformer.JsonStringTransformer.transform",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_جسونباث_ترانسفورمير": "localstack_snapshot.snapshots.transformer.JsonpathTransformer",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_جسونباث_ترانسفورمير_ترانسفورم": "localstack_snapshot.snapshots.transformer.JsonpathTransformer.transform",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_جينيريك_ترانسفورمير": "localstack_snapshot.snapshots.transformer.GenericTransformer",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_جينيريك_ترانسفورمير_ترانسفورم": "localstack_snapshot.snapshots.transformer.GenericTransformer.transform",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ريجيكس_ترانسفورمير": "localstack_snapshot.snapshots.transformer.RegexTransformer",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ريجيكس_ترانسفورمير_ترانسفورم": "localstack_snapshot.snapshots.transformer.RegexTransformer.transform",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ريجيكس_ماتشير": "localstack_snapshot.snapshots.transformer.RegexMatcher",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ريسبونس_ميتا_بيانات_ترانسفورمير": "localstack_snapshot.snapshots.transformer.ResponseMetaDataTransformer",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ريسبونس_ميتا_بيانات_ترانسفورمير_ترانسفورم": "localstack_snapshot.snapshots.transformer.ResponseMetaDataTransformer.transform",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_سورتينج_ترانسفورمير": "localstack_snapshot.snapshots.transformer.SortingTransformer",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_سورتينج_ترانسفورمير_ترانسفورم": "localstack_snapshot.snapshots.transformer.SortingTransformer.transform",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_مفتاح_قيمة_باسيد_ترانسفورمير": "localstack_snapshot.snapshots.transformer.KeyValueBasedTransformer",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_مفتاح_قيمة_باسيد_ترانسفورمير_فونكتيون_ريبلاسيمينت": "localstack_snapshot.snapshots.transformer.KeyValueBasedTransformerFunctionReplacement",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_مفتاح_قيمة_باسيد_ترانسفورمير_فونكتيون_ريبلاسيمينت_ترانسفورم": "localstack_snapshot.snapshots.transformer.KeyValueBasedTransformerFunctionReplacement.transform",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_نص_ترانسفورمير": "localstack_snapshot.snapshots.transformer.TextTransformer",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_نص_ترانسفورمير_ترانسفورم": "localstack_snapshot.snapshots.transformer.TextTransformer.transform",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_وتيليتي_ترانسفورمير_وتيليتي": "localstack_snapshot.snapshots.transformer_utility.TransformerUtility",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_وتيليتي_ترانسفورمير_وتيليتي_جسون_نص": "localstack_snapshot.snapshots.transformer_utility.TransformerUtility.json_string",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_وتيليتي_ترانسفورمير_وتيليتي_جسونباث": "localstack_snapshot.snapshots.transformer_utility.TransformerUtility.jsonpath",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_وتيليتي_ترانسفورمير_وتيليتي_ريجيكس": "localstack_snapshot.snapshots.transformer_utility.TransformerUtility.regex",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_وتيليتي_ترانسفورمير_وتيليتي_سورتينج": "localstack_snapshot.snapshots.transformer_utility.TransformerUtility.sorting",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_وتيليتي_ترانسفورمير_وتيليتي_مفتاح_قيمة": "localstack_snapshot.snapshots.transformer_utility.TransformerUtility.key_value",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_وتيليتي_ترانسفورمير_وتيليتي_مفتاح_قيمة_ريبلاسيمينت_فونكتيون": "localstack_snapshot.snapshots.transformer_utility.TransformerUtility.key_value_replacement_function",
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_وتيليتي_ترانسفورمير_وتيليتي_نص": "localstack_snapshot.snapshots.transformer_utility.TransformerUtility.text",
    "لوكالستاك_سنابشوت_سنابشوتس_ريبورت_باتش_مسار": "localstack_snapshot.snapshots.report.PatchPath",
    "لوكالستاك_سنابشوت_سنابشوتس_ريبورت_ريندير_ريبورت": "localstack_snapshot.snapshots.report.render_report",
    "لوكالستاك_سنابشوت_وتيل_ينكودينج_تيميستامب": "localstack_snapshot.util.encoding.timestamp",
    "لوكالستاك_سنابشوت_وتيل_ينكودينج_تيميستامب_ميليس": "localstack_snapshot.util.encoding.timestamp_millis",
    "لوكالستاك_سنابشوت_وتيل_ينكودينج_كوستوم_جسون_ينكودير": "localstack_snapshot.util.encoding.CustomJsonEncoder",
    "لوكالستاك_سنابشوت_وتيل_ينكودينج_كوستوم_جسون_ينكودير_افتراضي": "localstack_snapshot.util.encoding.CustomJsonEncoder.default",
}

LOCALSTACK_SNAPSHOT_CONSTS = {
    "لوكالستاك_سنابشوت_سنابشوتس_ترانسفورمير_ريفيرينك_DATE": "localstack_snapshot.snapshots.transformer.REFERENCE_DATE",
    "لوكالستاك_سنابشوت_وتيل_ينكودينج_تيميستامب_فورمات": "localstack_snapshot.util.encoding.TIMESTAMP_FORMAT",
    "لوكالستاك_سنابشوت_وتيل_ينكودينج_تيميستامب_فورمات_ميكروس": "localstack_snapshot.util.encoding.TIMESTAMP_FORMAT_MICROS",
}

IMPORT_MODULES = ['localstack_snapshot', 'localstack_snapshot.pytest.snapshot', 'localstack_snapshot.snapshots.prototype', 'localstack_snapshot.snapshots.report', 'localstack_snapshot.snapshots.transformer', 'localstack_snapshot.snapshots.transformer_utility', 'localstack_snapshot.util.encoding']
IMPORT_CHECK = r"(?<![\w.])(?:localstack_snapshot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOCALSTACK_SNAPSHOT_HELP = [
    "# localstack_snapshot - مكتبة localstack_snapshot للغة APL",
]

_LOCALSTACK_SNAPSHOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _localstack_snapshot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOCALSTACK_SNAPSHOT_CONSTS:
        return LOCALSTACK_SNAPSHOT_CONSTS[word]
    if word in LOCALSTACK_SNAPSHOT_FUNCS:
        return LOCALSTACK_SNAPSHOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOCALSTACK_SNAPSHOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOCALSTACK_SNAPSHOT_TOKEN.sub(_localstack_snapshot_replace, text)
