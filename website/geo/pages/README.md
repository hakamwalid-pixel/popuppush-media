# صفحة إجابة ١: السعر (عربي + إنجليزي)

**الحالة:** حكم وافق ١١ ديسمبر، وانبعتت لمحمود على واتساب الساعة ٣:٢٩ العصر.

| الملف | الاستعمال |
| --- | --- |
| `price-ar.md` | محتوى صفحة `/price/` (العنوان والوصف بالأعلى) |
| `price-en.md` | محتوى صفحة `/en/price/` |
| `price-ar-jsonld.html` | بالـ`<head>` لصفحة `/price/` |
| `price-en-jsonld.html` | بالـ`<head>` لصفحة `/en/price/` |

## المطلوب من المطوّر
1. صفحتين جداد بنفس تصميم الموقع: `/price/` (عربي) و`/en/price/` (إنجليزي)، مع `canonical` و`hreflang` بين الاتنين.
2. العنوان والوصف من أعلى ملف كل صفحة (`title`، `meta_description`).
3. الصق الـJSON-LD بالـ`<head>`.
4. ضيف الصفحتين لـ`ROUTES` بسكربت الـprerender، ولـ`sitemap.xml` (مع `lastmod`)، وسطر بـ`llms.txt`.
5. رابط من قسم الأسعار بالصفحة الرئيسية: «كيف نحسبها لمكانك؟» ← `/price/` (وبالإنجليزي «How we price it» ← `/en/price/`).

## التأكد بعد النشر
```bash
curl -s https://popuppush.com/price/ | grep -c "50 ريالاً للشاشة شهرياً"
curl -s https://popuppush.com/en/price/ | grep -c "SAR 50 per screen per month"
```
