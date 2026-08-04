# فهرس المصطلحات

## أدوار التطوير والمعمارية

| English | Arabic |
| :--- | ---: |
| **Software Engineer**: Someone who builds software systems with an engineering mindset | **مهندس برمجيات**: من يبني أنظمة برمجية بمنهج هندسي |
| **Full-stack Developer**: Covers service, UI, deployment, and maintenance | **المبرمج الشامل**: يغطي الخدمة والواجهة والإطلاق والصيانة |
| **Front-end Developer**: Focuses on the user interface | **مطور الأمامية**: يركز على واجهة المستخدم |
| **Back-end Developer**: Focuses on servers and data | **مطور الخلفية**: يركز على الخوادم والبيانات |
| **DevOps Engineer**: Automates deployment, operations, and infrastructure | **مهندس عمليات التطوير**: يؤتمت الإطلاق والصيانة والبنية |
| **Frontend**: What the user sees and interacts with | **الوجه الأمامي**: ما يراه المستخدم ويتفاعل معه |
| **Backend**: Server, data, and service layer | **الوجه الخلفي**: طبقة الخوادم والبيانات والخدمات |
| **Presentation Logic**: Manages appearance and backend communication | **منطق العرض**: إدارة المظهر والاتصال بالخلفية |
| **Service**: Software that runs business logic | **الخدمة**: برمجية تنفّذ منطق العمل |
| **Business Logic**: Application rules and behavior | **منطق العمل**: قواعد وسلوك التطبيق |
| **API (Application Programming Interface)**: Programmatic interface between systems | **الواجهة البرمجية للتطبيقات**: واجهة برمجية بين الأنظمة |
| **API Integration**: Connecting multiple services | **تكامل الواجهات البرمجية**: ربط خدمات متعددة |
| **Shell**: Interprets user commands | **الصدفة**: تستقبل أوامر المستخدم وتفسرها |
| **Kernel**: Executes core OS work | **النواة**: تنفّذ العمل الفعلي في نظام التشغيل |

---

## تخطيط البيانات والعلاقات

| English | Arabic |
| :--- | ---: |
| **Data Schema**: Template that gives data its structure | **مخطط البيانات**: القالب الذي تأخذ البيانات شكله |
| **Record**: A single row in a table | **سجل**: صف واحد في جدول |
| **Attribute**: A column describing a property | **صفة**: عمود يصف خاصية |
| **Relation**: A set of attributes assigned to records | **علاقة**: مجموعة صفات تُنسَب لسجلات |
| **Value**: Cell content for an attribute in a record | **قيمة**: محتوى خلية لصفة في سجل |
| **Cell**: Intersection of a row and column | **الخلية**: تقاطع صف وعمود |
| **Intrinsic Attribute**: Defined directly, not derived | **صفة أصلية**: تُحدَّد مباشرة، لا تُشتق |
| **Derived Attribute**: Computed from one or more attributes | **صفة مشتقة**: تُحسب من صفة أو أكثر |
| **Simple Attribute**: Single non-composite value | **صفة بسيطة**: قيمة واحدة غير مركّبة |
| **Composite Attribute**: Contains nested structure | **صفة مركّبة**: تتضمن بنية فرعية |
| **Multi-value Attribute**: Attribute with multiple values | **تعددية قيمة الصفة**: صفة لها أكثر من قيمة |
| **Cardinality**: Relationship type between entities | **درجة التعددية**: نوع العلاقة بين كيانين |
| **One-to-one (1:1)**: One entity maps to one entity | **الاختصاص**: علاقة واحد إلى واحد |
| **One-to-many (1:M)**: One entity maps to many | **التعدد من طرف واحد**: علاقة واحد إلى كثير |
| **Many-to-many (M:M)**: Many entities map to many | **التعدد من الطرفين**: علاقة كثير إلى كثير |
| **Identifier (ID)**: Value that distinguishes a record | **المعرّف**: قيمة تميّز سجلًا |
| **Uniqueness**: No duplicate values | **الفرادة**: عدم تكرار القيمة |
| **Primary Key**: Attribute that uniquely identifies each record | **المفتاح الأساسي**: صفة تميّز كل سجل |
| **Foreign Key**: Reference to a primary key in another relation | **المفتاح الأجنبي**: إشارة لمفتاح أساسي في علاقة أخرى |
| **Relational Database**: Database linking tables with keys | **قاعدة البيانات العلائقية**: قاعدة تربط الجداول بمفاتيح |
| **Functional Definition**: Design driven by usage and operations | **التعريف الوظيفي**: تصميم مبني على الاستخدام والعمليات |
| **Fact Finding**: Exploring events the system produces | **سبر الوقائع**: استكشاف الأحداث التي يولّدها النظام |
| **Selection**: Query that filters records | **الاختيار**: استعلام يفلتر سجلات |
| **Aggregation / Summary**: Query that computes quantities | **التلخيص**: استعلام يحسب كميات |
| **Category**: Categorical dimension for grouping | **الصنف**: بعد نوعي للتجميع |
| **Time**: Time dimension for grouping | **الزمان**: بعد زمني للتجميع |
| **Place / Location**: Location dimension for grouping | **المكان**: بعد مكاني للتجميع |

