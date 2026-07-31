# إدارة البيانات عن طريق إطار عمل SQL Alchemy

بعد أن رأينا تعريف الجداوِل وإنشاءها في قاعدة البيانات بالفعل. ننتقل إلى البيانات ونرى كيف يمكننا إطار SQLAlchemy من التعامل معها.

## تعابير SQL (SQL Expression)

أولاً لاحظ أن العبارات تأتي من حزمة واحدة وهكذا تستورد:

```python
from sqlalchemy.sql.expression import insert, select, update, delete
```

ثم يمكن إنشاء الجُمَل في بايثون على النحو التالي:

```python
stmt = (
	insert(users_table)
	.values(
		name="Adam Banana",
		birth_date=datetime.date(1990, 1, 1)
	)
	.returning(users_table.c.id)
)
```

وهذه الجملة ستحوَّل إلى شيئين: الأمر بلغة SQL والمعطيات بجانبها:

```sql
INSERT INTO users (name, birth_date)
VALUES (:name, :birth_date) RETURNING users.id;
```

وتُسنَدُ إلى متغيرات هذا القالب هذه القيم:

```py
{
  'name': 'Adam Banana',
  'birth_date': datetime.date(1990, 1, 1)
}
```

والآن نريد أن نرسل هذه الجملة كأوامِر لنظام قاعدة البيانات:

```python
with engine.connect() as conn:
	result_cursor = conn.execute(stmt)
	conn.commit()
	row = result_cursor.fetchone()
	user_id = row[0]
	print(user_id)
```

وإليك شرح هذه القطعة:

1. نأخذ اتصالاً من المحرِّك (`connect as conn`)
2. ونرسل من خلاله الجملة `execute(stmt)`، ثم نحصل على النتائج (`result_cursor`)
3. فنعرف أنه يمكننا من خلاله سحب صف واحد (`fetchone`)
4. ثم نأخذ أول نتيجة في هذا الصف (`[0]row`) لنحصل على `user_id`

---

الآن سنجمع هذه الخطوات ونضعها في دالة بايثون:

```python
def add_user(name: str, birth_date: datetime.date):
    stmt = (
        insert(users_table)
        .values(
            name=name,
            birth_date=birth_date
        )
        .returning(users_table.c.id)
    )
    with engine.connect() as conn:
        result = conn.execute(stmt)
        conn.commit()
        row = result.fetchone()
        user_id = row[0]
        return user_id
```

ثم يكون استدعاؤها بهذا الشكل:

```python
user_id = add_user(
	name="Adam Banana",
	birth_date=datetime.date(1990, 1, 1)
)
print(user_id)
```

### إضافة جمع قائمة

افرض أن المستخدم يمكن أن يمتلك مجموعة من الإيميلات (جمع: بريد إلكتروني).

نريد أن نعيِّن له مجموعة. وذلك يعني حذف كل القديم وإضافة القائمة الجديدة. تأمل المثال التالي وسنشرحه:

```python
def set_user_emails(user_id: int, emails: list[str]):
	with engine.connect() as conn:
		conn.execute(
			delete(user_emails_table)
			.where(user_emails_table.c.user_id == user_id)
		)
		result_cursor = conn.execute(
			insert(user_emails_table).values([
				{ "email": email, "user_id": user_id }
				for email in emails
			])
		)
		conn.commit()
		return result_cursor.rowcount
```

عرفنا دالة في بايثون، تأخذ معرِّف المستخدم، وقائمة بالعناوين. ونحن نعلم أن العلاقة **التعدد من طرف واحد (One-to-many)**؛ واحدة من طرف جدول المستخدم (`users_table`) ومتعددة من طرف جدول عناوين البريد الإكلتروني (`user_emails_table`)، وعليه كتبنا:

أولاً حذف القديم؛ وذلك بجملة الحذف (`delete`) حيث يتم تعيين الجدوَل المحذوف منه، ثم في جملة الشرط (`where`) يتم تحدد الشرط بالمسار (`user_emails_table.c.user_id`) حيث الحرف (`c`) هنا واسطة تتضمن أسماء الأعمدة الموجودة في الجدوَل؛ وهذا يعني أن بايثون تساعدنا في الإملاء إن أخطأنا.

إضافة الجديد، وربط كل صف بمعرِّف المتسخدم نفسه؛ وقد استعملنا **جملة الإنشاء المختصر (Comprehension)** لقائمة مكوَّنة من قواميس (يعبَّر عنها هكذا: `list[dict]`)؛ في كل قاموس منها اسم العمود وما يقابله من قيمة.

---

