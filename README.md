# مكتبة vellox للغة APL

مكتبة vellox للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vellox`.

## التثبيت

```
عمار مكتبة تحميل vellox
```

أو من داخل مشروعك:

```apl
استورد vellox
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vellox`، فلازم تكون متسطبة:

```
pip install vellox
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 29، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيلوكس_أنواع_ASGI` | `vellox.types.ASGI` | دالة |
| `فيلوكس_أنواع_إعداد` | `vellox.types.Config` | دالة |
| `فيلوكس_أنواع_ريسبونس` | `vellox.types.Response` | دالة |
| `فيلوكس_أنواع_هاندلير` | `vellox.types.Handler` | دالة |
| `فيلوكس_أنواع_هاندلير_ينفير` | `vellox.types.Handler.infer` | دالة |
| `فيلوكس_ادابتير_فيلوكس` | `vellox.adapter.Vellox` | دالة |
| `فيلوكس_ادابتير_فيلوكس_هاندلير` | `vellox.adapter.Vellox.handler` | دالة |
| `فيلوكس_ادابتير_فيلوكس_ينفير` | `vellox.adapter.Vellox.infer` | دالة |
| `فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة` | `vellox.protocols.lifespan.LifespanCycle` | دالة |
| `فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_حالة` | `vellox.protocols.lifespan.LifespanCycleState` | دالة |
| `فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_ريسيف` | `vellox.protocols.lifespan.LifespanCycle.receive` | دالة |
| `فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_ستارتوب` | `vellox.protocols.lifespan.LifespanCycle.startup` | دالة |
| `فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_سيند` | `vellox.protocols.lifespan.LifespanCycle.send` | دالة |
| `فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_شغّل` | `vellox.protocols.lifespan.LifespanCycle.run` | دالة |
| `فيلوكس_بروتوكولس_ليفيسبان_ليفيسبان_دورة_شوتدون` | `vellox.protocols.lifespan.LifespanCycle.shutdown` | دالة |
| `فيلوكس_بروتوكولس_هتب_HTTP_دورة` | `vellox.protocols.http.HTTPCycle` | دالة |
| `فيلوكس_بروتوكولس_هتب_HTTP_دورة_حالة` | `vellox.protocols.http.HTTPCycleState` | دالة |
| `فيلوكس_بروتوكولس_هتب_HTTP_دورة_ريسيف` | `vellox.protocols.http.HTTPCycle.receive` | دالة |
| `فيلوكس_بروتوكولس_هتب_HTTP_دورة_سيند` | `vellox.protocols.http.HTTPCycle.send` | دالة |
| `فيلوكس_بروتوكولس_هتب_HTTP_دورة_شغّل` | `vellox.protocols.http.HTTPCycle.run` | دالة |
| `فيلوكس_هاندليرس_جكب_GCP` | `vellox.handlers.gcp.GCP` | دالة |
| `فيلوكس_هاندليرس_جكب_GCP_ينفير` | `vellox.handlers.gcp.GCP.infer` | دالة |
| `فيلوكس_هاندليرس_وتيلس_جلب_سيرفير_اند_بورت` | `vellox.handlers.utils.get_server_and_port` | دالة |
| `فيلوكس_هاندليرس_وتيلس_ستريب_مسار` | `vellox.handlers.utils.strip_path` | دالة |
| `فيلوكس_هاندليرس_وتيلس_هاندل_استثناء_هيديرس` | `vellox.handlers.utils.handle_exclude_headers` | دالة |
| `فيلوكس_يكسيبتيونس_كونفيجوراتيون_خطأ` | `vellox.exceptions.ConfigurationError` | دالة |
| `فيلوكس_يكسيبتيونس_ليفيسبان_فيلور` | `vellox.exceptions.LifespanFailure` | دالة |
| `فيلوكس_يكسيبتيونس_ليفيسبان_ونسوبورتيد` | `vellox.exceptions.LifespanUnsupported` | دالة |
| `فيلوكس_يكسيبتيونس_ونيكسبيكتيد_ميساج` | `vellox.exceptions.UnexpectedMessage` | دالة |