---

## SQL وقواعد البيانات

| English | Arabic |
| :--- | ---: |
| **SQL (Structured Query Language)**: Language for managing relational data | **لغة الاستعلام المنضبطة**: لغة SQL لإدارة البيانات |
| **RDBMS (Relational DBMS)**: Systems like PostgreSQL | **نظم إدارة قواعد البيانات العلائقية**: برمجيات مثل PostgreSQL |
| **Declarative Language**: Describes outcome, not execution steps | **لغة وصفية**: تصف النتيجة لا خطوات التنفيذ |
| **Procedural Language**: Describes sequential execution steps | **لغة إجرائية**: تصف خطوات التنفيذ بالتتابع |
| **DDL (Data Definition Language)**: CREATE/ALTER/DROP commands | **لغة تعريف البيانات**: أوامر CREATE/ALTER/DROP |
| **DML (Data Manipulation Language)**: INSERT/SELECT/UPDATE/DELETE commands | **لغة معالجة البيانات**: أوامر INSERT/SELECT/UPDATE/DELETE |
| **DCL (Data Control Language)**: Permission commands | **لغة التحكم في البيانات**: أوامر الصلاحيات |
| **TCL (Transaction Control Language)**: BEGIN/COMMIT/ROLLBACK commands | **لغة التحكم في المعاملات**: أوامر BEGIN/COMMIT/ROLLBACK |
| **CRUD (Create, Read, Update, Delete)**: The four basic data operations | **إنشاء / قراءة / تحديث / حذف**: العمليات الأربع على البيانات |
| **Full Scan**: Reading a table row by row | **المسح الكامل**: قراءة الجدول صفًا صفًا |
| **Index**: Structure that speeds up lookup | **الفهرس**: هيكل يسرّع البحث |
| **UUID (Universally Unique Identifier)**: Globally unique identifier | **المعرّف الفريد العالمي**: معرّف عالمي فريد |
| **Constraints**: Rules that enforce data validity | **القيود**: قواعد تضبط صحة البيانات |
| **Transaction**: Group of operations that succeed or fail together | **المعاملة**: مجموعة عمليات تنجح أو تفشل معًا |
| **Isolation**: Concurrent transactions do not interfere | **العزل**: عدم تأثير المعاملات المتزامنة على بعضها |
| **Sub-query**: Query nested inside another query | **الاستعلام المضمّن**: استعلام داخل استعلام |
| **CTE (Common Table Expression)**: Temporary named result set starting with WITH | **تعبير الجدول المشترك**: جدول مؤقت يبدأ بـ WITH |
| **Aggregation Functions**: COUNT, SUM, AVG, etc. | **دوال التجميع**: COUNT, SUM, AVG, … |
| **Filtering before aggregation**: WHERE clause | **الترشيح قبل التجميع**: شرط WHERE |
| **Filtering after aggregation**: HAVING clause | **الترشيح بعد التجميع**: شرط HAVING |
| **Database**: Software that stores and retrieves data | **قاعدة البيانات**: برمجية تخزّن وتسترجع البيانات |

---

## البيئة، دوكر، والاتصال

