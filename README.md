# مكتبة django_crum للغة APL

مكتبة crum للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `crum`.

## التثبيت

```
عمار مكتبة تحميل django_crum
```

أو من داخل مشروعك:

```apl
استورد crum
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `crum`، فلازم تكون متسطبة:

```
pip install django-crum
```

## الكلمات اللي بتضيفها

**9 عنصراً عربياً** (الدوال: 9، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كروم_جلب_كورينت_ريكويست` | `crum.get_current_request` | دالة |
| `كروم_جلب_كورينت_وسير` | `crum.get_current_user` | دالة |
| `كروم_ضبط_كورينت_ريكويست` | `crum.set_current_request` | دالة |
| `كروم_ضبط_كورينت_وسير` | `crum.set_current_user` | دالة |
| `كروم_كورينت_ريكويست_وسير_ميدليوار` | `crum.CurrentRequestUserMiddleware` | دالة |
| `كروم_كورينت_ريكويست_وسير_ميدليوار_بروسيس_استثناء` | `crum.CurrentRequestUserMiddleware.process_exception` | دالة |
| `كروم_كورينت_ريكويست_وسير_ميدليوار_بروسيس_ريسبونس` | `crum.CurrentRequestUserMiddleware.process_response` | دالة |
| `كروم_كورينت_ريكويست_وسير_ميدليوار_بروسيس_ريكويست` | `crum.CurrentRequestUserMiddleware.process_request` | دالة |
| `كروم_يمبيرسونات` | `crum.impersonate` | دالة |
