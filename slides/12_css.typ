#import "/template/slides-preamble.typ": lesson-deck

#show: lesson-deck.with(
  title: [لغة التصفيف],
  subtitle: [ورشة بايثون الشاملة],
  institution: none,
  author: none,
)


= مسار العمل للطالب

== نبذة

راجع #link("hands-on_instructions.md")[تعليمات العمل العملي] للإعداد
الأولي والتنقل بين الوسوم والتعافي من الأخطاء.

- *ابدأ من:* `kf-05-static-html`
- *الهدف:* إضافة ملفات CSS وربطها بصفحات HTML.
- *ضع CSS المشترك في:* `static/styles.css` ما لم يطلب الدرس
  أنماطًا inline صراحة.
- *تحقق بـ:* تحديث المتصفح والتأكد من ظهور التغييرات البصرية.
- *قارِن بـ:* `kf-06-css-basics`

#line(length: 100%, stroke: 0.5pt + luma(180))

= لغة CSS

== نبذة

*لغة CSS* (Cascading Style Sheets): تَصِفُ طريقة العرض البصري (الخط
واللون والحدود وحتى الحركة) وحتى كيفية إخراج الصفحة للطباعة.

فإذا كانت لغة HTML تعنى بالجوهر والحقيقة، فإن لغة CSS تعنى بالمظهر
والصورة.

أما من ناحية اللغة فهي شيئان:

+ *المحددات* (Selectors): وهي طريقة لاختيار العناصر التي نريد
  تعيين خصائصها
+ *الخصائص* (Properties): وهي كل جملة تعين صفة للعناصر المحددة

وذلك على النحو التالي:

\`\`\`css

p { font-family: sans-serif; color: red; }

---

li { background-color: greenyellow; border: 1px solid black;
margin-bottom: 5px; }

\`\`\`

- فهاهنا لدينا المحدد الأول `p` أي: حدد جميع الفقرات.

- والخصائص:

  + عائلة الخط: `font-family: sans-serif;`
  + ولون الخط: `color: red;`

ثم:

- المحدد الثاني `li`: أي: حدد جميع *عناصر* القائمة

- وفيها خصائص:

  + لون الخلفية: `background-color: greenyellow;`
  + حدودها: `border: 1px solid black;`
  + المسافة بينها: `margin-bottom: 5px;`

= تطبيق صفحة الخصائص على صفحة العناصر

== نبذة

وتوضع في ملف مثل: `styles.css` ويُشار إليها في *وصف الصفحة* في
الرأس (`<head>`) في عنصر
#link("https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link")[`<link>`]
على النحو التالي:

```html

<head>
  <link rel="stylesheet" href="styles.css" />
</head>
```

كما يلي:

\`\`\`html

---

\<!doctype html\>
أذكار بعد الصلاة
سبحان الله 33
الحمد لله 33
الله أكبر 33
\`\`\`

أو قد تضاف في الرأس مباشرة بعنصر
#link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Getting_started#adding_css_to_our_document")[`<style>`]:

\`\`\`html

---

\`\`\`

أو قد تكون في العنصر نفسه. ولا ننصح به *إلا أن يكون العنصر شاذًّا
لا يشترك معه غيره في شيء من القواعد البتة*:

\`\`\`html

---

انظر كتاب البايثونية ففيه نتعلم البرمجة باللغة العربية.
\`\`\`

= تخصيص أصناف وإسناد عناصر إليها

== نبذة

تعرَّف *الأصناف* (Classes) في لغة CSS بنقطة (`.`) متبوعة باسم
الصنف. وفيما يلي مثال نعرف فيه ثلاثة أصناف:

+ `small`
+ `big`
+ `highlight`

```css

.small {
  font-size: 16px;
}

.big {
  font-size: 24px;
}

.highlight {
  color: yellow;
  background-color: red;
}
```

ثم ندرج بعض العناصر في بعض هذه الأصناف، وذلك بتعيين خاصية `class`
للعنصر، وتُفصَل بالمسافة إن تعددت:

\`\`\`html

الفقرة الأولى

---

العنصر الأول
العنصر الثاني
\`\`\`

= أطر العمل ضمن CSS

== نبذة

وإليك أشهر ثلاث أطر عمل في لغة التصفيف (CSS) -وذلك
#link("https://ossinsight.io/collections/css-framework/")[طبقًا لـOSS Insight]-:

+ #link("https://github.com/twbs/bootstrap")[بوت ستراب (Bootstrap)]:
  Build fast, responsive sites with Bootstrap
+ #link("https://github.com/tailwindlabs/tailwindcss")[تيل وند (Tailwind CSS)]:
  A utility-first CSS framework for rapid UI development
+ #link("https://github.com/jgthms/bulma")[بولما (Bulma)]: Modern CSS
  framework based on Flexbox

---

#line(length: 100%, stroke: 0.5pt + luma(180))

= مراجع

== نبذة

يجب أن تتقن *المحددات*
(#link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Basic_selectors")[Selector]).

وأما *الخصائص* (Properties) فهي كثيرة وفي ازدياد، ومن أمثلتها:

- #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Backgrounds_and_borders")[الخلفيات والحدود]
- #link("https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_animations")[المؤثرات بصرية]
- *النص المكتوب*:

---

- #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#fonts")[نوع الخط ولونه]
  - #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#font_families")[وعائلته]
  - #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#font_size")[وحجمه]
  - #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#font_style_font_weight_text_transform_and_text_decoration")[وشكله وزخرفته]
  - #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#text_layout")[وموضعه وتوزيعه]
  - #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#line_height")[ومسافاته الطولية]
  - #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#other_properties_worth_looking_at")[وغير ذلك].

---

- *القائمة*:

---

- #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists#a_simple_list_example")[نوعها]
  - #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists#handling_list_spacing")[والمسافة بين عناصرها]
  - #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists#list-specific_styles")[شكل العلامة وموضعها]
  - #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists#controlling_list_counting")[وبداية الترقيم فيها]
  - #link("https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists#styling_a_nested_list")[وتضمين قائمة في قائمة].
