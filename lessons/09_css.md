# لغة التصفيف

## مسار العمل للطالب

راجع [تعليمات العمل العملي](hands-on_instructions.md) للإعداد الأولي والتنقل بين الوسوم والتعافي من الأخطاء.

- **ابدأ من:** `kf-05-static-html`
- **الهدف:** إضافة ملفات CSS وربطها بصفحات HTML.
- **ضع CSS المشترك في:** `static/styles.css` ما لم يطلب الدرس أنماطًا inline صراحة.
- **تحقق بـ:** تحديث المتصفح والتأكد من ظهور التغييرات البصرية.
- **قارِن بـ:** `kf-06-css-basics`

---

## لغة CSS

**لغة CSS** (Cascading Style Sheets): تَصِفُ طريقة العرض البصري (الخط واللون والحدود وحتى الحركة) وحتى كيفية إخراج الصفحة للطباعة.

فإذا كانت لغة HTML تعنى بالجوهر والحقيقة، فإن لغة CSS تعنى بالمظهر والصورة.

أما من ناحية اللغة فهي شيئان:

1. **المحددات** (Selectors): وهي طريقة لاختيار العناصر التي نريد تعيين خصائصها
2. **الخصائص** (Properties): وهي كل جملة تعين صفة للعناصر المحددة

وذلك على النحو التالي:

```css
p {
  font-family: sans-serif;
  color: red;
}

li {
  background-color: greenyellow;
  border: 1px solid black;
  margin-bottom: 5px;
}
```

- فهاهنا لدينا المحدد الأول `p` أي: حدد جميع الفقرات.
- والخصائص:
  1. عائلة الخط: `font-family: sans-serif;`
  2. ولون الخط: `color: red;`

ثم:

- المحدد الثاني `li`: أي: حدد جميع **عناصر** القائمة
- وفيها خصائص:
  1. لون الخلفية: `background-color: greenyellow;`
  2. حدودها: `border: 1px solid black;`
  3. المسافة بينها: `margin-bottom: 5px;`

## تطبيق صفحة الخصائص على صفحة العناصر

وتوضع في ملف مثل: `styles.css` ويُشار إليها في **وصف الصفحة** في الرأس (`<head>`) في عنصر [`<link>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link) على النحو التالي:

```html
<head>
  <link rel="stylesheet" href="styles.css" />
</head>
```

كما يلي:

```html
<!doctype html>
<html lang="ar">
  <head>
    <link rel="stylesheet" href="styles.css" />
  </head>
  <body dir="rtl">
    <p>أذكار بعد الصلاة</p>
    <ul>
      <li>سبحان الله 33</li>
      <li>الحمد لله 33</li>
      <li>الله أكبر 33</li>
    </ul>
  </body>
</html>
```

أو قد تضاف في الرأس مباشرة بعنصر [`<style>`](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Getting_started#adding_css_to_our_document):

```html
<head>
  <style>
    p {
      font-family: sans-serif;
      color: red;
    }

    li {
      background-color: greenyellow;
      border: 1px solid black;
      margin-bottom: 5px;
    }
  </style>
</head>
```

أو قد تكون في العنصر نفسه. ولا ننصح به **إلا أن يكون العنصر شاذًّا لا يشترك معه غيره في شيء من القواعد البتة**:

```html
<p style="font-family: sans-serif; color: red;">
  انظر كتاب
  <a href="https://halgoz.quarto.pub/pythonia/">البايثونية</a>
  ففيه نتعلم البرمجة باللغة العربية.
</p>
```

## تخصيص أصناف وإسناد عناصر إليها

تعرَّف **الأصناف** (Classes) في لغة CSS بنقطة (`.`) متبوعة باسم الصنف. وفيما يلي مثال نعرف فيه ثلاثة أصناف:

1. `small`
2. `big`
3. `highlight`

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

ثم ندرج بعض العناصر في بعض هذه الأصناف، وذلك بتعيين خاصية `class` للعنصر، وتُفصَل بالمسافة إن تعددت:

```html
<p class="highlight">الفقرة الأولى</p>

<ul>
  <li class="small highlight">العنصر الأول</li>
  <li class="highlight big">العنصر الثاني</li>
</ul>
```

## أطر العمل ضمن CSS

وإليك أشهر ثلاث أطر عمل في لغة التصفيف (CSS) -وذلك [طبقًا لـOSS Insight](https://ossinsight.io/collections/css-framework/)-:

1. [بوت ستراب (Bootstrap)](https://github.com/twbs/bootstrap): Build fast, responsive sites with Bootstrap
2. [تيل وند (Tailwind CSS)](https://github.com/tailwindlabs/tailwindcss): A utility-first CSS framework for rapid UI development
3. [بولما (Bulma)](https://github.com/jgthms/bulma): Modern CSS framework based on Flexbox

---

## مراجع

يجب أن تتقن **المحددات** ([Selector](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Basic_selectors)).

وأما **الخصائص** (Properties) فهي كثيرة وفي ازدياد، ومن أمثلتها:

- [الخلفيات والحدود](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Backgrounds_and_borders)
- [المؤثرات بصرية](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_animations)
- **النص المكتوب**:
  - [نوع الخط ولونه](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#fonts)
  - [وعائلته](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#font_families)
  - [وحجمه](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#font_size)
  - [وشكله وزخرفته](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#font_style_font_weight_text_transform_and_text_decoration)
  - [وموضعه وتوزيعه](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#text_layout)
  - [ومسافاته الطولية](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#line_height)
  - [وغير ذلك](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals#other_properties_worth_looking_at).
- **القائمة**:
  - [نوعها](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists#a_simple_list_example)
  - [والمسافة بين عناصرها](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists#handling_list_spacing)
  - [شكل العلامة وموضعها](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists#list-specific_styles)
  - [وبداية الترقيم فيها](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists#controlling_list_counting)
  - [وتضمين قائمة في قائمة](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Styling_lists#styling_a_nested_list).
