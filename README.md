# مهندس البرمجيات

هذه المادة إجابة لسؤال: "**كيف أنشئ تطبيقًا؟**"

وسأجيب من منظور مهندس برمجيات عمل كمهندس برمجيات ومطور شامل في عدة قطاعات، ورأى بعض الأنماط تتكرر، فتكونت لدي صورة بعد بحث طويل وتجرِبة وتفكير. ودفعًا للإملال وحِفظًا للأوقات والأعمار سأركز على الأهم فالمهم وأبتعد عن التنظير الممل، وأقدِّم خلاصةً أصيلة تهدي السالك في طريقه نحو الأتمته ليكون مهندس برمجيات.

## و1. المقدمة

1. [المقدمة](modules/intro/01_intro.typ)

**محلاظة:** لك أن تبدأ من أي المرحلتين تريد ثم تأتي على الثانية.

## و2. مخطط البيانات ولغة الاستعلام SQL

1. [مخطط البيانات العلائقية](modules/database/02_relational_data_schema.typ)
2. [لغة SQL: DDL, DML, TCL](modules/database/03_sql_ddl_dml_tcl.typ)
   - إذا كنت تحب الممارسة مباشرة فإليك هذا الموقع: https://pgexercises.com/ حيث يتم طرح مسائل تتطلب منك البرمجة بلغة SQL، وتعرف ما إذا كانت إجابتك صحيحة أو لا فوْرًا.
   - وإذا كنت تحب الاستزادة على هذا الدرس، فراجع: [دورة sql المقدمة من جامعة هارفرد](https://cs50.harvard.edu/sql/).
3. [الاستعلام في لغة SQL](modules/database/04_sql_query.typ)

## و3. تشغيل قاعدة البيانات

1. [الحوسبة السحابية: تشغيل حاوية قاعدة البيانات من صورة Postgres:17.6 على الجهاز المحلي](modules/database/05_cloud_computing.typ)
2. استخدام برمجية قاعدة البيانات
   1. [الواجهة الرسومية (GUI)](modules/database/06_db_connect_GUI.md)
   2. [واجهة سطر الأوامر (CLI)](modules/database/07_db_connect_CLI.md)
   3. [واجهة برمجة التطبيقات (DB-API)](modules/database/08_db_connect_DB-API.md)
3. إطار بايثون لقواعد البيانات (SQLAlchemy)
   1. [تعريف قاعدة البيانات وإنشاء المخطط](modules/database/09_sql_alchemy.md)
   2. [إدارة البيانات](modules/database/10_sql_alchemy.md)
   3. [ملحق: أوامر الاستعلام](modules/database/11_sql_alchemy.md)
4. [متابعة تطورات المخطط](modules/database/12_migrations.md)
5. [إنشاء مخطط البيانات ليعكس الواقع](modules/database/13_schema_design.typ)

## و4. الواجهة الأمامية

1. [الواجهة الأمامية](modules/frontend/02_websites.typ)
2. [لغة المحتوى (HTML)](modules/frontend/03_html.md)
3. [لغة التصفيف (CSS)](modules/frontend/04_css.md)
4. [اللغة الإجرائية (JavaScript)](modules/frontend/05_js.md)
5. [تمرين: مقالة HTML مع CSS](modules/frontend/exercise.md)

## و5. خادم الويب

1. [خادم الويب](modules/web_server/01_web_server.md)
2. [عناصر الإدخال](modules/web_server/02_html_inputs.md)
3. [صياغة قوالب الصفحات وصب البيانات فيها](modules/web_server/03_templates.md)
4. [البحث](modules/web_server/04_search.md)
5. [وقفة مع ضبط صحة المنطق](modules/web_server/05_test_and_refactor.md)
6. [الجلسة (Cookies and Sessions)](modules/web_server/06_session.md)
7. [اللاتزامن (Async I/O)](modules/web_server/07_async.md)
8. [ ] مثال تطبيق شامل (Fullstack-app demo)
	1. [ ] لغة التخصيص (جافاسكريبت)
	2. [ ] الطور الثاني من HTML وهو (HTMX)
9. [x] تسجيل الدخول (Authentication)
10. [x] اشتراط المصادقة في المسارات (Middleware)
11. [x] تسجيل المستخدمين (تجزئة كلمة المرور وحفظها ومطابقتها)
12. [ ] الإطلاق
	1. [ ] مسائل في الحماية (Security)
		1. بروتوكول أمان طبقة النقل (TLS)
		2. حماية معلومات الجلسة
		3. حماية تزوير الاستمارة: [هجمات CSRF](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF).
	2. [ ] الضبط (Configuration)
	3. [ ] النشر (Deployment)

## متطلبات المادة

للاستفادة من هذه المادة، يجب أن يكون لديك أساس متين في البرمجة بلغة بايثون.

راجع: المقدمة البايثونية للبرمجة باللغة العربية. وهو كتاب مجاني متوفِّر على الإنترنت يتطلب منك ثلاثة أشياء لاستيعاب مادته:
1. معرفة باللغة العربية
2. اهتمام بالمنطق
3. عقلية رياضية

## العمل العملي

الدروس من «تشغيل قاعدة البيانات» فصاعدًا تتضمن عملًا برمجيًا. ابدأ بنزِّل مستودع الورشة من [https://github.com/HassanAlgoz/codebase](https://github.com/HassanAlgoz/codebase)، ثم راجع [تعليمات العمل العملي](hands-on_instructions.md) لفهم مستودعَي الدروس والورشة، وتثبيت الأدوات، والتنقل بين الوسوم، والتعافي إن أخطأت.

## قاموس المصطلحات

راجع [قاموس المصطلحات](glossary.md) للمصطلحات العربية ومعادلاتها الإنجليزية في جميع الدروس.

## Snapshot navigation table

| Tag | Lesson(s) | What the student reaches |
| --- | --- | --- |
| `kf-00-empty-workshop` | [`05_cloud_computing.typ`](modules/database/05_cloud_computing.typ) start | Empty workshop codebase |
| `kf-01-db-container` | [`05_cloud_computing.typ`](modules/database/05_cloud_computing.typ) end | Local PostgreSQL + Adminer container setup |
| `kf-02-psycopg-connect` | [`08_db_connect_DB-API.md`](modules/database/08_db_connect_DB-API.md) end | Python connects to PostgreSQL with `psycopg` |
| `kf-03-sqlalchemy-core` | [`09`–`11_sql_alchemy.md`](modules/database/09_sql_alchemy.md) end | SQLAlchemy engine, tables, and CRUD demo |
| `kf-04-dbmate-migrations` | [`12_migrations.md`](modules/database/12_migrations.md) end | Migration files under `db/migrations/` |
| `kf-05-static-html` | [`03_html.md`](modules/frontend/03_html.md) end | Static HTML workshop files |
| `kf-06-css-basics` | [`04_css.md`](modules/frontend/04_css.md) end | Shared CSS connected to the HTML pages |
| `kf-07-starlette-server` | [`01_web_server.md`](modules/web_server/01_web_server.md) end | First `Starlette` app served by `uvicorn` |
| `kf-08-jinja-templates` | [`03_templates.md`](modules/web_server/03_templates.md) end | Jinja templates rendering context |
| `kf-09-search-page` | [`04_search.md`](modules/web_server/04_search.md) end | Search and pagination flow |
| `kf-10-pagination-refactor` | [`05_test_and_refactor.md`](modules/web_server/05_test_and_refactor.md) end | `utils.py` plus tests |
| `kf-11-session-settings` | [`06_session.md`](modules/web_server/06_session.md) end | Cookie-backed settings pages |
| `kf-12-async-db` | [`07_async.md`](modules/web_server/07_async.md) end | Async SQLAlchemy path and async question route |
