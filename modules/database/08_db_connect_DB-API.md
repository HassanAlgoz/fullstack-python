# وصل برمجيتك بقاعدة البيانات

هنا السؤال: كيف أشبك **تطبيقي البايثوني** بقاعدة البيانات؟

الجواب: باستعمال حزمة [`psycopg`](https://www.psycopg.org/psycopg3/docs/basic/install.html) (تُنطَق: sy-co-p-g) إذ الحرفان P و G إشارة لبرمجية قاعدة البيانات: Postgres.

وقد اخترناها لوفرتها وتضافر جهود الناس على تطويرها واستعمالها، وأداؤها في تشغيل الأنظمة البرمجية ظاهر وممدوح من الخبراء.

## التثبيت

ننظر في [خطوات التثبيت من صفحات التوثيق الرسمية](https://www.psycopg.org/psycopg3/docs/basic/install.html) لنعلم أن هذا الأمر هو ما نريد:

```sh
uv add "psycopg[binary]"
```

وفيما يلي شرح لآليات استخدامها.

## الآليات الأساسية

### أ) استيراد المكتبة

```python
import psycopg
```

###  ب) إنشاء الاتصال

معلومات الاتصال (`conninfo`) يمكن تمريرها بطريقتين عند إنشاء كائن الاتصال:

الطريقة الأولى: تمرير أزواج لتعين الطرف الثاني للطرف الأول، على نحو: (`key=value`)

```python
conn = psycopg.connect(
    conninfo='user=user123 password=secret123 host=localhost port=5432 dbname=testdb'
)
```

الطريقة الثانية: تمريره بصيغة (Universal Resource Indicator - URI) أي هكذا:

```python
conn = psycopg.connect('postgresql://user123:secret123@localhost:5432/testdb')
```

وبطبيعة الحال لن نخلط بين الكود وبين البيانات؛ لأننا بذلك نكشف معلومات سرية مثل اسم المستخدم وكلمة المرور، لذلك سنقرؤها من متغيرات النظام (التي يتم تعيينها بشكل منفصل)، وذلك على هذا النحو:

```python
import os

DB_NAME = os.getenv("DB_NAME", "testdb")
DB_USER = os.getenv("DB_USER", "user123")
DB_PASSWORD = os.getenv("DB_PASSWORD", "secret123")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")

URI = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

conn = psycopg.connect(URI)
```


لاحظ أن القيمة الثانية في كل من `os.getenv` إنما هي القيمة الافتراضية حين لا يتم تعيينه.

#### تفادي الأخطاء هنا

وعند التدقيق وحل المشاكل، يجب أن نعلم أنه ثمة موضعان يؤثران على الاتصال وقد يسبّبان حيرة عند الأخطاء:

1. **متغيرات البيئة** (بعضها من `.env`، وبعضها افتراضي) — [مرجع libpq](https://www.postgresql.org/docs/current/libpq-envars.html)
2. **نص الاتصال** نفسه — [conninfo / URI](https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-CONNSTRING) و[كلمات المفاتيح](https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-PARAMKEYWORDS)

### ج) إنفاذ أو إلغاء المعاملة

يتم إرسال الأوامر والتحرز من وقوع الأخطاء أثناءها بتغليفها في [**معاملة (Transaction)**](https://www.psycopg.org/psycopg3/docs/basic/transactions.html) كما مرّ معنا في SQL:

```python
conn = psycopg.connect()
try:
    ...  # use the connection
except BaseException:
    conn.rollback()
else:
    conn.commit()
finally:
    conn.close()
```

![try / except / else / finally: commit أو rollback ثم close](../../assets/transaction_try.png)

- نجاح المسار → [`commit`](https://www.psycopg.org/psycopg3/docs/api/connections.html#psycopg.Connection.commit) ثم `close`
- خطأ → [`rollback`](https://www.psycopg.org/psycopg3/docs/api/connections.html#psycopg.Connection.rollback) ثم `close`

### د) بالمؤشر: إرسال الأوامر وجلب النتائج

واتفقوا على آلية **المؤشر (Cursor)** التي تمكن أمرين أساسيين:

* **جلب** نتائج الاستعلامات، و**إدارتها** (حيث يعمل كمؤشر أو أداة تكرار نشطة).
* **تشغيل عدة عمليات مستقلة** في نفس الوقت عبر اتصال واحد (`Connection`)؛ توفيرًا لموارد الاتصال.

ونحن من **الاتصال** ننشئ **المؤشر**؛ ويمثل قناة لإرسال الأوامر أو جلب النتائج.

#### أولاً: إرسال أوامر الكتابة لقاعدة البيانات

- [`execute`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.execute)
- [`executemany`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.executemany)

```python
URI = 'postgresql://user123:secret123@localhost:5432/testdb'
with psycopg.connect(URI) as conn:
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE test (
                id serial PRIMARY KEY,
                num integer,
                data text)
            """)

        cur.execute(
            "INSERT INTO test (num, data) VALUES (%s, %s)",
            (100, "abc'def"))

        cur.executemany(
            "INSERT INTO test (num) values (%s)",
            [(33,), (66,), (99,)])
```

لاحظ أننا باستعمال **نمط إدارة الموارد (Context Manager)** الحاصل بجملة `with`، غلفنا العمليات الثلاثة في معاملة واحدة، بحيث لو فشلت واحدة منها يضمن لنا السياق عدم نفوذها جميعًا؛ وذلك بإحداث عملية **تراجع (Rollback)** تلقائيًّا كما تقدَّم في الرسم السابق.

ولم نحتج إليه هنا حقيقة، وإنما أردنا أن نورد له مثالاً لتتبين الآلية.

#### ثانيًأ: جلب المعلومات من قاعدة البيانات

- صف واحد: [`fetchone`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.fetchone)
- مجموعة: [`fetchmany`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.fetchmany) / [`fetchall`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.fetchall)
- تكرار: `for record in cur` (المؤشر Iterator)

```python
URI = 'postgresql://user123:secret123@localhost:5432/testdb'
with psycopg.connect(URI) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM test")
        print(cur.fetchone())
        # (1, 100, "abc'def")

        cur.execute("SELECT id, num FROM test order by num")
        for record in cur:
            print(record)
```

## التعامل مع البيانات الضخمة

ملاحظة: عند كثرة الصفوف لا تسحبها دفعة واحدة. راجع في هذا الشأن [المؤشر - متقدِّم](https://www.psycopg.org/psycopg3/docs/advanced/cursors.html). وقد أوردنا هذا هنا ليدل على فائدة المؤشر.

## أنواع أخرى من قواعد البيانات

ولأن قواعد البيانات من البرمجيات التي لا ينفك عنها أي تطبيق مفيد، فقد تم تصميم واجهة مشتركة معيارية فيها كل ما يحصل بين العميل وخادم البيانات سمي بواجهة التطبيقات البرمجية لقواعد البيانات (**DB-API 2.0**).

فهذه المكتبات أخوات لمكتبنا `psycopg` التي رأينا طريقة استعمالها. وكلها يتم استعمالها على نفس النسق، لاشتراكها في الواجهة (الاتصال، والمؤشر، ..إلخ).

![واجهة DB-API بين تطبيق بايثون وخادم قاعدة البيانات (psycopg)](../../assets/psycopg_dbapi.png)


### حدود وظائف الواجهة

إن من الحكمة في تصميم المكتبات البرمجية اقتصارها على وظائف محددة، ويكون ما يزيد عن ذلك في مكتبة مصاحبة مكمِّلة. فمما لا تغطّيه `psycopg` وحدها على سبيل المثال:

1. حدوث الأخطاء الإملائية
2. خطر حقن التعليمات (SQL Injection)
3. إنشاء الاتصال في كل مرة هدر لموارد الحاسب

لذلك سننتقل لإطار عمل أوسع يتمتع بهذه الميزات وأكثر.