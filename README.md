# مهندس البرمجيات

هذه المادة إجابة لسؤال: "**كيف أنشئ تطبيقًا؟**"

وسأجيب من منظور مهندس برمجيات عمل كمهندس برمجيات ومطور شامل في عدة قطاعات، ورأى بعض الأنماط تتكرر، فتكونت لدي صورة بعد بحث طويل وتجرِبة وتفكير. ودفعًا للإملال وحِفظًا للأوقات والأعمار سأركز على الأهم فالمهم وأبتعد عن التنظير الممل، وأقدِّم خلاصةً أصيلة تهدي السالك في طريقه نحو الأتمته ليكون مهندس برمجيات.

## و1. المقدمة

1. [المقدمة](slides/01_intro.typ)

**محلاظة:** لك أن تبدأ من أي المرحلتين تريد ثم تأتي على الثانية.

## و2. مخطط البيانات ولغة الاستعلام SQL

1. [مخطط البيانات العلائقية](slides/02_relational_data_schema.typ)
2. [لغة SQL: DDL, DML, TCL](slides/03_sql_ddl_dml_tcl.typ)
   - إذا كنت تحب الممارسة مباشرة فإليك هذا الموقع: https://pgexercises.com/ حيث يتم طرح مسائل تتطلب منك البرمجة بلغة SQL، وتعرف ما إذا كانت إجابتك صحيحة أو لا فوْرًا.
   - وإذا كنت تحب الاستزادة على هذا الدرس، فراجع: [دورة sql المقدمة من جامعة هارفرد](https://cs50.harvard.edu/sql/).
3. [الاستعلام في لغة SQL](slides/04_sql_query.typ)

## و3. تشغيل قاعدة البيانات

1. [الحوسبة السحابية: تشغيل حاوية قاعدة البيانات من صورة Postgres:17.6 على الجهاز المحلي](slides/05_cloud_computing.typ)
2. استخدام برمجية قاعدة البيانات
   1. [الواجهة الرسومية (GUI)](slides/06_db_connect_GUI.md)
   2. [واجهة سطر الأوامر (CLI)](slides/07_db_connect_CLI.md)
   3. [واجهة برمجة التطبيقات (DB-API)](slides/08_db_connect_DB-API.md)
3. إطار بايثون لقواعد البيانات (SQLAlchemy)
   1. [تعريف قاعدة البيانات وإنشاء المخطط](slides/09_sql_alchemy.md)
   2. [إدارة البيانات](slides/10_sql_alchemy.md)
   3. [ملحق: أوامر الاستعلام](slides/11_sql_alchemy.md)
4. [متابعة تطورات المخطط](slides/12_migrations.md)

## و4. 

5. [الخادم والعميل](slides/13_client-server_architecture.typ)
6. [لغة المحتوى (HTML)](slides/14_html.typ)
7. [لغة التصفيف (CSS)](slides/15_css.typ)
8. [خادم الويب](slides/16_web_server.typ)
9.  [صياغة قوالب الصفحات وصب البيانات فيها](slides/17_data_plus_template_equals_html.typ)
10. [البحث](slides/18_search.typ)
11. [وقفة مع ضبط صحة المنطق](slides/19_refactor.typ)
12. [الجلسة (Cookies and Sessions)](slides/20_session.typ)
13. [اللاتزامن (Async I/O)](slides/21_async.typ)
14. [ ] مثال تطبيق شامل (Fullstack-app demo)
	1. [ ] لغة التخصيص (جافاسكريبت)
	2. [ ] الطور الثاني من HTML وهو (HTMX)
15. [x] تسجيل الدخول (Authentication)
16. [x] اشتراط المصادقة في المسارات (Middleware)
17. [x] تسجيل المستخدمين (تجزئة كلمة المرور وحفظها ومطابقتها)
18. [ ] الإطلاق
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
| `kf-00-empty-workshop` | [`06_database_up.md`](lessons/06_database_up.md) start | Empty workshop codebase |
| `kf-01-db-container` | [`06_database_up.md`](lessons/06_database_up.md) end | Local PostgreSQL + Adminer container setup |
| `kf-02-psycopg-connect` | [`07_app_connect_to_db.md`](lessons/07_app_connect_to_db.md) end | Python connects to PostgreSQL with `psycopg` |
| `kf-03-sqlalchemy-core` | [`09`–`11_sql_alchemy.md`](slides/09_sql_alchemy.md) end | SQLAlchemy engine, tables, and CRUD demo |
| `kf-04-dbmate-migrations` | [`12_migrations.md`](slides/12_migrations.md) end | Migration files under `db/migrations/` |
| `kf-05-static-html` | [`14_html.md`](lessons/14_html.md) end | Static HTML workshop files |
| `kf-06-css-basics` | [`15_css.md`](lessons/15_css.md) end | Shared CSS connected to the HTML pages |
| `kf-07-starlette-server` | [`16_web_server.md`](lessons/16_web_server.md) end | First `Starlette` app served by `uvicorn` |
| `kf-08-jinja-templates` | [`17_data_plus_template_equals_html.md`](lessons/17_data_plus_template_equals_html.md) end | Jinja templates rendering context |
| `kf-09-search-page` | [`18_search.md`](lessons/18_search.md) end | Search and pagination flow |
| `kf-10-pagination-refactor` | [`19_refactor.md`](lessons/19_refactor.md) end | `utils.py` plus tests |
| `kf-11-session-settings` | [`20_session.md`](lessons/20_session.md) end | Cookie-backed settings pages |
| `kf-12-async-db` | [`21_async.md`](lessons/21_async.md) end | Async SQLAlchemy path and async question route |