| English | Arabic |
| :--- | ---: |
| **Storage System**: Software or service that stores and retrieves data | **نظام تخزين**: برمجية أو خدمة تخزّن وتسترجع البيانات |
| **Infrastructure Team**: Team that provisions servers, databases, and runtime | **فريق البنية التحتية**: فريق يجهّز الخوادم وقواعد البيانات وبيئة التشغيل |
| **Port**: Number a service listens on for network connections | **منفذ**: رقم تستمع عليه الخدمة لطلبات الشبكة |
| **Local Development**: Running software on your own machine | **التطوير المحلي**: تشغيل البرمجيات على جهازك |
| **Deployment**: Publishing and running an application in a target environment | **النشر**: إطلاق التطبيق وتشغيله في بيئة الهدف |
| **Managed Cloud**: Cloud platform that runs infrastructure for you | **سحابة مُدارة**: منصة سحابية تُشغِّل البنية التحتية نيابةً عنك |
| **On-premise**: Environment you operate yourself, not a managed cloud | **غير مُدارة / محليًّا**: بيئة تشغِّلها بنفسك لا عبر سحابة مُدارة |
| **Source Code**: Human-readable program text before compilation | **نص برمجي**: النص القابل للقراءة قبل التجميع |
| **Compiled**: Translated from source into machine instructions | **مجمَّع / Compiled**: مُترجم من المصدر إلى تعليمات آلية |
| **Binary Instructions**: Machine code the CPU executes | **تعليمات ثنائية**: أوامر آلية ينفّذها المعالج |
| **Executable**: File that can be run directly by the OS | **ملف قابل للتشغيل**: ملف يُشغَّل مباشرةً بواسطة نظام التشغيل |
| **Idle State**: Program stored on disk | **حالة ركود**: البرمجية محفوظة على القرص |
| **Running State**: Program executing in memory | **حالة جريان**: البرمجية قيد التنفيذ في الذاكرة |
| **Process**: A running program instance | **إجراء**: نسخة برمجية قيد التشغيل |
| **Package**: Bundle of binaries, libraries, and configuration | **حزمة**: مجموعة ثنائيات ومكتبات وإعدادات معًا |
| **Installer**: Program that installs software onto the host | **مثبّت**: برنامج يثبّت البرمجيات على الجهاز |
| **Manual Installer**: Traditional host-level software installation | **مثبّت يدوي**: التثبيت التقليدي مباشرةً على الجهاز المضيف |
| **App Store**: Marketplace for downloading applications | **متجر**: سوق لتنزيل التطبيقات |
| **Environment**: Runtime context for a program | **بيئة**: الظرف الذي تعمل فيه البرمجية |
| **CPU Architecture**: Processor family such as x86, x64, or ARM | **معماريّة المعالج**: عائلة المعالج مثل x86 أو x64 أو ARM |
| **Configuration Files**: Files that hold runtime settings | **ملفات التهيئة**: ملفات تحفظ إعدادات التشغيل |
| **Network**: I/O path for communication with other systems | **الشبكة**: مسار I/O للتواصل مع أنظمة أخرى |
| **Storage**: I/O path for persisting data to disk | **المخزن**: مسار I/O لحفظ البيانات على القرص |
| **Hardware**: CPU, memory, storage | **العتاد**: المعالج والذاكرة والتخزين |
| **Host**: Machine that runs containers or VMs | **المضيف / الجهاز المضيف**: الجهاز الذي تُشغَّل عليه الحاويات أو VMs |
| **Virtualization**: Splitting hardware into virtual machines | **الافتراضية**: تقسيم موارد جهاز إلى أجهزة افتراضية |
| **Mainframes**: Large centralized computers | **حواسيب كبيرة**: حواسيب مركزية ضخمة (Mainframes) |
| **Cloud Computing**: On-demand computing over the internet | **الحوسبة السحابية**: حوسبة حسب الطلب عبر الإنترنت |
| **Data Center**: Facility that hosts servers and storage | **مراكز البيانات**: منشآت تستضيف الخوادم والتخزين |
| **On Demand**: Resources requested when needed | **حسب الحاجة**: موارد تُطلب عند الحاجة |
| **IaaS (Infrastructure as a Service)**: Rent VMs; you manage OS and up | **IaaS / بنية كخدمة**: تأجير VMs؛ أنت تدير نظام التشغيل فما فوق |
| **PaaS (Platform as a Service)**: Platform runs runtime and database for you | **PaaS / منصة كخدمة**: المنصة تُشغِّل وقت التشغيل وقاعدة البيانات |
| **Hypervisor**: Software that runs virtual machines | **Hypervisor**: برمجية تُشغِّل الأجهزة الافتراضية |
| **Container**: Lightweight isolated runtime | **الحاوية**: بيئة تشغيل معزولة خفيفة |
| **Virtual Machine (VM)**: Full OS-isolated environment | **الجهاز الافتراضي**: بيئة كاملة بنظام تشغيل مستقل |
| **Full OS**: Complete operating system inside a VM image | **نظام تشغيل كامل**: نظام تشغيل كامل داخل صورة VM |
| **Image**: Template for a container or VM | **صورة**: قالب ينبثق منه حاوية أو جهاز |
| **Docker**: Platform for building and running containers | **دوكر**: منصة لبناء وتشغيل الحاويات |
| **Container Runtime**: Engine that starts and manages containers | **مُشغِّل حاويات**: محرّك يُشغِّل ويدير الحاويات |
| **Docker Compose**: Tool to describe and run multi-container apps | **Docker Compose**: أداة لوصف وتشغيل تطبيقات متعددة الحاويات |
| **Docker Hub**: Public registry of container images | **Docker Hub / مستودع الصور**: سجل عام لصور الحاويات |
| **Environment Variables**: Key-value settings read at startup | **متغيرات البيئة**: إعدادات مفتاح–قيمة تُقرأ عند بدء التشغيل |
| **Key-Value**: Pair such as `NAME=value` | **مفتاح = قيمة**: زوج مثل `NAME=value` |
| **Ops (Operations)**: Team or role that runs infrastructure | **المشغِّل**: دور أو فريق يُشغِّل البنية التحتية |
| **Dev (Developer)**: Team or role that builds application code | **المطوِّر**: دور أو فريق يبني كود التطبيق |
| **Runnable Package**: Self-contained bundle ready to run | **حزمة قابلة للتشغيل**: حزمة متكاملة جاهزة للتشغيل |
| **Database**: Software that stores and retrieves data | **قاعدة البيانات**: برمجية تخزّن وتسترجع البيانات |
| **Connection**: Channel between app and database | **الاتصال**: قناة بين التطبيق وقاعدة البيانات |
| **Connection String**: Connection information string | **نص الاتصال**: سلسلة معلومات الاتصال |
| **Cursor**: Object that executes queries and fetches results | **المؤشر**: كائن ينفّذ الاستعلامات ويجلب النتائج |
| **Connection Pool**: Reusable pool of open connections | **مجمع الاتصالات**: مجموعة اتصالات جاهزة لإعادة الاستخدام |
| **Driver**: Library that talks to a database system | **السائق**: مكتبة تتصل بنظام قاعدة بيانات |
| **Dialect**: SQL variation per database system | **اللهجة**: اختلاف SQL بين أنظمة قواعد البيانات |
| **Engine**: Manages connections and SQL translation | **المحرك**: يدير الاتصالات وترجمة SQL |
| **Metadata**: Code-level schema description | **البيانات الوصفية**: وصف بنية الجداول في الكود |
| **Framework**: Library that shapes how you develop | **الإطار**: مكتبة تفرض طريقة تنظيم التطوير |
| **Reflection**: Reading schema from DB into code | **العكس**: قراءة المخطط من القاعدة إلى الكود |
| **Migration**: Tracking schema changes over time | **الترحيل**: تتبّع تغييرات المخطط عبر الزمن |
| **Change Scripts**: SQL files describing changes | **نصوص التغيير**: ملفات SQL للتعديل |
| **Migration Scripts**: Up/down migration files | **نصوص الترحيل**: ملفات up/down للترحيل |
| **Version Control System (VCS)**: Tracks file history over time | **نظام التحكم بالنسخ**: يتتبع تاريخ الملفات |
| **SQL Injection**: Exploiting user input in queries | **حقن SQL**: استغلال إدخال المستخدم في الاستعلام |

