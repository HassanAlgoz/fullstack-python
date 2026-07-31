# إطار عمل SQLAlchemy: تعريف قاعدة البيانات وإنشاء المخطط

يستعمل الناس حزمة [SQLAlchemy](https://www.sqlalchemy.org/) للتعامل مع قواعد البيانات في بايثون. وتكتسب الحزمة البرمجية لقب **إطار عمل (Framework)** عندما تفرض طريقة معيَّنة في التطوير (كتابة النص البرمجي أو ترتيب خطوات للعمل). وهذا التأطير يتم عن طريق تعريف كلمات جديدة للغة، وسياقات توضَع فيها لتنتج معاني محددة بعناية في شبكة مفاهيم هذا الإطار.

## تثبيت الحزمة

[ودليل التثبيت في الصفحة الرسمية](https://docs.sqlalchemy.org/en/20/intro.html#installation-guide) تدلنا على طريقة تثبيت الحزمة:

```sh
uv add SQLAlchemy python-dotenv
```

### ضبط معلومات الاتصال

فأولاً يجب إنشاء ملف قيَم متغيرات البيئة، على النحو التالي:

```python
POSTGRES_USER=user
POSTGRES_PASSWORD=secret
POSTGRES_HOST=127.0.0.1
POSTGRES_DB=mydatabase
```

وفيما يلي نُنشئ المحرِّك ونمرر له معلومات الاتصال بعد قراءتها من ملف `.env`، ونؤكد على ضرورة عدم وضع هذه القيَم مباشرة في النص البرمجي للتطبيق لأنها تتغير بحسب البئية التي يعمل فيها البرنامج:

```python
import os

from dotenv import load_dotenv

from sqlalchemy import URL
from sqlalchemy import create_engine

load_dotenv()  # defaults to loading .env from current directory
```

## المحرك (Engine)

الجزء المحوري في الإطار هو **المحرِّك (Engine)** حيث هو الذي يدير آلية إنشاء وحفظ الاتصالات وإعادتها واستعمالها مرة أخرى عبر **مجمع الاتصالات (Connection Pool)**؛ وذلك لما تقدَّم ذكره من أن كل علمية إنشاء وإيقاف اتصال تكون مُكلِفة لموارد الحاسب، فإعادة استعمالها فيه تخفيف واقتصاد.

```python
engine = create_engine(
    url=URL.create(
        "postgresql+psycopg", # Dialect + Driver
        username=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        database=os.getenv("POSTGRES_DB"),
    )
)
```

لاحظ في البداية `"postgres+psycopg"` وهو شيئان:

أما `postgres` فهي: **اللهجة (Dialect)**؛ فإن لكل نظام قاعدة بيانات لغته الخاصَّة وإن كانت تشترك في قربها جميعًا من SQL الأم. فمن اللهجات: `mysql` أو `sqlite` أو `mssql` أو `oracle` وغيرها. فلابد من معرفة ذلك ليتم تحويل التعبيرات البايثونية إلى نظريها فيها.

وأما `psycopg` فهو: **السائق (Driver)** وهي البرمجيَّة التي تسوق العمليات وتتولى تنفيذها؛ فإن قاعدة بيانات `postgres` مثلاً لها:
- طريقة تنفيذ متزامنة `psycopg` أو الإصدار الثاني القديم (`psycopg2`)
- طريقة تنفيذ لا متزامنة `asyncpg`

## تعريف مخطط البيانات (Data Schema / DDL)

ثم تعريف البيانات يكون عن طريق **البيانات الوصفية (Metadata)**.

ويتم استيراد مفردات التعريف على النحو التالي:

```python
from sqlalchemy.schema import MetaData, Table, Column
from sqlalchemy.types import Integer, String, Date

metadata = MetaData()
```

نعرف الجدول الأول: جدول المستخدمين:

```python
users_table = Table(
	"users",
	metadata,
	Column("id", Integer, primary_key=True),
	Column("name", String(100)),
	Column("birth_date", Date)
)
```

ويتم تحويل هذا التعريف لاحقًا إلى هذا النص بلغة SQL (بحسب اللهجة):

```sql
CREATE TABLE users (
	id   INTEGER NOT NULL,
	name VARCHAR(100),
	birth_date DATE,
	PRIMARY KEY (id)
);
```

وإليك [مرجع جميع أنواع SQL الممثلة في SQLAlchemy](https://docs.sqlalchemy.org/en/20/core/types.html) لمعرفة ما يقابل كل نوع؛ كمعرفة أن `String` تحوَّل إلى VARCHAR مثلاً.

### القيود (Constraints)

لتحديد **القيود (Constraints)** مثل: `nullable=False`؛ ومعناها: أن يوجَد لكل عنوانٍ مستخدم يقابله؛ لضمان ألا يُنْسَب إلى معدوم (NULL). وقد شرطناه على **المفتاح الأجنبي (Foreign Key)** في تعريف جدول العناوين بهذا الشكل:

```python
from sqlalchemy.schema import ForeignKey

user_emails_table = Table(
    "user_emails",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("user_id", ForeignKey("users.id"), nullable=False),
    Column("email", String, nullable=False),
)
```

وإذا نظرنا إلى ترجمتها في SQL فيما بعد فستكون بهذا الشكل:

```sql
CREATE TABLE user_emails (
	id      INTEGER NOT NULL,
	user_id INTEGER NOT NULL,
	email   VARCHAR NOT NULL,
    PRIMARY KEY (id),
	FOREIGN KEY(user_id) REFERENCES users (id)
);
```

### تطبيق التعريفات على قاعدة البيانات

لا يتم إنشاء الجداول إلا حين نستعمل طريقة `()create_all.` من كائن **البيانات الوصفية (Metadata)**، وعكسه طريقة `()drop_all.`، وكلاهما يتطلَّب المحرِّك:

```python
metadata.create_all(engine)
# metadata.drop_all(engine)
```

**تنبيه**: لدينا خلل كبير لم نعالجه بعد. فهذه الطريقة (`create_all` و `drop_all`) مدمِّرة للبيانات الموجودة! مما يجعلها صالحة للاستعمال في التجرِبة فقط.

أما في تطوير البرمجيات في الواقع فعلينا استعمال آلية دقيقة في تتبع تطوُّر **مخطط البيانات (Data Schema)** بحيث نستطيع التعديل من غير أن نفقد شيئًا من البيانات. وهذه الآلية معروفة باسم: **الترحيل (Migration)**، وسيأتي الكلام عنها في درس قادم إن شاء الله.

## عكس التعريف الموجود في قاعدة البيانات إلى بايثون (Reflection)

ماذا لو كنت أعمل على مشروع تم تعريف البيانات فيه وأصبحت قاعدة البيانات مخططة، وأريد الآن أن أقرأ هذا التخطيط وأحوِّله إلى بايثون؟ هذه العملية تسمى [**العكس (Reflection)**](https://docs.sqlalchemy.org/en/20/core/reflection.html).
