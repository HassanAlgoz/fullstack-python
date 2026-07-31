# لغة المحتوى

## لغة المحتوى: HTML

**لغة HTML** (HyperText Markup Language): هي لغة بناء صفحات المواقع الإلكترونية؛ تصف عناصر الصفحة ومحتواها، وروابطها وتفاعلها، واسمها ومعلوماتٍ أخرى عنها.

## العنصر

ومن أهم عناصر اللغة التي أعطت الشبكة اسمها؛ عنصر الرابط `<a>` وهو الذي به يتم الانتقال من صفحة إلى أخرى عن طريق الرابط الذي يعيَّن كقيمة للخاصية `href`.

ومن العناصر أيضًا ما هو تنسيقي مثل **عنصر الفقرة** `<p>` من **(Paragraph)**، فتكون المسافة بين الفقرتين أكبر من المسافة بين سطور نفس الفقرة الواحدة.

```html
<p>
  يمكنك قراءة كتاب
  <a href="https://halgoz.quarto.pub/pythonia/">
    المقدمة البايثونية للبرمجة باللغة العربية
  </a>
  كمقدمة لهذه المادة
</p>
```

فإذا ما وضعت هذا النص في ملف وسميته -مثلاً- `demo.html` ثم فتحته بواسطة المتصفِّح، فإنك سترى مثل هذا النص، وفيه رابط إذا ضغطت عليه يتم توجيهك إلى العنوان الذي حددنها:

![](../../assets/009_a_tag_demo.png)

### الابتداء والانتهاء والمضمون والخصائص

ولاحظ أن العنصر مكوَّن من علامة ابتداء `<p>` ويعتبر ما بعدها **ضمنها** إلى أن تصل إلى علامة الانتهاء `<p/>` التي تختلف بوجود `/` سابقة لاسم العلامة.

## عناصر التحكم

**عنصر الارتكاز** `<a>` (وهو الذي يصف ما نسميه **الرابط**) يستجيب للمستخدم عند الضغط عليه بثلاثة خطوات:

1. سحب المورِد المحدد في الخاصية `href="..."` بمعنى (Hypertext Reference)
2. إزالة الصفحة الحالية
3. وضع الصفحة الجديدة الممثلة بالمورِد القادم

## العناوين

**المورِد (Resource)**: هو تمثيل لبيانات: كصفحة أو جزءٍ منها أو صورة أو مقطع. ثم توسع المصطلح ليشمل حتى المعالجة: كإرسال رسالة نصيَّة أو إشعال ضوء أو إيقاف جهاز.

وأما **محدد المورد الموحَّد (Uniform Resource Locator - URL)** فهو حروف تحدد موقع هذا المورد من الشبكة؛ والاسم المتداوُل له: **الرابط** (Link).

مثلاً، عندما تحفظُ صفحة مكتبة بايثون الأصلية في المراجِع فإن الرابط المؤدي إلى تلك الصفحة هو هذا:

```
https://docs.python.org/dev/library/
```

وهو ثلاثة أجزاء:

الأول: كلمة `https` تحدد البروتوكول، وهو المناسب لمواقع الشبكة. لكنك قد ترى فرقًا بين `http` و `https` بإضافة حرف الـ(`s`) إشارةً إلى أن الثاني يتم تشفير البيانات فيه بين الخادم والعميل.

الثاني: **النطاق (Domain)**: ويدلُّ على موضِع الخادم من الشبكة. وصيغته من الأخص إلى الأعم: `docs` فرعٌ عن `python` وهو الاسم الذي تم حجزه في إحدى نطاقات الشبكة الكبرى التي منها: `org` (ومثله: `com` و `net`) والتي تتحكَّمُ بها جهات منظِّمة للبنية التحتية لشبكة الإنترنت.

الثالث: **المسار (Path)**: `/dev/library/` وهو ما نضعه في تطبيقنا كطريقة لاختيار الصفحة.

ونتيجة إداخل هذا الرابط في المتصفِّح؛ فإنه يطلب الخادم على ذلك العنوان؛ فيستقبل الخادم طلبه ويعالجه ويجيبه بصفحة HTML.

## عناصر ليس لها مضمون

ومن العناصر ما له علامة واحدة لأنه لا يتضمَّن شيئًا داخله، مثل علامة **الكسر** `<br>` من (Break) الذي يدل على نهاية السطر في نحو المثال التالي:

