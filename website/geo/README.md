# PopupPush — تعديلات الظهور بمحركات البحث والذكاء الاصطناعي (GEO / AEO)

**التاريخ:** 7 ديسمبر 2026 · **للمطوّر** · **الوقت المتوقع:** 2–4 ساعات

## المشكلة (مفحوصة على الموقع المنشور)

popuppush.com مبني كـ SPA (Vite). الـHTML اللي بيرجع من السيرفر فيه **81 حرف نص بس** (العنوان والشعار)،
وكل المحتوى (6,900+ حرف: المزايا، الأسعار، الأسئلة الشائعة) بيتبنى بالـJavaScript بالمتصفح.

زواحف الذكاء الاصطناعي (GPTBot، ClaudeBot، PerplexityBot وغيرها) غالباً ما بتشغّل JavaScript،
فبتشوف الموقع فاضي. لهيك PopupPush ما بيطلع بإجابات ChatGPT وClaude وPerplexity.

اللي **موجود وسليم** وما بدّه تعديل: robots.txt (بيسمح للكل)، hreflang، صفحة /en/، وOrganization JSON-LD.

## المطلوب (4 خطوات)

### 1) Prerender بعد البناء — الأهم
- انسخ `scripts/prerender.mjs` لجذر المشروع.
- `npm i -D playwright` ثم `npx playwright install chromium` (مرة وحدة على جهاز/سيرفر البناء).
- بـ`package.json`:
  ```json
  "build": "vite build && node scripts/prerender.mjs"
  ```
- السكربت بيفتح كل صفحة (`/`، `/en/`، `/privacy`) بمتصفح، وبيحفظ الـHTML الكامل بـ`dist/`.
  الموقع بيشتغل للزبون متل ما هو (React بيرجع يرسم فوقه)، بس الزاحف بيلاقي النص كامل.
- السكربت بيشيل أي سكربت انضاف وقت التشغيل (Analytics…) عشان ما يتكرر، وبيوقف البناء إذا صفحة طلعت فاضية.
- أي صفحة جديدة: ضيفها بـ`ROUTES` بأول السكربت.
- **انفحص** على بيئة الاختبار: Vite + React، 3 صفحات، الزبون بيشوف عنوان واحد بدون أخطاء.

**التأكد بعد النشر:**
```bash
curl -s https://popuppush.com/ | grep -c "في أغلب الحالات"   # لازم يطلع 1 أو أكثر
curl -s https://popuppush.com/en/ | grep -c "in most cases"
```

> إذا الاستضافة فيها Prerender جاهز (Netlify/Vercel/Cloudflare) أو بدكم تنقلوا لـSSG/SSR، هاد كمان بيحل المشكلة. المهم النتيجة: النص بالـHTML.

### 2) بيانات منظّمة (JSON-LD)
- الصق محتوى `jsonld/jsonld-ar.html` بالـ`<head>` لصفحة `/`، و`jsonld/jsonld-en.html` بصفحة `/en/`.
- **خلّي** Organization الموجود متل ما هو — الجديد بيكمّله (LocalBusiness + SoftwareApplication مع الأسعار + FAQPage).
- الأسئلة الشائعة بالـJSON-LD هي نفس نص الموقع حرفياً. أي تعديل على الأسئلة أو الأسعار بالموقع لازم ينعدّل هون كمان.
- التأكد: https://validator.schema.org و https://search.google.com/test/rich-results

### 3) llms.txt
- انسخ `public/llms.txt` لمجلد `public/` بالمشروع.
- حالياً `/llms.txt` بيرجع الصفحة الرئيسية (200) بسبب الـSPA fallback. بعد النسخ لازم يرجع نص عادي:
  ```bash
  curl -sI https://popuppush.com/llms.txt | grep -i content-type   # text/plain
  ```

### 4) sitemap.xml
- استبدل `public/sitemap.xml` بالملف الجديد (نفس الصفحات + `lastmod`).
- حدّث `lastmod` كل ما تتغيّر صفحة.

## بعد النشر (عند فريق PopupPush)
- تسجيل الموقع بـGoogle Search Console وBing Webmaster Tools وإرسال الـsitemap (Bing هو مصدر بحث ChatGPT).
- فحص كل أسبوعين: 10 أسئلة على ChatGPT وClaude وGemini وPerplexity.

## الملفات
| الملف | وين بيروح |
| --- | --- |
| `scripts/prerender.mjs` | جذر المشروع → `scripts/` |
| `jsonld/jsonld-ar.html` | `<head>` لصفحة `/` |
| `jsonld/jsonld-en.html` | `<head>` لصفحة `/en/` |
| `public/llms.txt` | `public/` |
| `public/sitemap.xml` | `public/` (بدل القديم) |