ثم نستدعيها هكذا دون الحاجة لمعرفة التفاصيل (كيفية الإضافة)، وقد حصلنا على معرِّف المستخدم `user_id` من النص البرمجي السابق:

```python
emails = [
	"xyz@example.com",
	"abc@example.com",
	"def@example.com",
]
set_user_emails(user_id, emails)
```

### الترشيح (Filtering)

تأمل المثال التالي الذي نستعمل فيه جملة `select` ونشير إلى الأعمدة بمسار يبدأ من اسم الجدوَل ثم حرف (`c`) ثم اسم العمود (وبهذا يسعمل المدقق في تصحيح الإملاء إن أخطأنا):

```python
def get_user_emails(user_id: int):
	with engine.connect() as conn:
		result_cursor = conn.execute(
			select(user_emails_table.c.email)
			.where(user_emails_table.c.user_id == user_id)
		)
		emails = [row[0] for row in result_cursor]
		return emails
```

وإليك شرح الزائد على ما تقدَّم، وهو السطر الأخير: فلأن النتيجة (`result_cursor`) تطبق آلية **المؤشر (Cursor)** من البروتوكول DB-API؛ فإننا نعرف أنه يمكننا كرُّها باستعمال حلقة (`for`) على هذا النحو، وكل كرَّة ستنتج لنا صفًّا كاملاً لكننا نعلم أن فيه قيمة واحدة: `email` ولذلك نختار القيمة الأولى (`[0]row`) من كل صف من النتائج.

ثم نستدعيها كأي دالة في بايثون على هذا النحو:

```python
emails = get_user_emails(user_id)
print(emails)
```

### التلخيص (Aggregation)

وأما **دوال التلخيص (Aggregation Functions)**، ومنها كلمات جمل الاختصار، فيتم استيرادها على النحو التالي:

```python
from sqlalchemy.sql.functions import count, sum, min, max, mode
```

واستعمالها نحو هذا المثال، حيث نريد معرفة عدد العناوين لكل من المستخدمين على حدة:

```python
def count_emails_per_user():
	with engine.connect() as conn:
		result_cursor = conn.execute(
			select(
				user_emails_table.c.user_id,
				count(user_emails_table.c.email)
			)
			.group_by(user_emails_table.c.user_id)
		)
		return result_cursor.fetchall()
```

ثم استدعاؤها هكذا:

```python
print(count_emails_per_user())
```

## النزول إلى كتابة نص SQL الخام (Raw SQL)

من مميزات SQLAlchemy أنها تسمح بخرق التجريد والنزول إلى مستوى كتابة SQL يدويًّا حين يتطلَّب الأمر ذلك.

### استبدال كلي

الطريقة الأولى: استبدال كُلِّي باستعمال `text` ثم ربط المتغيرات بقيمها:

```python
from sqlalchemy import select, text

sql_text = text(
    "SELECT name, salary"
    "FROM employees"
    "WHERE department = :var_name"
      "AND salary > :var_salary"
)

parameters = {
    "var_name": "Sales",
    "var_salary": 50000
}

with engine.connect() as conn:
    result = conn.execute(sql_text, parameters)
    for row in result:
        print(f"Name: {row.name}, Salary: {row.salary}")
```

قد تتساءل لماذا لا نكتب قيمة المتغيرات مباشرة؟ والجواب عن ذلك يكمن في أن تمرير المعطيات الآتية من نظام خارجي قد يعرضنا لـ**حقن SQL (SQL Injection)**. لذلك يتم الفصل بين القالب النصي (`text`) وبين المتغيرات `parameters`.

وفائدة أخرى هي الاقتصاد المؤدي للسرعة. فقد يُحفَظُ القالب إن تكرر كثيرًا إرسال نفس الجُملة، وبالتالي لا نحتاج إلا لإرسال إشارة إليها في ذاكرة خادم قاعدة البيانات، وبذلك نوفِّر في موارد الشبكة وموارد المعالجة، ونجعل النتيجة أسرع.

### استبدال جزئي

الطريقة الثانية: استبدال جُزئي باستعمال `literal_column`، وذلك على النحو التالي:

```python
from sqlalchemy import select, literal_column

stmt = (
    select(
        employees_table.c.name,
        literal_column("salary * 1.15").label("new_salary")
    )
    .order_by(literal_column("new_salary").desc())
)
print(stmt)
```

لتظهر نتيجة الجملة المحوَّل إلى لغة SQL عند الطباعة بهذا الشكل:

```sql
SELECT
	employees.name,
	salary * 1.15 AS new_salary
FROM employees
ORDER BY new_salary DESC
```
