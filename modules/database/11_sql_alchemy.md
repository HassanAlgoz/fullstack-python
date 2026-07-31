# ملحق: كتابة أوامر الاستعلام إطار SQLAlchemy

في هذا الملحق نُدرِج الأمثلة التي رأيناها في درس **أوامر الاستعلام** لأنها تستعرض خصائص مختلفة من SQL.

نبدأ أولاً بتعريف الجداول:

```python
from sqlalchemy.schema import MetaData, Table, Column, ForeignKey
from sqlalchemy.types import DateTime, Integer, String

metadata = MetaData()

products_table = Table(
    "products",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String),
    Column("price", Integer),
)

orders_table = Table(
    "orders",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("order_datetime", DateTime),
    Column("customer_id", Integer, ForeignKey("customers.id")),
)
```

### المثال الأول: الشروط

الاستعلام: اختر الزبائن من دولة "ألمانيا"، والذين أعمارهم إما تحت 40 وإما فوق 60:

```sql
SELECT name FROM Customers
WHERE Country = 'Germany'
  AND (Age < 40 OR Age > 60);
```

وما يقابلها في بايثون:

```python
from sqlalchemy import select, or_

stmt = (
	select(
		customers_table.c.name
	)
	.where(customers_table.c.country == 'Germany')
	.where(or_(
		customers_table.c.age < 40,
		customers_table.c.age > 60
		)
	)
)
print(stmt)
```

لاحظ أننا نضطر لوضع شرطة سفلية في كلمة `_or` لأنها من غيرها محجوزة ضمن كلمات لغة بايثون، وكذلك الأمر في `_and` لكننا لم نحتج إلى استعمالها، إذ تكرار `where` مكافئ لها.

```sql
SELECT customers.name
FROM customers
WHERE customers.country = :country_1
  AND (customers.age < :age_1 OR customers.age > :age_2)
```

### المثال الثاني: الترتيب والحد

```sql
SELECT * FROM Products
ORDER BY Price DESC
LIMIT 5;
```

```python
stmt = (
	select(products_table)
	.order_by(products_table.c.price.desc())
	.limit(5)
)
print(stmt)
```

نتيجة الطباعة:

```sql
SELECT products.id, products.name, products.price
FROM products
ORDER BY products.price DESC
LIMIT :param_1
```

### المثال الثالث: نفي العضوية

الاستعلام: أريد الزبائن الذين ليسوا من دولة كذا وكذا وكذا:

```sql
SELECT * FROM customers
WHERE country NOT IN ('Germany', 'France', 'UK');
```

```python
block_list = ['Germany', 'France', 'UK']
stmt = (
	select(customers_table)
	.where(customers_table.c.country.notin_(block_list))
)
```

### المثال الرابع: دمج الجداول

استعلام: أريد أسماء المنتجات وأسعارها ومعرِّف الطلب من الطلبات التي حصلت في النصف الأول من السنة:

```sql
SELECT orders.id, products.name, products.price
FROM orders JOIN products
  ON orders.id = products.id
WHERE orders.order_datetime BETWEEN '1996-01-01' AND '1996-06-01';
  ;
```

```python
stmt = (
	select(
		orders_table.c.id,
		products_table.c.name,
		products_table.c.price
	)
	.join(products_table, orders_table.c.id == products_table.c.id)
	.where(orders_table.c.order_datetime.between('1996-01-01', '1996-06-01'))
)
```

### المثال الخامس: الترشيح قبل وبعد التجميع (Filtering before/after Aggregation)

وهذا المثال يحتاج إلى جدوَل الطلبة، فننشئه على هذا النحو:

```python
students_table = Table(
    "students",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String),
    Column("country", String),
    Column("score", Integer),
)
```

جملة الاستعلام: متوسط نقاط الطلبة الناجحين (فوق 60 درجة) بحسب الدولة (يرشح من ذلك الدول التي يتجاوز متوسطها 90):

```sql
SELECT country, (SUM(score) / COUNT(id)) AS avg
FROM students
WHERE score >= 60
GROUP BY country
HAVING avg_score_per_country > 90
ORDER BY avg_score_per_country DESC;
```

وهذا مقابله في بايثون:

```python
total_score = func.sum(students_table.c.score).label('total_score')

count_score = func.count(students_table.c.score).label('count_score')

avg_score_per_country = (total_score / count_score).label('avg')

stmt = (
	select(students_table.c.country, avg_score_per_country)
	.where(students_table.c.score >= 60)
	.group_by(students_table.c.country)
	.having(avg_score_per_country > 90)
	.order_by(avg_score_per_country.desc())
)
```

### المثال السادس: جملة الاختيار المركبة (Sub-query)

تعريف الجداول في بايثون:

```python
departments_table = Table(
    "departments",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String),
)

employees_table = Table(
    "employees",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("dep_id", Integer, ForeignKey("departments.id")),
    Column("salary", Integer),
)
```

جملة الاستعلام: أريد أسماء الأقسام التي لديها موظفين رواتبهم تتجاوز التسعة آلاف.

```sql
SELECT name FROM Departments
WHERE id IN (
	SELECT dep_id FROM Employees
	WHERE salary > 9000);
```

وفي بايثون:

```python
stmt = (
    select(departments_table.c.name)
    .where(departments_table.c.id.in_(
        select(employees_table.c.dep_id)
        .where(employees_table.c.salary > 9000)
    ))
)
```