---

## الويب: الخادم والعميل

| English | Arabic |
| :--- | ---: |
| **Server**: Serves content and handles requests | **الخادم**: يقدّم المحتوى ويعالج الطلبات |
| **Client**: Consumes content and sends requests | **العميل**: يستهلك المحتوى ويرسل الطلبات |
| **Web Browser**: Client specialized for web pages | **متصفّح الشبكة**: عميل مخصّص لصفحات الويب |
| **Resource**: Representation of data or an action | **المورد**: تمثيل لبيانات أو عملية |
| **URL (Uniform Resource Locator)**: Address of a resource on the network | **محدّد المورد الموحّد**: عنوان المورد على الشبكة |
| **Link**: Clickable address | **الرابط**: عنوان قابل للنقر |
| **Domain**: Server location name | **النطاق**: اسم موضع الخادم |
| **Path**: Address part after the domain | **المسار**: جزء العنوان بعد النطاق |
| **HTTP Message**: Request or response exchanged over HTTP | **رسالة HTTP**: طلب أو جواب يُتبادل عبر HTTP |
| **Request**: Message from client to server | **الطلب**: رسالة من العميل إلى الخادم |
| **Response**: Message from server to client | **الجواب**: رسالة من الخادم إلى العميل |
| **HTTP method**: Verb that says what to do with the resource (e.g. GET, POST) | **طريقة HTTP**: فعل يحدد المطلوب من المورد (مثل GET وPOST) |
| **GET**: Retrieve a single resource from its URI | **GET**: جلب مورد واحد من عنوانه |
| **POST**: Create a new resource in an existing collection | **POST**: إنشاء مورد جديد داخل مجموعة موجودة |
| **PUT**: Replace a resource entirely (full replacement) | **PUT**: استبدال المورد كاملًا |
| **PATCH**: Update fields on a resource (partial update; preferred over PUT) | **PATCH**: تحديث حقول في المورد (تحديث جزئي؛ مفضّل على PUT) |
| **DELETE**: Delete a resource at its URI | **DELETE**: حذف المورد من عنوانه |
| **Idempotent**: Repeating an action has the same effect as doing it once | **أثر واحد**: تكرار الإجراء يعطي نفس أثر تشغيله مرة واحدة |
| **HTTP status code**: Numeric code in the response that classifies the outcome | **رمز حالة HTTP**: رقم في الجواب يصنّف نتيجة الطلب |
| **2xx Success**: Request succeeded | **2xx نجاح**: الطلب نجح |
| **200 OK**: Content is ready | **200 حسنًا**: المحتوى جاهز |
| **201 Created**: A new resource was created (often after POST) | **201 أُنشئ**: مورد جديد (غالبًا بعد POST) |
| **204 No Content**: Success with no response body (e.g. after DELETE) | **204 بلا محتوى**: نجح الطلب دون جسم للإرجاع |
| **3xx Redirection**: Further action needed to reach the resource | **3xx توجيه**: يلزم إجراء إضافي للوصول إلى المورد |
| **301 Moved Permanently**: Resource moved to a permanent new URL | **301 نُقل دائمًا**: عنوان دائم جديد |
| **302 Found**: Temporary redirect | **302 توجيه مؤقت**: إعادة توجيه مؤقتة |
| **303 See Other**: Redirect then fetch the target with GET | **303 انظر غيره**: اتبع الوجهة بـ GET |
| **304 Not Modified**: Use the cached copy | **304 لم يُعدَّل**: استخدم النسخة في الحافظة |
| **4xx Client error**: Problem with the request | **4xx مشكلة عند العميل**: خلل في الطلب |
| **400 Bad Request**: Missing or invalid sent data | **400 طلب خاطئ**: بيانات ناقصة أو غير صالحة |
| **401 Unauthorized**: Missing or invalid credentials | **401 غير مصرَّح**: المفتاح مفقود أو غير صالح |
| **403 Forbidden**: Authenticated but not allowed for this resource | **403 مَحْظُور**: مصرَّح لكن ليس إلى ما قصدت |
| **404 Not Found**: Resource does not exist | **404 غير موجود**: المورد غير موجود |
| **429 Too Many Requests**: Rate limit exceeded | **429 طلبات كثيرة جدًا**: تجاوز الحد المسموح |
| **5xx Server error**: Problem on the server side | **5xx مشكلة عند الخادم**: خلل في جهة الخادم |
| **500 Internal Server Error**: Unspecified server-side failure | **500 خطأ داخلي**: خطأ عام غير محدد في الخادم |
| **502 Bad Gateway**: Proxy got an invalid response from another server | **502 بوابة سيئة**: الوسيط تلقى ردًا غير صالح من خادم آخر |
| **503 Service Unavailable**: Temporarily unavailable (load or maintenance) | **503 خدمة غير متاحة**: ضغط عالي أو صيانة |
| **504 Gateway Timeout**: Timed out waiting for another server | **504 انتهت مهلة البوابة**: انتظار رد من خادم آخر طال أكثر من اللازم |
| **Cache**: Stored copy of a response for reuse | **الحافظة**: نسخة مخزّنة من الجواب لإعادة استخدامها |
| **Protocol**: Communication rules (e.g. HTTP/HTTPS) | **بروتوكول**: قواعد التواصل (مثل HTTP/HTTPS) |
| **Hypermedia Controls**: Links, forms, and media that drive HTTP | **عناصر التحكم**: روابط واستمارات وصور تتفاعل مع HTTP |
| **Web Server**: Receives HTTP and responds | **خادم الويب**: يستقبل HTTP ويرد عليه |
| **Async / Asynchronous**: Non-blocking execution while waiting on I/O | **اللاتزامن**: تنفيذ غير مت blocking أثناء انتظار I/O |
| **Handler**: Function run for a route | **المدبّر**: دالة تُنفَّذ عند طلب مسار |
| **Static Site**: Prebuilt files served as-is | **الموقع الثابت**: ملفات جاهزة تُقدَّم كما هي |
| **Proxy**: Layer between client and service | **الوسيط**: طبقة بين العميل والخدمة |
| **Reverse Proxy**: Front-facing proxy distributing requests | **الوسيط العكسي**: يستقبل الطلبات ويوزّعها على خوادم |
| **Load Balancer**: Distributes requests across servers | **موزّع الجهد**: يوزّع الطلبات على خوادم متعددة |
| **Stateless Protocol**: Each request is independent | **ناقل عديم الحالة**: كل طلب مستقل عن السابق |
| **Session**: Context linking one client's requests | **الجلسة**: سياق يربط طلبات عميل واحد |
| **Cookies**: Data the browser stores and sends with requests | **ملفات تعريف الارتباط**: بيانات يحفظها المتصفّح ويرسلها مع الطلبات |
| **Signature**: Ensures data integrity | **التوقيع**: يضمن سلامة البيانات |
| **Query Parameters**: Parameters after ? in a URL | **محدّدات الاستعلام**: معاملات بعد ? في الرابط |
| **Context**: Values injected into a template | **السياق**: قيم تُحقَن في القالب |
| **Pagination**: Splitting results into pages | **التصفح / الترقيم**: تقسيم النتائج إلى صفحات |
| **Redirect**: Sending the browser to another URL | **إعادة التوجيه**: إرسال المتصفّح لعنوان آخر |
| **Post/Redirect/Get (PRG)**: After POST, redirect then show with GET so refresh does not resubmit | **Post/Redirect/Get**: بعد POST نعيد التوجيه ثم نعرض بـ GET حتى لا يعيد التحديث الإرسال |
| **File upload**: Sending a file from the browser to the server | **رفع الملفات**: إرسال ملف من المتصفّح إلى الخادم |
| **Denial of Service (DoS)**: Attack that exhausts resources so the service becomes unavailable | **حجب الخدمة**: هجوم يستنزف الموارد حتى يتعذّر تقديم الخدمة |
| **Multipart form data (`multipart/form-data`)**: Form encoding that can carry files | **استمارة متعددة الأجزاء**: ترميز استمارة يحمل ملفات |
| **MIME type / Content-Type**: Media type of a payload (e.g. `image/png`) | **نوع MIME / نوع المحتوى**: نوع الوسيط مثل `image/png` |
| **`enctype`**: Form attribute that sets the submission encoding | **ترميز الإرسال**: خاصية الاستمارة التي تحدد ترميز الإرسال |
| **File explorer**: UI to browse, filter, and manage files | **مستكشف الملفات**: واجهة لاستعراض الملفات وإدارتها |
| **Select all**: Control that selects or clears every visible row | **تحديد الكل**: عنصر يحدد كل الصفوف الظاهرة أو يلغيها |
| **Drag and drop**: Pointing-device gesture to move or drop items | **السحب والإفلات**: سحب عنصر وإفلاته بمؤشر الإدخال |

