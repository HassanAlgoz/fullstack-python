#import "/template/slides-preamble.typ": lesson-deck

#show: lesson-deck.with(
  title: [الواجهة الأمامية],
  subtitle: [Frontend],
  institution: none,
  author: [حسان بن أنس القوز],
)

= الموقع الإلكتروني

== متصفح الويب (Web Browser)

#figure(
  image("/assets/web/browsers.png", height: 90%),
  caption: [متصفح الويب.]
)


== العنوان الإلكتروني

تخزن المواقع في الشبكة بأرقام فريدة تسمى *عناوين IP* وهي تشبه أرقام الهاتف المسجَّلة بأسماء الأشخاص.

ثم يقوم صاحب الموقع بتسجيل *اسم النطاق (Domain Name)* الذي يربط ذلك الرقم باسم يسهل تذكره.

#figure(
  image("/assets/web/dns_url_ip_mapping.png", height: 65%),
  caption: [يتم توجيه المتصفح بناءً على الارتباط بين اسم النطاق وعنوان IP.]
)

== خارطة الموقع الإلكتروني

يتألف *الموقع الإلكتروني (Web Site)* من *صفحات إلكترونيَّة (Web Page)* ويمكن تصوُّرها كشجرة تمثِّل *خارطة الموقع (Site Map)* بهذا الشكل:

#figure(
  image("/assets/web/sitemap.png"),
  caption: [خارطة الموقع.]
)

== شريط التنقل



#grid(
  columns: (1fr, 1fr),
  column-gutter: 1em,
  [
    غالبًا ما تضع المواقع *شريط التنقل (Navigation Bar)* في الأعلى للتنقل بين صفحات ذلك الموقع.

    #figure(
      image("/assets/navbar.png", height: 22%),
    )

    #v(1em)

    وقد يكون على الجانب الأيمن أو الأيسر. أو في الأسفل في أجهزة الجوال.

    #v(1em)

    #figure(
      image("/assets/mobile_navbar.png", height: 10%),
      caption: [شريط تنقل سفلي.]
    )
  ],
  [
    #figure(
      image("/assets/sidebar.png"),
    )
  ]
)

== المورد (Resource)

#figure(
  image("/assets/web/sitemap.png"),
  caption: [خارطة الموقع.]
)

فإن أدخلت في المتصفح الرابط: `https://example.com/services/web` فإنها صيغة كاملة تسمى: *عنوان المورد الموحَّد (Uniform Resource Locator - URL)*. 
    
*والمورِد (Resource)* اسم عام يشمل صفحةً أو صورة أو صوتا أو حتى طلب عمليَّة ما. والأصل أنه صفحة.

== الصفحة الإلكترونية

والصفحة عبارة عن نص برمجي بلغة *HTML* وتتضمن مجموعة عناصر أهمها عنصر الرابط `<a>` وهو الذي به يتم الانتقال من صفحة إلى أخرى عن طريق الرابط الذي يعيَّن كقيمة للخاصية `href` على النحو التالي:

#figure(
  image("/assets/web/hyperlinks.png", height: 68%),
  caption: [اليمين انتقال المستخدم من صفحة إلى أخرى. اليسار: وصف بلغة HTML للصفحة.]
)

== الشبكة العالمية (World-wide Web - WWW)

#figure(
  image("/assets/web/the_web_of_interconnected_documents.png", height: 90%),
  caption: [شبكة الإنترنت حيث كل صفحة فيها روابط تدل على غيرها.]
)

== محركات البحث (Search Engines)

وقد ظهرت محركات البحث مثل جوجل وغيرها لفهرسة هذه الصفحات وتقديمها في قاعدة بيانات يمكن البحث فيها للوصول إلي أي منها.

#grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  [
    #figure(
      image("/assets/web/google_web_crawl.png", width: 70%),
      caption: [تعمل *كاسحات الويب (Web Crawlers)* على جمع الصفحات وتصنيفها وفهرستها.]
    )
  ],
  [
    #figure(
      image("/assets/web/search_engine.png", width: 100%),
      caption: [يبحث المستخدم عن المواقع في محركات البحث، بالكلمات المفتاحية أو بالمعنى.]
    )
  ]
)

= لغات الويب

== تصميم الموقع

يتم وصف الصفحات بثلاث لغات:

+ *لغة HTML* (HyperText Markup Language) للمحتوى
+ *لغة CSS* (Cascading Style Sheets) للتصفيف
+ *لغة JavaScript* للتخصيص

== لغة المحتوى (HTML)

هي لغة تصف مكونات الصفحة من عناوين وفقرات وصور وروابط وغيرها.

#figure(
  image("/assets/web/html_and_render.png", height: 80%),
  caption: [اليمين: الصفحة. اليسار: كود HTML.]
)

#pagebreak()

=== جلب العناصر من خوادم الويب

تم تصميم لغة HTML لا لتكون حاملة للبيانات نفسها، بل لتدل عليها.

فمثلاً الصورة يتم وصفها بالعنصر `img` على النحو التالي:

```html
<img src="https://cdn2.thecatapi.com/images/LIQSvUemz.jpg" />
```

#grid(
  columns: (1fr, 1fr),
  column-gutter: 1em,
  [
    وتوكَل مهمة جلب هذه الصورة وعرضها *للمتصفح (Web Browser)*؛ ويسمَّى *وكيل المستخدم (User Agent)*، لأنَّه يتكفَّل بتفسير هذه الأكواد وتحويلها إلى إجراءات.
    
    وكذلك إذا أدخل كلمات في صندوق البحث يتكفل بإرسال الطلب عنه إلى الخادم المقصود بذلك.
  ],
  [
    #figure(
      image("/assets/web/catimg.png", height: 35%),
      caption: [الصورة يتم وصفها: `catimg.png`.]
    )
  ]
)

=== وكيل المستخدم (User Agent)

#figure(
  image("/assets/client-server_html.png", height: 80%),
  caption: [المستخدم ينقر رابطًا؛ المتصفح يطلب ملف HTML من الخادم ويعرضه.]
)


=== تألف الصفحة من عناصر HTML

#figure(
  image("/assets/web/webdocument.png", height: 80%),
  caption: [يتم سحب هذه العناصر من الخوادم بحسب العنوان المحددة لكل عنصر.]
)

== لغة التصفيف (CSS)

هي لغة تصف المظهر من حيث موقع العناصر وتنسيق النصوص والألوان والتأثيرات البصرية والمتحركة.

#figure(
  image("/assets/web/css_with_without.png", height: 80%),
  caption: [اليمين: الصفحة بدون CSS. اليسار: الصفحة بCSS.]
)

== لغة البرمجة (JavaScript)

هي لغة تصف التفاعلات والإجراءات التي تحدث عندما يقوم المستخدم بفعل معين على الصفحة، أو استجابة لأمر.

#figure(
  image("../assets/web/popup_modal.png", height: 80%),
)
