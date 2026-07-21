#import "/template/slides-preamble.typ": lesson-deck

#let sql-example-grid(body) = {
  set text(dir: ltr, lang: "en")
  body
}

#show: lesson-deck.with(
  title: [أوامر الاستعلام],
  subtitle: [ورشة بايثون الشاملة],
  institution: none,
  author: none,
)

= أوامر الاستعلام

== مقدمة

*جملة الاستعلام (Query Statement)* تبتدأ بكلمة *`SELECT`*، وهي أكثر الأوامِر استخدامًا من قسم
أوامِر المعالجة (DML). وهي على نوعين:
+ *اختيار (Selection)*
+ *تلخيص (Aggregation)*

وقد يكون الاستعلام مركَّبًا من *استعلام مضمَّن (Sub-query)*.

== أولاً: الاختيار

نتيجة الاختيار: مجموعة صفات مستخرجة من عدة سجلات تكوِّن بمجموعها جدولاً أو
صفًّا واحدًا.

تأمل المثال التالي:

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT name FROM Customers
    WHERE Country = 'Germany'
      AND (Age < 40 OR Age > 60);
    ```
  ],
  align(top)[
    #table(
      columns: 1,
      align: (col, row) => (auto,).at(col),
      inset: 6pt,
      [name],
      [Karl Weber],
      [Hans Müller],
    )
  ],
  )
]

تُقرأ الجملة بهذا الترتيب:
+ من جدول الزبائن (*`FROM Customers`*).
+ رشِّح السجلات بشرطين:
  + *`WHERE Country = 'Germany'`*
  + *`AND (Age < 40 OR Age > 60)`*
+ واستخرج صفة الاسم من كل منها (*`SELECT name`*).

وليست كل الكلمات دائمًا مطلوبة. تأمل المثال التالي:

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT * FROM Products
    ORDER BY Price DESC
    LIMIT 5;
    ```
  ],
  align(top)[
    #table(
      columns: 3,
      align: (col, row) => (auto,auto,auto,).at(col),
      inset: 6pt,
      [id], [name], [price],
      [1], [Laptop], [1200],
      [2], [Monitor], [450],
      [3], [Keyboard], [75],
      [4], [Headset], [60],
      [5], [Mouse], [25],
    )
  ],
  )
]

وتُقرأ بهذا الترتيب:
+ من جدول المنتجات (*`FROM Products`*)
+ استخرج جميع الصفات (*`SELECT *`*)
+ ثم رتب النتائج بالسعر تنازليًّا (*`ORDER BY Price DESC`*) وعكسه (*`ASC`*)
+ ثم اقتصر على النتائج الخمس الأولى (*`LIMIT 5`*)

#pagebreak()

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT * FROM Products
    ORDER BY Price DESC
    LIMIT 5;
    ```
  ],
  align(top)[
    #table(
      columns: 3,
      align: (col, row) => (auto,auto,auto,).at(col),
      inset: 6pt,
      [id], [name], [price],
      [1], [Laptop], [1200],
      [2], [Monitor], [450],
      [3], [Keyboard], [75],
      [4], [Headset], [60],
      [5], [Mouse], [25],
    )
  ],
  )
]

فالترتيب الفعلي للجملة إذًا:

+ تحديد الجدول (*`FROM`*)
+ الترشيح (*`WHERE`*)
+ الاختيار (*`SELECT`*)
+ الترتيب (*`ORDER BY`*)
+ الحد (*`LIMIT`*)

== عوامل جملة الشرط

وقد تدخل جملة الشرط عوامل مثل:
- عامل النفي: *`NOT`*
- عامل العضوية: *`IN`*
- عامل الحصر: *`BETWEEN`*

مثال نفي العضوية بكلمتي *`NOT`* و *`IN`* ثم وضع القيم المتعددة بين القوسين،
على النحو التالي:

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT * FROM Customers
    WHERE Country NOT IN ('Germany', 'France', 'UK');
    ```
  ],
  align(top)[
    #table(
      columns: 4,
      align: (col, row) => (auto,auto,auto,auto,).at(col),
      inset: 6pt,
      [id], [name], [Country], [Age],
      [3], [Ahmed Ali], [Egypt], [30],
      [4], [Sara Khan], [Pakistan], [25],
    )
  ],
  )
]

مثال الحصر (بين تاريخين) بعاملي *`BETWEEN`* و *`AND`* على النحو التالي:

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT * FROM Orders
    WHERE OrderDate BETWEEN '1996-07-01' AND '1996-08-01';
    ```
  ],
  align(top)[
    #table(
      columns: 4,
      align: (col, row) => (auto,auto,auto,auto,).at(col),
      inset: 6pt,
      [OrderID], [CustomerID], [OrderDate], [Total],
      [10248], [90], [1996-07-04], [440.00],
      [10249], [81], [1996-07-05], [1863.40],
    )
  ],
  )
]

ولاحظ أن التاريخ لابد أن يكون (السنة ثم الشهر ثم اليوم) بينهما شرطة
(*`-`*) واحدة. كما أن هذا يفترض أن تعريف الصفة كان بنوع الوقت *`timestamp`*
وليس النص أو العدد أو غيره.

== دمج الجداول

يتم دمج الجداول لتكوين جدول واحد كأول خطوة قبل الترشيح على النحو التالي:

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT *
    FROM toy
    JOIN cat
      ON toy.cat_id = cat.id;
    ```
  ],
  align(top)[
    #table(
      columns: 5,
      align: (col, row) => (auto,auto,auto,auto,auto,).at(col),
      inset: 6pt,
      [toy.id], [toy.name], [cat\_id], [cat.id], [cat.name],
      [1], [ball], [1], [1], [Whiskers],
      [2], [mouse], [2], [2], [Mittens],
    )
  ],
  )
]

