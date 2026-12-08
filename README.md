# مكتبة far_search للغة APL

مكتبة far_search_core للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `far_search_core`.

## التثبيت

```
عمار مكتبة تحميل far_search
```

أو من داخل مشروعك:

```apl
استورد far_search_core
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `far_search_core`، فلازم تكون متسطبة:

```
pip install far-search
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 10، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فار_سيرتش_كور_كلينت_FAR_سيرتش_كلينت` | `far_search_core.client.FARSearchClient` | دالة |
| `فار_سيرتش_كور_كلينت_FAR_سيرتش_كلينت_جلب_كلاوس` | `far_search_core.client.FARSearchClient.get_clause` | دالة |
| `فار_سيرتش_كور_كلينت_FAR_سيرتش_كلينت_سيرتش` | `far_search_core.client.FARSearchClient.search` | دالة |
| `فار_سيرتش_كور_كلينت_FAR_سيرتش_كلينت_سيرتش_نص` | `far_search_core.client.FARSearchClient.search_text` | دالة |
| `فار_سيرتش_كور_كلينت_FAR_كلاوس` | `far_search_core.client.FARClause` | دالة |
| `فار_سيرتش_كور_كلينت_FAR_كلاوس_فروم_قاموس` | `far_search_core.client.FARClause.from_dict` | دالة |
| `فار_سيرتش_كور_كلينت_سيرتش_فار` | `far_search_core.client.search_far` | دالة |
| `فار_سيرتش_كور_يكسيبتيونس_FAR_سيرتش_خطأ` | `far_search_core.exceptions.FARSearchError` | دالة |
| `فار_سيرتش_كور_يكسيبتيونس_FAR_معدل_حد_خطأ` | `far_search_core.exceptions.FARRateLimitError` | دالة |
| `فار_سيرتش_كور_يكسيبتيونس_فارابي_خطأ` | `far_search_core.exceptions.FARAPIError` | دالة |
| `فار_سيرتش_كور_كلينت_FAR_API_URL` | `far_search_core.client.FAR_API_URL` | ثابت |
| `فار_سيرتش_كور_كلينت_رابيدابي_HOST` | `far_search_core.client.RAPIDAPI_HOST` | ثابت |
| `فار_سيرتش_كور_كلينت_رابيدابي_URL` | `far_search_core.client.RAPIDAPI_URL` | ثابت |
