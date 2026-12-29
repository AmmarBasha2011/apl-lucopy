Last updated: 2026-12-06

# مكتبة lucopy للغة APL

مكتبة LucoPy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `LucoPy`.

## التثبيت

```
عمار مكتبة تحميل lucopy
```

أو من داخل مشروعك:

```apl
استورد LucoPy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `LucoPy`، فلازم تكون متسطبة:

```
pip install LucoPy
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 31، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوكو_بي_ابي_كور_ابي_كور` | `LucoPy.ApiCore.ApiCore` | دالة |
| `لوكو_بي_ابي_كور_ابي_كور_بوست_ريكويست` | `LucoPy.ApiCore.ApiCore.post_request` | دالة |
| `لوكو_بي_ابي_كور_ابي_كور_تشيك_اوث` | `LucoPy.ApiCore.ApiCore.check_auth` | دالة |
| `لوكو_بي_ابي_كور_ابي_كور_جلب_ريكويست` | `LucoPy.ApiCore.ApiCore.get_request` | دالة |
| `لوكو_بي_ابي_كور_سيرفيك_برينسيبل` | `LucoPy.ApiCore.ServicePrinciple` | دالة |
| `لوكو_بي_ابي_كور_سيرفيك_برينسيبل_جينيرات_توكين` | `LucoPy.ApiCore.ServicePrinciple.generate_token` | دالة |
| `لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_تشيك_نتيجة` | `LucoPy.data_quality.data_quality.CheckResult` | دالة |
| `لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_تشيك_نتيجة_إلى_جسون_قاموس` | `LucoPy.data_quality.data_quality.CheckResult.to_json_dict` | دالة |
| `لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_تشيك_نتيجة_إلى_قاموس` | `LucoPy.data_quality.data_quality.CheckResult.to_dict` | دالة |
| `لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_تشيك_نتيجة_هل_استثناء_ثرون` | `LucoPy.data_quality.data_quality.CheckResult.is_exception_thrown` | دالة |
| `لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_كوليكتيون_نتيجة` | `LucoPy.data_quality.data_quality.CollectionResult` | دالة |
| `لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_كوليكتيون_نتيجة_إلى_جسون_قاموس` | `LucoPy.data_quality.data_quality.CollectionResult.to_json_dict` | دالة |
| `لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_كوليكتيون_نتيجة_إلى_قاموس` | `LucoPy.data_quality.data_quality.CollectionResult.to_dict` | دالة |
| `لوكو_بي_بيانات_كواليتي_بيانات_كواليتي_كوليكتيون_نتيجة_هل_استثناء_ثرون` | `LucoPy.data_quality.data_quality.CollectionResult.is_exception_thrown` | دالة |
| `لوكو_بي_بيانات_كواليتي_وتيلس_ريسولف_وبجيكت_فروم_جسون_قاموس` | `LucoPy.data_quality.utils.resolve_object_from_json_dict` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون` | `LucoPy.Submissions.Submission` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_بارامس` | `LucoPy.Submissions.Submission.params` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_جلب_ديليفيري_ستشيدول` | `LucoPy.Submissions.Submission.get_delivery_schedule` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_جلب_كواليتي` | `LucoPy.Submissions.Submission.get_quality` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_جلب_ميتريكس` | `LucoPy.Submissions.Submission.get_metrics` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_جمّع_ميتريكس_حسب_ستاج` | `LucoPy.Submissions.Submission.group_metrics_by_stage` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_داتابريكس_شغّل_ينفيرونمينت` | `LucoPy.Submissions.Submission.submit_databricks_run_environment` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_ستاتوس` | `LucoPy.Submissions.Submission.submit_status` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_شغّل_ينفيرونمينت` | `LucoPy.Submissions.Submission.submit_run_environment` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_كواليتي` | `LucoPy.Submissions.Submission.submit_quality` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_كومبليتيد_ستاتوس` | `LucoPy.Submissions.Submission.submit_completed_status` | دالة |
| `لوكو_بي_سوبميسيونس_سوبميسيون_سوبميت_ميتريكس` | `LucoPy.Submissions.Submission.submit_metrics` | دالة |
| `لوكو_بي_وتيلس_جلب_اوث` | `LucoPy.Utils.get_auth` | دالة |
| `لوكو_بي_يكسيبتيونس_ابي_استثناء` | `LucoPy.exceptions.ApiException` | دالة |
| `لوكو_بي_يكسيبتيونس_اوث_استثناء` | `LucoPy.exceptions.AuthException` | دالة |
| `لوكو_بي_يكسيبتيونس_بيانات_كواليتي_استثناء` | `LucoPy.exceptions.DataQualityException` | دالة |
