# وصل التطبيق بقاعدة البيانات


## ثالثًا: الاتصال وإرسال الأوامر والحصول على النتائج

وسنبدأ أولاً بالطريقة الصعبة في الاتصال بقاعدة البيانات ثم ننتقل للطريقة السهلة:

1. الطريقة الصعبة: الاتصال عن طريقة واجهة سطر الأوامر، المسماة:[ `psql`](https://www.postgresql.org/docs/current/app-psql.html)
2. الطريقة السهلة: الاتصال عن طريق واجهة رسومية، المسماة: [Adminer](https://www.adminer.org/en/)

وسنرى في الدرس القادم كيف نتصل من بايثون نفسها.

### الطريقة الصعبة: الواجهة النصية

أولاً: يجب أن ندخل إلى الحاوية المشغلة، وذلك يتم لنا بهذا الأمر:

```sh
docker exec -it $(docker compose ps -q db) sh
```

نفككه:

- الأمر `docker exec` يعني تشغيل أمر داخل **حاوية** .. وهذا الأمر الذي نريده هو `sh`
- أما `-it` فهي علامتان لنفس الأمر
- ثم علامة `$` متبوعة بأمر بين قوسين: `$(docker compose ps -q db)`: هذا يتم تنفيذه أولاً للحصول على **معرِّف (ID)** الحاوية، ويتم استعماله كمُعطى للأمر الأوَّل (`docker exec`)

بعد أن فتحنا صدفة الحاوية المشغلة (`sh`)، يمكننا كتابة أمر فتح برنامج سطر الأوامر المسمى [`psql`](https://www.postgresql.org/docs/current/app-psql.html) وتمرير المعطيات المطلوبة:

```sh
psql -h 127.0.0.1 -U user mydatabase
```

ومن هنا يمكننا كتابة أوامِر SQL وأشباه الأوامر (meta-commands) التي لها المعاني التالية:

- عرض المخططات: `\l`
- الاتصال بمخطط: `\c <db>`
- عرض الجداول: `\d`
- الخروج: `\q`

### الطريقة السهلة: الواجهة البصرية

إذا كنت تستعمل محرر VS Code أو شيئًا مبنيًّا على أساسه مثل Cursor أو Codium وغيرهما. يمكنك تثبيت [إضافة Database Client من المتجر](https://marketplace.visualstudio.com/items?itemName=cweijan.vscode-mysql-client2) ونسخ المعطيات من ملف `.env` الذي سبق تعريفه بعد اختيار قاعدة البيانات Postgres من الخيارات.

وإذا كنت تريد واجهة غير متصلة بالمحرر نفسه، فلديك خيار وصف خدمة [Adminer](https://www.adminer.org/en/) في نفس ملف وصف الخدمات على النحو التالي:

```yaml
services:
  adminer:
    image: adminer
    ports:
      - 8080:8080
```

ليكون الملف كاملاً فيه خدمتان:

1. خدمة قاعدة البيانات (`db`)
2. خدمة الواجهة الرسومية المتصلة بها (`adminer`)

```yaml
services:
  db:
    image: postgres:17.6
    env_file:
      - .env
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data

  adminer:
    image: adminer
    ports:
      - 8080:8080
    depends_on:
      - db

volumes:
  pgdata:
```

الآن قم بتشغيل الخدمات:

```sh
docker compose up
```

ثم ادخل على الرابط `localhost:8080` وستجد واجهة رسومية تنفذ من خلالها لقاعدة البيانات. وأما بيانات الدخول فستجدها في ملف متغيرات البيئة `.env` الذي تم تعريفه مسبقًا.

إذا أردت خيارات أخرى للواجهات البصرية، فتصفح [قسم GUI من هذه الصفحة على GitHub](https://github.com/dhamaniasad/awesome-postgres?tab=readme-ov-file#gui).

## ملخص

قاعدة البيانات برمجية تعمل ضمن بيئة محددة تشمل المعالج ونظام التشغيل والذاكرة وأجهزة الإدخال والإخراج والبرمجيات المصاحبة وملفات التهيئة. لضمان استقرارها وسهولة تشغيلها، ظهرت أدوات **دوكر** التي تجمّع كل العناصر اللازمة للتطبيق في حزمة واحدة تعمل معزولة عن غيرها، مما يحسّن تجربة التطوير، ويسهّل التعاون بين المبرمجين والمشغّل، ويتيح إدارة مشاريع متعددة على نفس الجهاز دون تعارض. ويتميّز مفهوم الحاويات عن الأجهزة الافتراضية بأنها تشارك نواة نظام التشغيل، فتكون أخف، أسرع، وأسهل في التعامل، مستفيدةً من التطورات السابقة في الافتراضية والحوسبة السحابية.

السؤال التالي: كيف أصل برمجية بايثون -مثلاً- بقاعدة البيانات حتى أستطيع استعلامها والتخزين فيها؟

---

السؤال: كيف أصل برمجية بايثون بقاعدة البيانات حتى أستطيع استعلامها والتخزين فيها؟

الجواب: نستعمل حزمة psycopg في بايثون للربط مع نظام قاعدة البيانات PostgreSQL.

ونعرف من [مرجع التثبيت من صفحة psycopg](https://www.psycopg.org/psycopg3/docs/basic/install.html) طريقة تثبيت الحزمة:

```sh
uv add "psycopg[binary]"
```

## الآليات الأساسية

تطبق هذه الحزمة وغيرها البروتوكول الرسمي الموحَّد في بايثون للتواصل مع قواعد البيانات: DB-API 2.0. ولذلك فإن تعلمنا لآليات حزمة psycopg قابل للقياس على غيرها مما يتصل بنظم قواعد البيانات الأخرى.

### 1. استيراد المكتبة

```python
import psycopg
```

### 2. إنشاء الاتصال

يحدد المعطى `conninfo` معلومات الاتصال وهي:

- مسار الوصول:
  - عنوان المضيف (`host`)؛ ولابد من تعيينه لأننا نستعمل دوكر (Docker)؛ وأما عند التعيين فإنه يتصل بمنفذ محلي (Socket) لا بمنفذ شبكة (Network Socket)
  - والمنفذ في ذلك العنوان عند المضيف (`port`)
  - ثم اسم قاعدة البيانات المراد الاتصال بها (`dbname`)
- معلومات الأمان:
  - اسم المستخدم (`user`)
  - كلمة المرور (`password`)

وقد تم تعيينها في درسٍ سابق عند الإنشاء الأوَّل لخدمة قاعدة البيانات عن طريق ملف `compose.yaml` المرتبط بملف متغيرات البيئة (`.env` - تذكر: النقطة أولاً)؛ فلا بد من مطابقتهما عند الاتصال:

```python
conn = psycopg.connect(conninfo='user=user123 password=secret123 host=localhost port=5432 dbname=testdb')
```

ويجب أن تعلم أنه ثمة موضعان تعتبرها طرية الاتصال (`psycopg.connect`) قد يسبب عدم العلم بتأثيرهما حيرة عند محاولة إصلاح الأخطاء عند محاولة الاتصال:

الموضع الأول: متغيرات البيئة، وبعضها تم تعيينه في `.env` وقد يكون بعضها افتراضيًّا؛ أي: له قيمة ابتدائية وإن لم يتم تعيينه. ومرجعها في [صفحة متغيرات البيئة في بوستقرس](https://www.postgresql.org/docs/current/libpq-envars.html).

الموضع الثاني: **نص الاتصال** (Connection String) وهو المعطى `conninfo` كما تقدَّم وله أسلوبان في التعيين (يراجع في ذلك [صفحة الاتصال | قسم نص الاتصال](https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-CONNSTRING)):

أحدهما: بسرد المقابلات على هذا النحو (الصفة=القيمة) كما تقدَّم. وراجع [قسم معطيات نص الاتصال](https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-PARAMKEYWORDS) التي تكون على هذا النحو؛ لمعرفة كل صفة ومعناها مثل (`host` أو `dbname` أو `sslmode` وغيرها).

الآخر: بالمعرف الموحد للموارد (URI) وهو مشهور جدًا. ويكون على هذا النحو:

```
scheme://user:password@host:port/database
```

ومثاله في نظام postgresql هذا النص المطابِق للذي كتبناه بالطريقة الأولى:

```python
conn = psycopg.connect('postgresql://user123:secret123@localhost:5432/testdb')
```

وبهذا يكون الاتصال قد تم بين بايثون ونظام قاعدة بيانات بوستقرس (postgres) المشغَّل في جهازنا على منصة دوكر.

### 3. إرسال الأوامر وقراءة النتائج (بإجراء المعاملات)

يتم إنشاء **المؤشر** (Cursor) من **الاتصال** (Connection) ليتم التفاعل مع قاعدة البيانات؛ أي: إرسال الأوامر وقراءة النتائج.

#### الكتابة

وفيما يلي نستعرض **إرسال** أوامر التعريف (DDL) والمعالجة (DML) لإنشاء جدولٍ وملئه ببعض البيانات، وذلك بأحد أمرين:

- تنفيذ ([`execute`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.execute))
- تنفيذ متعدد ([`executemany`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.executemany))

```python
with psycopg.connect('postgresql://user123:secret123@localhost:5432/testdb') as conn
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

ونلاحظ استعمال **أسلوب إدارة السياق** (Context Manager) آليًّا بكلمة (`with`) وهذا النمط قد رأيناه مسبقًا في [المقدمة البايثونية للبرمجة باللغة العربية](https://halgoz.quarto.pub/pythonia/chapters/00_rewrite/06_text_files.html#%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D9%82).

فأما سياق الاتصال (`conn`) فهدفه وضع هذه الأوامر في **معاملة** واحدة ([Transaction](https://www.psycopg.org/psycopg3/docs/basic/transactions.html)). والحقيقة أنه اختصار لكل هذه القطعة متعددة المسارات التي تتحكم في المعاملة؛ وما نجعله داخل السياق يتم وضعه داخل قطعة `try` هنا:

```python
conn = psycopg.connect()
try:
    ... # use the connection
except BaseException:
    conn.rollback()
else:
    conn.commit()
finally:
    conn.close()
```

وهذا يتم بلغة التحكم بالمعاملات (TCL) كما بينا سابقًا، وهناك حالتان:

- الحالة الأولى: أن يتم كل شيء على ما يرام؛ أي تنفذ قطعة `try` ثم ينتقل سير التنفيذ لقطعة `else` التي تقوم باعتماد هذه العمليات [`commit`](https://www.psycopg.org/psycopg3/docs/api/connections.html#psycopg.Connection.commit)، وأخيرًا يتم الانتقال لقطعة `finally` لإغلاق الاتصال المفتوح؛ حِفظًا للموارِد.
- الحالة الثانية: أن يحصل خطأ أثناء تنفيذ قطعة `try`؛ فيقفز سير التنفيذ لقطعة `except` ليتم تنفيذ [`rollback`](https://www.psycopg.org/psycopg3/docs/api/connections.html#psycopg.Connection.rollback) الذي يعكس العمليات التي تمت قبل حصول الخطأ ليعيد حالة قاعدة البيانات لأصلها قبل بداية المعاملة وكأنها لم تكن. وأخيرًا يتم الانتقال لقطعة `finally` لإغلاق الاتصال المفتوح؛ حِفظًا للموارِد.

وبدل أن نكتب كل هذا، استعملنا طريقة `with` لنختصر.

وأما السياق الثاني (سياق المؤشر `cur`) فتُجمَعُ كل الأوامر في `execute` المتتابعة ولا يتم إرسالها إلا عند نهاية السياق؛ أو بالتصريح باعتمادها من كائن الاتصال هكذا (`conn.commit`).

#### القراءة

ويُمكن جلب البيانات حالاً بإحدى ثلاثة طرق:

- سحب صف واحد: ([`cur.fetchone`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.fetchone))
- سحب مجموعة صفوف ([`cur.fetchmany`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.fetchmany) أو [`cur.fetchall`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.fetchall))
- **تكرار** النتائج ([`for record in cur`](https://www.psycopg.org/psycopg3/docs/api/cursors.html#psycopg.Cursor.format)) وذلك لكوْن المؤشر ينطبق عليه كوْنه Iterator

```python
with psycopg.connect('postgresql://user123:secret123@localhost:5432/testdb') as conn
	with conn.cursor() as cur:
		 # Query the database and obtain data as Python objects.
		cur.execute("SELECT * FROM test")
        print(cur.fetchone())
        # will print (1, 100, "abc'def")

        cur.execute("SELECT id, num FROM test order by num")
        for record in cur:
            print(record)
```

فأما تكرار البيانات فإنه ليس من المرغوب عند كثرتها أن يتم سحبها دفعة واحدة! ولذلك فإن المؤشر يمكن أن يُضبط لتحسين الأداء. راجع [صفحة المؤشر (cursor) في توثيق psycopg](https://www.psycopg.org/psycopg3/docs/advanced/cursors.html).

## خلاصة

إنّ صلة بايثون ببوستقرس (PostgreSQL) تمرّ عبر حزمة `psycopg`، وهي تطبيق لبروتوكول **DB-API 2.0**، فتستوردها، وتُنشئ نصّ الاتصال بما يحويه من المضيف والمنفذ واسم القاعدة، ثم تفتح اتصالاً ومؤشّراً. وما يجري داخل سياق الاتصال يُعدّ معاملة واحدة تُعتمَد أو تُرَدّ، فيُغنيك ذلك عن كتابة طقوس ‎`try/except/commit/rollback`‎. وأوامر `execute` و `executemany` تباشر إنشاء الجداول وملء البيانات، ثم تُقرأ النتائج بسحب صفّ أو جماعة أو بكرّ المؤشّر.

تفاصيل لا تشملها مكتبة `psycopg`:

1. كتابة SQL كنص داخل بايثون يعرضنا للخطأ الإملائي من نسيان حرف أو فاصلة أو علامة تنصيص أو نقطة، أو ذِكر علاقة أو صفة غير موجودة أصلاً!
2. تمرير المعطيات في نفس نص الـSQL يعرضنا لاختراق الحقن (SQL Injection).
3. أحتاج أن غير مكتبة `psycopg` عند تغير نظام قواعد البيانات؛ إذْ هي مختصة بنظام PostgreSQL.
4. وأحتاج أن أكتب بلهجات مختلفة (SQL Dialects) بما يتوافق مع اللغة المخصصة لكل نظام من نظم قواعد البيانات.
5. الأرقام تقول أن عملية إنشاء الاتصال ثقيلة على الجهاز؛ من سيتكفل بحل هذا الأمر: بإنشاء الاتصالات مرة واحدة في البداية وحفظها في مَجمع الاتصالات (Connection Pool)؟

ولذلك سنلجأ لاستعمال حزمة [SQLAlchemy](https://www.sqlalchemy.org/) وهي أشهر إطار للتعامل مع قواعد البيانات في بايثون. وهي قسمان:

1. **النواة** (Core)
2. **موفِّق العلاقات والكائنات** (ORM)

وسنعرِّف بهذه الحزمة في الدرس القادم.
