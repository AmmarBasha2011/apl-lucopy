"""مولّد تلقائياً — مكتبة lucopy لـ APL.

مكتبة LucoPy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية LucoPy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LUCOPY_FUNCS = {
    "لوكو_بي_ابي_كور_ابي_كور": "LucoPy.ApiCore.ApiCore",
    "لوكو_بي_ابي_كور_ابي_كور_بوست_ريكويست": "LucoPy.ApiCore.ApiCore.post_request",
    "لوكو_بي_ابي_كور_ابي_كور_تشيك_اوث": "LucoPy.ApiCore.ApiCore.check_auth",
    "لوكو_بي_ابي_كور_ابي_كور_جلب_ريكويست": "LucoPy.ApiCore.ApiCore.get_request",
    "لوكو_بي_ابي_كور_سيرفيك_برينسيبل": "LucoPy.ApiCore.ServicePrinciple",
    "لوكو_بي_ابي_كور_سيرفيك_برينسيبل_جينيرات_توكين": "LucoPy.ApiCore.ServicePrinciple.generate_token",
    "لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_تشيك_نتيجة": "LucoPy.data_quality.data_quality.CheckResult",
    "لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_تشيك_نتيجة_إلى_جسون_قاموس": "LucoPy.data_quality.data_quality.CheckResult.to_json_dict",
    "لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_تشيك_نتيجة_إلى_قاموس": "LucoPy.data_quality.data_quality.CheckResult.to_dict",
    "لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_تشيك_نتيجة_هل_استثناء_ثرون": "LucoPy.data_quality.data_quality.CheckResult.is_exception_thrown",
    "لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_كوليكتيون_نتيجة": "LucoPy.data_quality.data_quality.CollectionResult",
    "لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_كوليكتيون_نتيجة_إلى_جسون_قاموس": "LucoPy.data_quality.data_quality.CollectionResult.to_json_dict",
    "لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_كوليكتيون_نتيجة_إلى_قاموس": "LucoPy.data_quality.data_quality.CollectionResult.to_dict",
    "لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_كوليكتيون_نتيجة_هل_استثناء_ثرون": "LucoPy.data_quality.data_quality.CollectionResult.is_exception_thrown",
    "لوكو_بي_بيانات_كواليتي_وتيلس_ريسولف_وبجيكت_فروم_جسون_قاموس": "LucoPy.data_quality.utils.resolve_object_from_json_dict",
    "لوكو_بي_سوبميسيونس_سوبميسيون": "LucoPy.Submissions.Submission",
    "لوكو_بي_سوبميسيونس_سوبميسيون_بارامس": "LucoPy.Submissions.Submission.params",
    "لوكو_بي_سوبميسيونس_سوبميسيون_جلب_ديليفيري_ستشيدول": "LucoPy.Submissions.Submission.get_delivery_schedule",
    "لوكو_بي_سوبميسيونس_سوبميسيون_جلب_كواليتي": "LucoPy.Submissions.Submission.get_quality",
    "لوكو_بي_سوبميسيونس_سوبميسيون_جلب_ميتريكس": "LucoPy.Submissions.Submission.get_metrics",
    "لوكو_بي_سوبميسيونس_سوبميسيون_جمّع_ميتريكس_حسب_ستاج": "LucoPy.Submissions.Submission.group_metrics_by_stage",
    "لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_داتابريكس_شغّل_ينفيرونمينت": "LucoPy.Submissions.Submission.submit_databricks_run_environment",
    "لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_ستاتوس": "LucoPy.Submissions.Submission.submit_status",
    "لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_شغّل_ينفيرونمينت": "LucoPy.Submissions.Submission.submit_run_environment",
    "لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_كواليتي": "LucoPy.Submissions.Submission.submit_quality",
    "لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_كومبليتيد_ستاتوس": "LucoPy.Submissions.Submission.submit_completed_status",
    "لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_ميتريكس": "LucoPy.Submissions.Submission.submit_metrics",
    "لوكو_بي_وتيلس_جلب_اوث": "LucoPy.Utils.get_auth",
    "لوكو_بي_يكسيبتيونس_ابي_استثناء": "LucoPy.exceptions.ApiException",
    "لوكو_بي_يكسيبتيونس_اوث_استثناء": "LucoPy.exceptions.AuthException",
    "لوكو_بي_يكسيبتيونس_بيانات_كواليتي_استثناء": "LucoPy.exceptions.DataQualityException",
}

LUCOPY_CONSTS = {
}

IMPORT_MODULES = ['LucoPy', 'LucoPy.ApiCore', 'LucoPy.LucoApi', 'LucoPy.Submissions', 'LucoPy.Utils', 'LucoPy.data_quality.data_quality', 'LucoPy.data_quality.utils', 'LucoPy.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:LucoPy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LUCOPY_HELP = [
    "# lucopy - مكتبة LucoPy للغة APL",
]

_LUCOPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lucopy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LUCOPY_CONSTS:
        return LUCOPY_CONSTS[word]
    if word in LUCOPY_FUNCS:
        return LUCOPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LUCOPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LUCOPY_TOKEN.sub(_lucopy_replace, text)