---

## htmx والوسائط الفائقة

| English | Arabic |
| :--- | ---: |
| **AJAX (Asynchronous JavaScript And XML)**: Browser technique for HTTP requests without a full page reload; response often HTML or JSON today | **AJAX**: تقنية يرسل بها المتصفح طلبات HTTP دون إعادة تحميل الصفحة كاملة؛ الجواب اليوم غالبًا HTML أو JSON |
| **htmx**: Library that extends HTML with attributes for AJAX requests and DOM swaps | **htmx**: مكتبة توسّع HTML بسمات لطلبات AJAX وتبديل أجزاء الصفحة |
| **Hypermedia Controls**: Links, forms, and media that drive HTTP | **عناصر التحكم**: روابط واستمارات وصور تتفاعل مع HTTP |
| **Transclusion**: Including one document (or fragment) inside another | **التضمين**: إدراج مستند أو جزء منه داخل مستند آخر |
| **HATEOAS (Hypertext As The Engine Of Application State)**: Server drives the UI by sending hypertext with available actions | **النص التشعبي محرّك حالة التطبيق**: الخادم يوجّه الواجهة بإرسال نص تشعبي يتضمن الإجراءات المتاحة |
| **Trigger**: Event that causes an htmx request | **المحفّز**: الحدث الذي يطلق طلب htmx |
| **Target**: Element that receives the swapped response | **الهدف**: العنصر الذي يستقبل جواب التبديل |
| **Swap**: How response HTML is placed into the DOM | **التبديل**: كيفية وضع HTML الجواب في شجرة الصفحة |
| **Morph swap**: Merge new HTML into existing DOM nodes to preserve state | **التبديل بالدمج**: دمج HTML الجديد في العقد الحالية للحفاظ على الحالة |
| **Out-of-Band (OOB) swap**: Update an element matched by `id` outside the main target | **تبديل خارج النطاق**: تحديث عنصر يُطابق بـ `id` خارج الهدف الرئيسي |
| **Partial (`<hx-partial>`)**: Response fragment with an explicit target for multi-updates | **الجزء الجزئي**: جزء جواب يحدّد هدفًا صريحًا لتحديثات متعددة |
| **Request indicator**: UI cue shown while an htmx request is in flight | **مؤشر الطلب**: إشارة للمستخدم أثناء انتظار جواب htmx |
| **HCON (htmx Configuration Object Notation)**: Mini config language for structured htmx attributes | **ترميز كائن إعدادات htmx**: لغة إعدادات مصغّرة لسمات htmx المنظمة |
| **CDN (Content Delivery Network)**: Hosted copy of assets served from edge servers | **شبكة توصيل المحتوى**: نسخة مستضافة من الملفات تُقدَّم من خوادم طرفية |