- انظر المادة المكتوبة:
  #link("https://learnsql.com/blog/sql-join-cheat-sheet/joins-cheat-sheet-a4.pdf")[ورقة غش JOINs]
- أو المادة المرئية:
  #link("https://www.youtube.com/watch?v=Yh4CrPHVBdE")[شرح JOINs على يوتيوب]

== ثانيًا: التلخيص

نتيجة التلخيص: كميات. وقد تُجمَع هذه الملخصات الكمية وتُفرَّقُ حسبتها على
الصفات النوعيَّة للسجلات. ويكون الاستعلام تلخيصًا بوجود إحدى دوال التجميع
(Aggregation Functions) وهي:

- العد: *`COUNT`*
- العليا: *`MAX`*
- الدنيا: *`MIN`*
- الجمع: *`SUM`*
- المتوسط: *`AVG`*
- الفريد: *`DISTINCT`*

#pagebreak()
مثال: احسب القيمة الدنيا والعليا والمتوسط لرواتب موظفي قسم البحث
والتطوير.

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT MIN(salary), MAX(salary), AVG(salary)
    FROM Employees
    WHERE dep_id = 'R&D';
    ```
  ],
  align(top)[
    #table(
      columns: 3,
      align: (col, row) => (auto,auto,auto,).at(col),
      inset: 6pt,
      [min], [max], [avg],
      [5200], [9800], [7350.00],
    )
  ],
  )
]

يُقرأ الاستعلام بالترتيب التالي:

+ من جدول الموظفين (*`FROM Employees`*)
+ رشِّح السجلات (*`WHERE dep_id = 'R&D'`*)
+ احسب القيمة الدنيا والعليا والمتوسط لنفس العمود (*`salary`*)

لاحظ أن النتيجة عبارة عن ثلاثة أرقام وحسب، كل واحدٍ منها تلخِّص العمود
طريقة حساب مختلفة تعتمد على مجموعة منه بحسب شرط التشريح.

== تفريق التجميع على مجموعات

تستعمل الكلمة *`GROUP BY`* لتفريق الملخَّص بحسب قيمة نوعيَّة.

ففي هذا المثال نختار القِسم (*`dep_id`*) ليكون التلخيص لكل قسم بمفرده. فتكون
النتيجة هي صفوفٌ عددها بعدد الأقسام التي ينتمي إليها الموظفون، ولكل
متوسطه الخاص به:

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT dep_id, AVG(salary)
    FROM Employees
    GROUP BY dep_id;
    ```
  ],
  align(top)[
    #table(
      columns: 2,
      align: (col, row) => (auto,auto,).at(col),
      inset: 6pt,
      [dep\_id], [avg],
      [R\&D], [7350.00],
      [Sales], [6100.00],
      [HR], [4800.00],
    )
  ],
  )
]

== الترشيح قبل أو بعد

توجد في *`SQL`* كلمتان للتشريح:
- الأولى *`WHERE`* وهي ترشِّح قبل التجميع
- الثانية *`HAVING`* وهي ترشِّح بعد التجميع

وهذا مثال استعلام عن متوسط نقاط الطلبة الناجحين (فوق 60 درجة) بحسب
الدولة (يرشح من ذلك الدول التي يتجاوز متوسطها 90):

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT Country, AVG(score) AS s
    FROM Students
    WHERE score >= 60
    GROUP BY Country
    HAVING s > 90
    ORDER BY s DESC;
    ```
  ],
  align(top)[
    #table(
      columns: 2,
      align: (col, row) => (auto,auto,).at(col),
      inset: 6pt,
      [Country], [s],
      [Finland], [94.5],
      [Japan], [92.0],
    )
  ],
  )
]

#pagebreak()

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT Country, AVG(score) AS s
    FROM Students
    WHERE score >= 60
    GROUP BY Country
    HAVING s > 90
    ORDER BY s DESC;
    ```
  ],
  align(top)[
    #table(
      columns: 2,
      align: (col, row) => (auto,auto,).at(col),
      inset: 6pt,
      [Country], [s],
      [Finland], [94.5],
      [Japan], [92.0],
    )
  ],
  )
]

