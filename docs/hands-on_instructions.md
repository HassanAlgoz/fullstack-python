# تعليمات العمل العملي

هذه الصفحة مرجعٌ ثابتٌ لكل الدروس العملية. ارجع إليها عند الإعداد الأولي، أو عند الانتقال بين الوسوم، أو حين تريد إعادة ضبط مشروعك بعد خطأ. للمصطلحات العربية ومعادلاتها الإنجليزية، راجع [مسرد المصطلحات](glossary.md).

## المتطلبات

ثبِّت هذه الأدوات قبل أول درس عملي:

- [Git](https://git-scm.com/downloads)
- [Python 3.12+](https://www.python.org/downloads/)
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/)
- [Docker](https://docs.docker.com/get-started/get-docker/) (مع `docker compose`)

## الإعداد الأولي

### 1. نزِّل مستودع الورشة البرمجية

ابدأ من هنا. هذا المستودع فيه الكود الذي ستعمل عليه:

[https://github.com/HassanAlgoz/codebase-fullstack](https://github.com/HassanAlgoz/codebase-fullstack)

```sh
git clone https://github.com/HassanAlgoz/codebase-fullstack.git
cd codebase
```

**تحقق** أنك داخل مستودع الورشة:

```sh
git status
git tag -l 'kf-*'
```

يجب أن ترى وسومًا تبدأ بـ `kf-`. إن لم ترَها، راجع أنك نزّلت المستودع الصحيح.


### 2. نزِّل مستودع الدروس

في مجلد منفصل (مجاور لمجلد الورشة):

```sh
git clone https://github.com/HassanAlgoz/fullstack-python
cd fullstack-python
```

اقرأ الدروس من مجلد `lessons/` في هذا المستودع.


## جدول الوسوم

| وسم البداية | الدرس | وسم النهاية |
| --- | --- | --- |
| `kf-00-empty-workshop` | [`06_database_up.md`](06_database_up.md) | `kf-01-db-container` |
| `kf-01-db-container` | [`07_app_connect_to_db.md`](07_app_connect_to_db.md) | `kf-02-psycopg-connect` |
| `kf-02-psycopg-connect` | [`09`–`11_sql_alchemy.md`](../slides/09_sql_alchemy.md) | `kf-03-sqlalchemy-core` |
| `kf-03-sqlalchemy-core` | [`12_migrations.md`](../slides/12_migrations.md) | `kf-04-dbmate-migrations` |
| `kf-04-dbmate-migrations` | [`14_html.md`](14_html.md) | `kf-05-static-html` |
| `kf-05-static-html` | [`15_css.md`](15_css.md) | `kf-06-css-basics` |
| `kf-06-css-basics` | [`16_web_server.md`](16_web_server.md) | `kf-07-starlette-server` |
| `kf-07-starlette-server` | [`17_data_plus_template_equals_html.md`](17_data_plus_template_equals_html.md) | `kf-08-jinja-templates` |
| `kf-08-jinja-templates` | [`18_search.md`](18_search.md) | `kf-09-search-page` |
| `kf-09-search-page` | [`19_refactor.md`](19_refactor.md) | `kf-10-pagination-refactor` |
| `kf-10-pagination-refactor` | [`20_session.md`](20_session.md) | `kf-11-session-settings` |
| `kf-11-session-settings` | [`21_async.md`](21_async.md) | `kf-12-async-db` |


### 3. ثبِّت اعتماديات بايثون

من داخل مستودع الورشة:

```sh
uv sync --dev
```

## ما معنى الوسوم (tags)؟

كل وسم `kf-…` يلتقط **لقطة جاهزة** من الكود عند نقطة معيّنة في المسار التعليمي:

- وسم **البداية** لدرس: الحالة التي يُفترض أن تبدأ منها.
- وسم **النهاية** لدرس: الحالة التي تصل إليها إذا اتبعت الدرس كاملًا.

الوسوم ليست فروعًا للعمل اليومي. استعملها كنقاط مرجعية: انتقل إلى وسم البداية، ثم عدِّل الكود من هناك.

## البدء في درس عملي

لكل درس عملي، اتبع هذا النمط:

1. اقرأ الدرس من `lessons/` في مستودع الدروس.
2. انتقل إلى مستودع الورشة البرمجية.
3. انتقل إلى وسم البداية المذكور في الدرس.
4. نفِّذ خطوات الدرس.
5. تحقق من الإتمام بالاختبار المذكور في الدرس.
6. قارِن عملك بوسم النهاية.

مثال لدرس «تشغيل قاعدة البيانات» ([`06_database_up.md`](06_database_up.md)) — من **مستودع الورشة**:

```sh
git fetch --tags
git checkout kf-00-empty-workshop
```

بعد الانتهاء، قارِن عملك بوسم النهاية:

```sh
git diff kf-01-db-container
```

## الانتقال إلى الدرس التالي

أنهيت درسًا؟ من **مستودع الورشة**، انتقل إلى **وسم البداية** للدرس التالي (من رأس الدرس أو من [جدول الوسوم](#جدول-الوسوم)):

```sh
git fetch --tags
git checkout kf-02-psycopg-connect
```

**مثال:** بعد درس «ربط التطبيق بقاعدة البيانات»، الدرس التالي «SQLAlchemy» يبدأ من `kf-02-psycopg-connect`.

### الاطلاع على الحل المرجعي

```sh
git diff kf-02-psycopg-connect..kf-03-sqlalchemy-core
```

أو لمقارنة ملف واحد:

```sh
git diff kf-02-psycopg-connect..kf-03-sqlalchemy-core -- src/models.py
```

### الاطلاع على وسم النهاية مؤقتًا

```sh
git checkout kf-03-sqlalchemy-core
```

ثم عد إلى وسم البداية:

```sh
git checkout kf-02-psycopg-connect
```

## إن أفسدت شيئًا

### أريد التخلي عن كل تغييراتي والعودة إلى وسم البداية

```sh
git switch -C my-branch kf-00-empty-workshop
```

`-C` يعيد إنشاء الفرع من الوسم ويلغي التغييرات غير المحفوظة على ذلك الفرع.

### أريد حفظ محاولة فاشلة ثم البدء من جديد

```sh
git stash push -u -m "محاولة قبل إعادة الضبط"
git switch -C my-branch kf-00-empty-workshop
```

### أريد بداية نظيفة تمامًا

```sh
cd ..
rm -rf fullstack-python
git clone https://github.com/HassanAlgoz/codebase.git
cd fullstack-python-workshop
git checkout kf-00-empty-workshop
git switch -c lesson-03-database-up
```

### عدّلت ملفات كثيرة ولا أعرف أين الخطأ

1. احفظ ما لديك: `git stash push -u -m "backup"`
2. انتقل إلى وسم النهاية: `git checkout kf-01-db-container`
3. تأكد أن الحالة المرجعية تعمل (Docker، السكربت، الخادم…)
4. عد إلى فرعك وقارِن: `git diff kf-01-db-container`

## مشاكل شائعة

### «Cannot connect to the Docker daemon»

دوكر غير شغّال على جهازك. شغِّل Docker Desktop أو خدمة docker ثم أعد المحاولة. هذا عائق بنيوي، لا عائق في منطق الدرس.

### «error: pathspec 'kf-…' did not match any file(s)»

غالبًا أنت في مستودع الدروس لا مستودع الورشة. انتقل إلى مجلد `fullstack-python-workshop` وجرِّب:

```sh
git fetch --tags
git tag -l 'kf-*'
```

### «detached HEAD»

طبيعي عند `git checkout` على وسم. أنشئ فرع عمل فورًا:

```sh
git switch -c my-work
```

### عدّلت الملفات على وسم مباشرة

```sh
git switch -c my-work
```

أو أعد الضبط إن لم تكن تريد الاحتفاظ بالتغييرات:

```sh
git checkout -- .
```

### أوامر بايثون لا تعمل

استعمل `uv run` من داخل مستودع الورشة:

```sh
uv run python scripts/db_connect.py
uv run uvicorn main:app --reload
```

## أوامر سريعة متكررة

```sh
# من مستودع الورشة
uv sync --dev
docker compose up -d
docker compose down
uv run uvicorn main:app --reload
pytest .
```