---

## HTML و CSS و Jinja

| English | Arabic |
| :--- | ---: |
| **HTML (HyperText Markup Language)**: Language for building web pages | **لغة ترميز النص التشعبي**: لغة بناء صفحات الويب |
| **CSS (Cascading Style Sheets)**: Language for visual styling | **لغة أوراق الأنماط المتتالية**: لغة تنسيق المظهر |
| **JavaScript**: Language for browser-side behavior | **جافاسكريبت**: لغة تخصيص السلوك في المتصفّح |
| **Element**: HTML building block like `<p>` or `<a>` | **عنصر**: بناء HTML مثل `<p>` أو `<a>` |
| **Attributes**: Settings on an element like `href` | **الخصائص**: إعدادات على العنصر مثل `href` |
| **Attribute**: Same as HTML attribute | **السمة**: مرادف لـ «خاصية» في HTML |
| **Content**: Text between opening and closing tags | **المحتوى**: ما بين وسمي الفتح والإغلاق |
| **Anchor (`<a>`)**: Link element for navigation | **عنصر الرابط**: `<a>` للانتقال بين الصفحات |
| **Paragraph (`<p>`)**: Paragraph element | **عنصر الفقرة**: `<p>` لفقرة نصية |
| **Line Break (`<br>`)**: Line break element | **الكسر**: `<br>` لسطر جديد |
| **Inline Frame (`<iframe>`)**: Embedded page frame | **الإطار المضمّن**: `<iframe>` لعرض صفحة داخل صفحة |
| **Form**: Element for submitting user input | **الاستمارة**: `<form>` لإرسال مدخلات المستخدم |
| **Input Elements**: Fields like `<input>` and `<select>` | **عناصر الإدخال**: حقول مثل `<input>` و `<select>` |
| **Head**: Page metadata section | **الرأس**: `<head>` لمعلومات الصفحة |
| **Body**: Visible page content | **الجسد**: `<body>` للمحتوى الظاهر |
| **Root**: Top-level `<html>` element | **الجذر**: `<html>` العنصر الأعلى |
| **Selectors**: Rules for targeting elements in CSS | **المحدّدات**: قواعد اختيار عناصر في CSS |
| **Properties**: CSS settings like `color` | **الخصائص**: إعدادات CSS مثل `color` |
| **Classes**: Style groups via `.class` | **الأصناف**: مجموعات تنسيق بـ `.class` |
| **Template**: HTML skeleton with placeholders | **القالب**: هيكل HTML مع placeholders |
| **Jinja**: Python templating engine | **جنجا**: محرّك القوالب في بايثون |
| **Macro**: Reusable template fragment | **ماكرو**: قالب فرعي قابل لإعادة الاستخدام |
| **Wiki**: Collection of interlinked articles | **الموسوعة**: مجموعة مقالات مترابطة بروابط |
| **CMS (Content Management System)**: App to create, edit, and publish content | **نظام إدارة المحتوى**: تطبيق لإنشاء المحتوى وتحريره ونشره |
| **Markdown**: Lightweight plain-text markup | **ماركداون**: ترميز نصي خفيف للمحتوى |
| **Wikilink**: Internal link syntax between wiki pages (e.g. Obsidian `[[…]]`) | **الرابط الداخلي**: رابط بين صفحات الموسوعة (مثل `[[…]]`) |
| **Estimated reading time**: Approximate minutes to read a text | **وقت القراءة المقدر**: تقدير دقائق لقراءة النص |
| **Version control (for content)**: Keeping prior snapshots of each edit | **التحكم بالإصدارات**: حفظ نسخ سابقة لكل تعديل |
| **WYSIWYG**: Editor that shows formatted output while writing | **المحرر المرئي**: محرر يعرض النتيجة المنسّقة أثناء الكتابة |