ويتم قراءة هذا الاستعلام بهذا الترتيب:
+ من الطلبة (*`FROM Students`*)
+ رشِّح السجلات (*`WHERE score >= 60`*)
+ ضم السجلات بحسب الدولة (*`GROUP BY Country`*)
+ احسب المتوسط لكل دولة (*`SELECT Country, AVG(score) AS s`*)
+ رشِّح النتائج (*`HAVING s > 90`*)
+ رتب بحسب المتوسط تنازليًّا (*`ORDER BY s DESC`*)

== جملة الاختيار المركَّبة

استعلام: أريد أسماء الأقسام التي لديها موظفون رواتبهم تتجاوز تسعة آلاف.

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT name FROM Departments
    WHERE id IN (
      SELECT dep_id FROM Employees
      WHERE salary > 9000);
    ```
  ],
  align(top)[
    #table(
      columns: 1,
      align: (col, row) => (auto,).at(col),
      inset: 6pt,
      [name],
      [Research],
      [Engineering],
    )
  ],
  )
]

نقرأ الجملة التالية بهذا الترتيب:

#grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    1. نبدأ بالجملة المضمَّنة:
      - من جدوَل الموظفين (*`FROM Employees`*)
      - رشِّح (*`WHERE salary > 9000`*)
      - استخرج (*`SELECT dep_id`*)
  ],
  align(top)[
    2. ثم الجملة التي هي في سياقها:
      - من جدول الأقسام (*`FROM Departments`*)
      - رشِّح (*`WHERE id IN`*) نتيجة الجملة المضمَّنة التي كانت (*`SELECT dep_id`*)
      - استخرج (*`SELECT name`*)
  ],
)


ويُمكن الاستعانة *بتعبير الجدول المشترك (Common Table Expression)* المبتدئ بكلمة *`WITH`*، لبيان الترتيب الفعلي للجملة المركَّبة. وذلك على النحو التالي:

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    WITH HighSalaryEmployees AS (
      SELECT dep_id FROM Employees
      WHERE salary > 9000
    )
    SELECT name FROM Departments
    WHERE id IN (
      SELECT dep_id FROM HighSalaryEmployees
    );
    ```
  ],
  align(top)[
    #table(
      columns: 1,
      align: (col, row) => (auto,).at(col),
      inset: 6pt,
      [name],
      [Research],
      [Engineering],
    )
  ],
  )
]

== الاختيار المركَّب المضمن لاستعلام أفقي

الاستعلام: أريد الموظفين الذين يتجاوز راتبهم المتوسط.

وهذا مثال خاطئ في لغة SQL لكتابة هذا الاستعلام:

```sql
SELECT * FROM Employees
WHERE salary > AVG(salary);
```

هذا خطأ لأن جملة التجميع (*`AVG(salary)`*) لا تأتي إلا في سياق (*`SELECT`*).
ولذلك يجب وضعها في استعلام ضمني على النحو التالي:

#sql-example-grid[
  #grid(
  columns: (1fr, 0.9fr),
  column-gutter: 1em,
  align(top)[
    ```sql
    SELECT * FROM Employees
    WHERE salary > (SELECT AVG(salary) FROM Employees);
    ```
  ],
  align(top)[
    #table(
      columns: 4,
      align: (col, row) => (auto,auto,auto,auto,).at(col),
      inset: 6pt,
      [id], [name], [salary], [dep\_id],
      [3], [Fatima], [9800], [R\&D],
      [7], [Omar], [8200], [Sales],
    )
  ],
  )
]

== خلاصة ترتيب الأوامر

فبعد أن تعرفنا على الدمج والتوزيع والترشيح الثاني، والتضمين، يكون
الترتيب الفعلي للتنفيذ هو:

+ تحديد الجدول بعد الدمج (*`FROM cat JOIN toy ON toy.cat_id = cat.id`*)
+ الترشيح الأول (*`WHERE`*)
+ توزيع السجلات لمجموعات (*`GROUP BY country`*)
+ الاختيار (*`SELECT`*) بما في ذلك حساب دالة التجميع (*`AVG`* أو *`SUM`*
  ونحوهما) على كل مجموعة من السجلات بحسب التوزيع السابق
+ الترشيح الثاني (*`HAVING`*)
+ الترتيب (*`ORDER BY`*)
+ الحد (*`LIMIT`*)

*والمضمَّن قبل السياق*.

== خلاصة

إنّ الانتقال من المخطّط المنطقي إلى ما تفهمه البرمجيّات يكون بلغة
*SQL*، وهي لسان قواعد البيانات العلائقيّة منذ وُضعت في السبعينيات.
تُعرِّف البنى بـ *DDL*، وتعالج السجلات بـ *DML*, وتضبط
الصلاحيات بـ *DCL*, وتكفل سلامة المعاملات بـ *TCL*. وتقوم
أوامرها على إعلان الغاية لا تفصيل الوسيلة؛ فيتولّى النظام اختيار الطريق
وفق فهارسه وطرائق تخزينه. ثم تتجلّى قوتها في الاستعلام: اختياراً وتلخيصاً،
وفي دمج الجداول، وفي توزيع النتائج ووضع الشرط قبل الجمع أو بعده.