```html
<p>
  هذا السطر الأول <br />
  ثم يتبعه السطر الثاني
</p>
```

ومما يجدر بالذكر أن المسافات والفراغات في HTML لا اعتبار لها في الأغلب، وإنما العبرة بالعناصر.

وانظر [مرجع العناصر](https://developer.mozilla.org/en-US/docs/Web/HTML/Element) في شبكة موزيلا للمطورين (MDN)
للاطلاع على جميع العناصر التي قد تم تعريفها في لغة HTML؛ وتم الاتفاق على معناها بين المتصفحات الكبرى (Chrome, Firefox, Safari, Edge, وغيرها).

## العنصر الكتلة

تختلف الطريقة التي يظهر بها العنصر في الصفحة. فمن العناصر ما هو:

1. [**كتلة** (block)](https://developer.mozilla.org/en-US/docs/Glossary/Block-level_content) يتطلب لنفسه مساحة مستطيلة خاصة
2. [**في السطر** (inline)](https://developer.mozilla.org/en-US/docs/Glossary/Inline-level_content) ينساق ضمن العناصر التي في نفس السطر

في هذا المثال انسياق علامة الخط السميك `<b>` ضمن عنصر الفقرة `<p>` على النحو التالي:

```html
<p>Hello <b>boldy</b>, how are you?</p>
<p>This is another paragaph</p> <p>And this is a third paragaph</p>
```

ولاحظ أن كل فقرة لها مساحتها الخاصة، فليست هي تكملة لنفس السطر.
وإن كانت في النص البرمجي على نفس السطر؛ فالعبرة بحقيقة العنصر لا بطريقة كتابته.

وانظر [مختصر العناصر](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet) في شبكة موزيلا للمطورين (MDN)
حيث يتسنى لك **معرفة العنصر المقابل للمعنى الذي في ذهنك وتريد التعبير عنه** في لغة HTML.

## العناصر الوسيطة

ومن خصائص هذه اللغة أنها **وسيطة**؛ بمعنى أنها تتضمَّنُ عناوين لمحتوىً إضافي. 

أي أن صفحة HTML مثل القالب الذي يصف ما يجب أن يتم تنزيله وإثباته في موضعه من الصفحة، والمتصفح عليه أن يلتزم بذلك ويعرضها للمستخدم.

وقد تأتي العناصر من خوادم مختلفة أو تأتي كلها من نفس الخادم، المهم أنها ستُجمَع وتُعرَض على المستخدم كما تم وصفها.

![](../../assets/web/hypermedia_html.png)

نحو الصُّوَر. فإن المتصفِّح حين ينزِّل نص HTML يمرُّ عليه **عنصر الصورة** `<img>` فيقوم بتنزيل هذا المورد من ذلك العنوان وعرضه في نفس الصفحة:

```html
<img
  src="https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_are_hyperlinks/link-1.png"
  width=320
  height=640
/>
```

جرب: انسخ هذا النص في ملف `demo-img-tag.html` -مثلاً- ثم افتح الملف بالمتصفح وسترى الصورة تظهر حيث وضعتها. وجرب أن تنسخ رابط صورة أخرى (Copy image address) من الشبكة وتضعه مكان هذا الرابط لترى النتيجة:

![](../../assets/011_copy_image_address.png)

## عناصر وسيطة أخرى

### عناصر الصوت والفيديو

ومثلها من العناصر أيضًا: الصوت `<audio>` والفيديو `<video>` فإنه يترتب على مجرد وجودها في الصفحة أن يقوم المتصفِّحُ بطلبها ثم عرضُها ضمن الصفحة التي هي فيها دون انتقال لصفحة أخرى.

![](../../assets/web/multimedia.png)

### عنصر الإطار

ومن العناصر ما يعرِض نافذةً لصفحة أخرى؛ وهو **الإطار المضمَّن (Inline Frame)** من صفحة أخرى، بحيث يتم سحبه وعرضه في نفس الصفحة هذه ولا نحتاج أن ننتقل إليها؛ وذلك بعلامة [`<iframe>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe)، فمثلاً مقطع الفيديو من اليوتيوب يتم عرضه في نافذة تجعلك تنظر من خلال هذا الموقع إلى موقع يوتيوب مباشرة، على النحو التالي:

```html
<iframe
  width="560"
  height="315"
  src="https://www.youtube.com/embed/k0vnA1PEIbw?si=WW4p4qeN53qmEhLh"
  title="YouTube video player"
  frameborder="0"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
  referrerpolicy="strict-origin-when-cross-origin"
  allowfullscreen
>
</iframe>
```

وطريقة الوصول إلى مثل هذا النص في اليوتيوب مثلاً: الضغط على زر المشاركة ثم تجد الخيار **Embed** في الجهة اليسرى من هذه الصورة:

![](../../assets/012_share_embed.png)

ليظهر كمثل هذا:


<center>

<iframe width="560" height="315" src="https://www.youtube.com/embed/k0vnA1PEIbw?si=WW4p4qeN53qmEhLh" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

[شاهد المقطع على اليوتيوب](https://www.youtube.com/watch?v=k0vnA1PEIbw)

</center>

## الخصائص

تعيَّن الخصائص في علامة الابتداء للعنصر،
وهي على نوعين:

الأول: **سمة وجودية**، مثل: `<img hidden>`

الثاني: **سمة مرتبطة بقيمة**، مثل: `<input type="checkbox">` ..<br>
ورأينا ذلك في `<html lang="ar">` وكذلك في `<body dir="rtl">`

وانظر [مرجع الخصائص](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes) في شبكة موزيلا للمطورين (MDN)،
للبحث لاحقًا في أي سمة تريد معرفة معناها.

## صفحة كاملة

ينقسم النص في HTML إلى رأس وجسد:

1. **الرأس** `<head>` فيه معلومات عن الصفحة
2. **الجسد** `<body>` فيه المكونات الظاهرة في الصفحة

وفيما يلي نستعرض كيف تصف لغة HTML صفحة وتضع فيها العناصر. جرب انسخ النص التالي وضعه في ملف `page.html` وافتحه بالمتصفح:

```html
<!doctype html>
<html lang="ar">
  <head>
    <meta charset="utf-8" />
    <title>ما هي الروابط؟</title>
  </head>
  <body dir="rtl">
    <h1>أنواع الروابط</h1>

    <h2>الرابط الداخلي</h2>
    <p>
      الرابط الذي يربط بين صفحتين إلكترونيتين تنتميان إلى نفس الموقع الإلكتروني
      يُسمى
      <b>رابطًا داخليًا</b>. بدون الروابط الداخلية، لا يوجد ما يُسمى بموقع
      إلكتروني (إلا إذا كان موقعًا من صفحة واحدة بالطبع).
    </p>

    <h2>الرابط الخارجي</h2>
    <p>
      هو رابط من صفحتك الإلكترونية إلى صفحة إلكترونية خاصة بشخص آخر. بدون
      الروابط الخارجية، لا وجود للويب، لأن الويب عبارة عن شبكة من الصفحات
      الإلكترونية. استخدم الروابط الخارجية لتوفير معلومات إضافية بخلاف المحتوى
      المتوفر عبر صفحتك الإلكترونية.
    </p>

    <h2>الروابط الواردة (الخلفية)</h2>
    <p>
      هو رابط من صفحة إلكترونية لشخص آخر إلى موقعك. إنه عكس الرابط الخارجي. لاحظ
      أنك لست مضطرًا لإنشاء رابط في المقابل عندما يقوم شخص ما بإنشاء رابط
      لموقعك.
    </p>
  </body>
</html>
```

وفيما يلي شرح هذه العناصر واحدًا تلو الآخر:

- أولاً: `<!doctype html>` وهي تعليمة (وليست بعنصر) تخبر المتصفِّح أن هذا مستند بلغة HTML المتفق عليها.
- ثانيًا: `<html lang="ar">` **الجذر** الذي يحتوي على **الرأس** (`<head>`) و **الجسد** (`<body>`)
  - فأما **السمة** `lang="ar"` في العنصر **الجذر** (`<html>`) فهي تعرف اللغة المستخدمة في المستند؛ في هذه الحالة العربية. وهذا يفيد -مثلاً- محركات البحث في تصنيف الصفحة بحسب اللغة.
  - رابعًا: `<head>` وهو **الرأس** الذي يحتوي على **العنوان** (`<title>`) و **المعلومات** (`<meta>`)
    - وفيه: [`<title>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/title): عنوان الصفحة على الشريط العلوي
    - ثم: [`<meta>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/meta): حيث تتضمن هذه العلامات **معلومة** عن المستند مثل: `charset="utf-8"` تعني أن الصفحة تستخدم ترميز الحروف `utf-8` للحروف العربية وغيرها
  - خامسًا: `<body>` وهو **الجسد** الذي يحتوي على **العناصر** (`<h1>`, `<h2>`, `<p>`) وغيرها:
    - **سمة الاتجاه** `dir="rtl"` تعني أن النص يتم قراءته من اليمين إلى اليسار. والأصل هو `dir="ltr"` للنص من اليسار إلى اليمين.
    - وفيه: [`<h1>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/Heading_Elements): **عنوان** من الدرجة الأولى (رئيسي)
    - ثم: [`<h2>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/Heading_Elements): **عنوان** من الدرجة الثانية (فرع من الرئيسي)
    - ثم: [`<p>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/p): **فقرة** (Paragraph)
    - ثم: [`<b>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/b): **غليظ** (Bold)؛ أي أن العنصر يظهر بارزًا للقارئ بخط عريض

وهذا مثال آخر، فيه عناصر أخرى:

```html
<!doctype html>
<html lang="ar">
  <head>
    <meta charset="utf-8" />
    <title>ما هي الروابط؟</title>
  </head>
  <body dir="rtl">
    <h1>أعمدة الويب الثلاثة</h1>

    <p>
      في عام 1989، تحدث تيم بيرنرز-لي، مخترع الويب، عن
      <strong>الأعمدة الثلاثة التي يقوم عليها الويب</strong>:
    </p>

    <ol>
      <li>
        <a href="https://developer.mozilla.org/en-US/docs/Glossary/URL"
          >URL (نظام العنونة الموحد)</a
        >
        : وهو نظام عناوين يتتبع مستندات الويب.
      </li>
      <li>
        <a href="https://developer.mozilla.org/en-US/docs/Glossary/HTTP"
          >HTTP (بروتوكول نقل النص التشعبي)</a
        >
        : وهو بروتوكول نقل للعثور على المستندات عند إعطاء عناوين URL الخاصة بها.
      </li>
      <li>
        <a href="https://developer.mozilla.org/en-US/docs/Glossary/HTML"
          >HTML (لغة ترميز النص التشعبي)</a
        >
        : وهو تنسيق مستند يسمح بوجود الارتباطات التشعبية المضمنة.
      </li>
    </ol>

    <ul>
      <li>تبرز الروابط عن النص المحيط بها بكونها مسطرة وباللون الأزرق.</li>
      <li>
        اضغط أو انقر على الرابط لتفعيله، أو إذا كنت تستخدم لوحة المفاتيح، اضغط
        على مفتاح Tab حتى يصبح الرابط في التركيز ثم اضغط على <kbd>Enter</kbd> أو
        <kbd>Spacebar</kbd>.
      </li>
    </ul>

    <img
      src="https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_are_hyperlinks/link-1.png"
    />

    <p><b>تنبيه:</b> قد يكون الصوت عاليًا</p>

    <audio
      controls
      src="https://upload.wikimedia.org/wikipedia/commons/0/0c/Meow_domestic_cat.ogg"
    ></audio>
  </body>
</html>
```

وأما العناصر الأخرى في الصفحة فهي:

- فيه: [`<ol>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/ol): قائمة مرتبة (Ordered List)
- ثم: [`<ul>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/ul): قائمة غير مرتبة (Unordered List)
  - ثم: [`<li>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/li): أحد عناصر القائمة (List Item)
- ثم: [`<kbd>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/kbd): مفتاح (Keyboard)
- ثم: [`<b>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/b): غليظ (Bold)

---

وإليك مرجع [لكل العناصر ومعانيها على موقع شبكة موزيلا للمطورين](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet).

وإذا أردت دروسًا أكثر في لغة HTML فإليك هذه الروابط:

- شبكة موزيلا للمطورين [(MDN)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content)،
  والتي تتضمن:
  - [الدروس (Tutorials)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content#tutorials_and_challenges)
  - [المرجع (Reference)](https://developer.mozilla.org/en-US/docs/Web/HTML#reference)
  - [الأدلة (Guides)](https://developer.mozilla.org/en-US/docs/Web/HTML#guides)
- [دروس W3Schools](https://www.w3schools.com/html/default.asp)
- [دروس Web.dev](https://web.dev/learn/html)