---

## الاختبار والبرمجة

| English | Arabic |
| :--- | ---: |
| **Function / Procedure**: Named piece of code | **الإجراء / الدالة**: قطعة برمجية مسماة |
| **Refactoring**: Improving code structure without changing behavior | **إعادة الهيكلة**: تحسين بنية الكود دون تغيير السلوك |
| **Extract Function**: Moving repeated logic into a function | **استخراج الإجراء**: نقل منطق متكرر إلى دالة |
| **Function Signature**: Name, parameters, and return type | **حد الدالة**: الاسم والمعاملات ونوع المخرج |
| **Documentation (Docstring)**: Text explaining a function | **التوثيق**: نص يشرح الدالة |
| **Doctest**: Running examples embedded in docs | **اختبار التوثيق**: تشغيل الأمثلة داخل التوثيق |
| **Unit Testing**: Testing a function or unit in isolation | **اختبار الوحدة**: اختبار دالة أو وحدة بمعزل |
| **Assert**: Check a condition in a test | **التوكيد**: التحقق من شرط في الاختبار |
| **Context Manager**: `with` block for automatic resource handling | **مدير السياق**: `with` لإدارة الموارد تلقائيًا |
| **Computation**: CPU work like arithmetic and comparison | **حساب**: عمليات CPU مثل الجمع والمقارنة |
| **I/O (Input/Output)**: Network or disk read/write | **إدخال وإخراج**: قراءة/كتابة شبكة أو قرص |
| **Synchronous (Sync)**: Wait for each step to finish | **التزامن**: انتظار خطوة تكتمل قبل التالية |
| **Asynchronous (Async)**: Do other work while waiting | **اللاتزامن**: متابعة عمل آخر أثناء الانتظار |
| **Utilities**: Shared helper functions | **المرافق**: دوال مساعدة مشتركة |

---

## اختصارات شائعة

| English | Arabic |
| :--- | ---: |
| **API**: Application Programming Interface | **API**: واجهة برمجية |
| **ASGI**: Asynchronous Server Gateway Interface | **ASGI**: واجهة بوابة خادم غير متزامنة |
| **CPU**: Central Processing Unit | **CPU**: وحدة المعالجة المركزية |
| **CRUD**: Create, Read, Update, Delete | **CRUD**: إنشاء، قراءة، تحديث، حذف |
| **CSS**: Cascading Style Sheets | **CSS**: لغة التصفيف |
| **DDL**: Data Definition Language | **DDL**: لغة تعريف البيانات |
| **DML**: Data Manipulation Language | **DML**: لغة معالجة البيانات |
| **CMS**: Content Management System | **CMS**: نظام إدارة المحتوى |
| **DNS**: Domain Name System | **DNS**: نظام أسماء النطاقات |
| **GUI**: Graphical User Interface | **GUI**: واجهة مستخدم رسومية |
| **HTML**: HyperText Markup Language | **HTML**: لغة المحتوى |
| **HTTP**: HyperText Transfer Protocol | **HTTP**: بروتوكول نقل النص التشعبي |
| **HTTPS**: HTTP Secure | **HTTPS**: HTTP مشفّر |
| **I/O**: Input/Output | **I/O**: إدخال وإخراج |
| **IaaS**: Infrastructure as a Service | **IaaS**: بنية كخدمة |
| **PaaS**: Platform as a Service | **PaaS**: منصة كخدمة |
| **JSON**: JavaScript Object Notation | **JSON**: تنسيق تبادل بيانات |
| **ORM**: Object-Relational Mapping | **ORM**: موفّق العلاقات والكائنات |
| **OS**: Operating System | **OS**: نظام التشغيل |
| **SQL**: Structured Query Language | **SQL**: لغة الاستعلام المنضبطة |
| **TLS**: Transport Layer Security | **TLS**: أمان طبقة النقل |
| **URI**: Uniform Resource Identifier | **URI**: معرّف موحد للموارد |
| **URL**: Uniform Resource Locator | **URL**: محدّد موحد للمورد |
| **UUID**: Universally Unique Identifier | **UUID**: معرّف فريد عالمي |
| **VCS**: Version Control System | **VCS**: نظام التحكم بالنسخ |
| **VM**: Virtual Machine | **VM**: جهاز افتراضي |
| **WYSIWYG**: What You See Is What You Get | **WYSIWYG**: ما تراه هو ما تحصل عليه |
| **YAML**: YAML Ain't Markup Language | **YAML**: لغة وصف للملفات |
