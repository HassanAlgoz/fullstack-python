#import "/template/slides-preamble.typ": lesson-deck

#show: lesson-deck.with(
  title: [وقفة مع ضبط صحة المنطق],
  subtitle: [ورشة بايثون الشاملة],
  institution: none,
  author: none,
)

= مسار العمل للطالب

== نبذة

راجع #link("hands-on_instructions.md")[تعليمات العمل العملي] للإعداد
الأولي والتنقل بين الوسوم والتعافي من الأخطاء.

- #strong[ابدأ من:] `kf-09-search-page`
- #strong[الهدف:] استخراج المنطق المساعد إلى `utils.py` وحمايته بـ
  doctest و pytest.
- #strong[ضع الاختبارات في:] `test_utils.py` وشغّلها قبل المتابعة.
- #strong[تحقق بـ:] `python3 utils.py` و `pytest .`
- #strong[قارِن بـ:] `kf-10-pagination-refactor`

= سبب #strong[إنشاء الإجراءات] (Extracting Functions)

== نبذة

تجزئة المهام التفصيلية وإعطاء كل مهمة اسمها ثم استخراجها وجعلها في
دالة\= يسهل قراءة النص. وهذا الذي فعلناه في الأمرين:

+ دالة البحث: `search_algorithm`
+ دالة التقسيم والترقيم: `paginate`

حيث استطعنا الإشارة إليها بإجمال في ثنايا الدالة الخادمة لمسار البحث:

```python
def search_page_paginated(request: Request):
	# ... details before

	results = search_algorithm(query, zen_of_python)
	paging = paginate(results_count, page, per_page)

	# ... details after
```

وسبب اختيارنا لهما ليس مجرَّد التسهيل، فهناك من تفاصيل نفس الإجراء ما كان
يُمكن استخراجه لكننا لم نفعل، وذلك في مثل:

```python
    # Parse input: read and convert query parameters to proper types
    query = request.query_params.get("q", "")
    page = int(request.query_params.get("page", 1))
    per_page = int(request.query_params.get("per_page", 5))
```

ومثل:

```python
    # Slice results to only include the current page
    idx_start = (page - 1) * per_page
    idx_end = idx_start + per_page
    results_sliced = results[idx_start:idx_end]
```

فقد اكتفينا بعنونتهما بتعليق يشرح الوظيفة بإيجاز. وكذلك فإنه يفيدنا في
تقسيم النص لأجزاء منطقيَّة بحسب مرحلة المعالجة. فالقراءة والتحويل لأنواع
المعطيات الصحيحة، من الطبيعي أن يكون في رأس الإجراء.

وقد ذكرنا
#link("https://halgoz.quarto.pub/pythonia/chapters/00_rewrite/03_functions.html#%D8%A5%D9%86%D8%B4%D8%A7%D8%A1-%D8%AF%D8%A7%D9%84%D8%A9")[في المقدمة البايثونية للبرمجة باللغة العربية -عند حديثنا عن الدالة-]،
أن من أسباب إنشاء الإجراء (استخراجه):

+ #strong[التكرار]: إذا وجدت أنك تكرر نفس القطعة البرمجية مرارًا
+ #strong[التعقيد]: إذا كانت العملية تحتاج لكد الذهن أو لمعرفة لا تتوفر
  عند الجميع
+ #strong[القابلية للتركيب]: إذا كانت القطعة ككل ذات وظيفة واضحة ومحددة،
  ورأيت أنها تنسجم مع غيرها من القطع إذا وضعت لها اسمًا

وعليه يتبين فيما سبق:

- في دالة البحث (`search_algorithm`) نرى أن الخوارزمية قابلة للتحسين؛ مع
  بقاء الشكل الخارجي (المدخلات والمخرجات).
- في دالة التقسيم والترقيم (`paginate`) فإننا نلاحظ وظيفة يتم تكرارها في
  صفحات كثيرة غير صفحة البحث هذه.
- وأن هاتين الدالتين لا تعتمد واحدة منهما على الأخرى، لكن يمكن تركيب
  التقسيم والترقيم بعد البحث كما فعلنا.

= اختبار صحَّة الإجراء

== نبذة

- ثم إن المعقَّد مما تصعب صياغته صحيحًا؛ لذا وجَبَ اختباره.
- وكذلك المكرر لا لصعوبته في نفسه ولكن لانتشار أثره في ثنايا الإجراءات
  الأخرى.
- ثم قد نختبر نتيجة المركَّب إن كان في ذلك تغطية لحالات يصعب تغطيتها
  مجزءًا.

== الطريقة الأولى: اختبار التوثيق

سنخرج دالة التصفح و#strong[نجعلها] في ملف `utils.py` اختصارًا لـ
(utilities) بمعنى #strong[المرافق] (Utilities)، ثم نقوم باستيرادها:

```python
from utils import paginate
```

يسمى النص الذي يكون في رأس الدالة بعد وصفها البرمجي، #strong[التوثيق]
(Documentation) ويختصر بكلمة `docs`؛ وهو وصف باللغة الإنجليزية، وهو يلخص
عمل الدالة:

```python
def paginate(total: int, page: int, per_page: int):
    """
    Returns a dictionary of pagination info.
    """
```

لكنه ليس كافيًا لوحده ولذلك نحتاج إلى `Args` لوصف المدخلات نفسها، وكذلك
`Returns` لوصف المخرجات:

```python
def paginate(total: int, page: int, per_page: int):
    """
    Returns a dictionary of pagination info.

    Args:
        total (int): Total number of items.
        page (int): Current page (1-based).
        per_page (int): Items per page.

    Returns:
        dict: {page, per_page, total_count, total_pages, has_next, has_previous, next_page, previous_page}
```

وليكون التوثيق حيًّا؛ فإن بايثون أضافت إمكانية تضمين أمثلة حقيقية؛ فنكتب
الاستدعاء بعد ثلاثة أسهم `<<<`، ثم نكتب النتيجة المتوقعة في السطر الذي
يليها مباشرة. وذلك تحت قسم الأمثلة: `Examples` على النحو التالي:

```python
def paginate(total: int, page: int, per_page: int):
    """
    Returns a dictionary of pagination info.

    Args:
        total (int): Total number of items.
        page (int): Current page (1-based).
        per_page (int): Items per page.

    Returns:
        dict: {page, per_page, total_count, total_pages, has_next, has_previous, next_page, previous_page}

    Examples:
        >>> paginate(23, 1, 5)
        {'page': 1, 'per_page': 5, 'total_count': 23, 'total_pages': 5, 'has_next': True, 'has_previous': False, 'next_page': 2, 'previous_page': None}

        # Single page edge case
        >>> paginate(4, 1, 10)
        {'page': 1, 'per_page': 10, 'total_count': 4, 'total_pages': 1, 'has_next': False, 'has_previous': False, 'next_page': None, 'previous_page': None}

        # Zero total items (empty result set)
        >>> paginate(0, 1, 10)
        {'page': 1, 'per_page': 10, 'total_count': 0, 'total_pages': 0, 'has_next': False, 'has_previous': False, 'next_page': None, 'previous_page': None}
    """
    total_pages = math.ceil(total / per_page)
    has_next = page < total_pages
    has_previous = page > 1
    next_page = page + 1 if has_next else None
    previous_page = page - 1 if has_previous else None

    return {
        "page": page,
        "per_page": per_page,
        "total_count": total,
        "total_pages": total_pages,
        "has_next": has_next,
        "has_previous": has_previous,
        "next_page": next_page,
        "previous_page": previous_page,
    }

if __name__ == "__main__":
    import doctest
    doctest.testmod()
```

لاحظ في آخر الملف قطعة `if __name__` ومعناها أن ما فيها مشروطٌ بتنفيذ
الوحدة ابتداءً لا باستيرادها. والنص الذي فيه هو اختبار لصحة التوثيق الذي
في هذه الوحدة
(#link("https://docs.python.org/3/library/doctest.html")[`doctest.testmod()`])
ولذلك فإنها تعمل فقط إذا نفذناها من سطر الأوامر هكذا:

```sh
python utils.py
```

فإذا لم يخرج لنا التنفيذ بأخطاء، عرفنا أن الأمثلة المكتوبة مطابقة
للواقع.

وطريقة اختبار التوثيق قد تنفع فيما هو بسيط، لكننا قد نحتاج لخصائص بايثون
الكاملة لاختبارات أكثر شمولاً، ولذلك سننظر في الطريقة الثانية..

== الطريقة الثانية: اختبار الوحدة

وأشهر الحزم -في بايثون- التي تمكِِّن من اختبار الوحدات (#strong[Unit Testing]): #link("https://docs.pytest.org/en/stable/")[pytest]، سنثبته:

```sh
uv add pytest
```

نستخرج الدالة كذلك إلى ملف `utils.py` حتى لا يختلط بباقي النص البرمجي.

ننظر أولاً في وصف الدالة الأولى -بغض النظر عن التفاصيل- لأن الوظيفة إنما
تُعرَف بحصر جميع المخرجات الناتجة عن جميع الاحتمالا للمدخلات:

```python
def search_algorithm(query: str, documents: list[str]) -> list[str]:
```

- المدخلات: نص بحث ومجموعة مستندات
- المخرجات: قائمة مرشَّحة من تلك المستندات

والاختبار هو سبرُ المدخلات الممكنة، والمخرجات المتوقعة التي تقابلها، بعد
أن نجمع الحالات لألا نكرر الحالة. كل ما عليك فعله هو كتابة ملف باسم
`utils_test.py` أو `test_utils.py` ثم كتابة اختبار دالة البحث بالشرطة
السفلية كذلك `test_search_algorithm`:

```python
def test_search_algorithm():
    docs = [
        "The grass is green", # 0
        "The sky is blue and the grass is green", # 1
        "The ocean is blue", # 2
    ]
    test_cases = [
        # existing words
        ((docs, "green"), [docs[0], docs[1]]),
        ((docs, "blue"), [docs[1], docs[2]]),

        # existing words with different case
        ((docs, "The"), docs),
        ((docs, "the"), docs),

        # non-existing words
        ((docs, "yellow"), []),

        # empty query
        ((docs, ""), docs),
    ]
    for (docs, query), expected in test_cases:
        got = search_algorithm(query, docs)
        assert got == expected
```

- أولاً `docs` هي قائمة بسيطة تمثِّل البيانات التي يتم البحث فيها.
- ثانيًا: `test_cases` فيه الزوج الأوَّل `,(docs, "green"))` مثلاً، هو
  المدخلات، ويتبعها المخرجات `[docs[0], docs[1]])`.
- ثالثًا: يتم استخراج المعطيات في كل مرة من هذا الجدول وتمريرها للدالة
  التي هي محل الاختبار: `search_algorithm` ثم نقارن #strong[النتيجة]
  (`got`) #strong[بالمتوقَّع] (`expected`) بعبارة #strong[التوكيد]
  `assert` التي تخرج بخطأ عند عدم المطابقة.

ثم نشغل الاختبارات:

```sh
pytest .
```

= فلسفة التطوير بالإجمال قبل التفصيل

== نبذة

بعد اكتساب خبرة في البرمجة، تتكون لدينا صورة أكبر مجرَّدة عن التفاصيل
الدقيقة؛ مما يساعد كثيرًا في تحديد ما يتم كتابته أولاً؛ فنبدأ من الكبير
إلى الصغير / من الإجمال إلى التفصيل. فيتبع المبرمج هذا الترتيب في كتابة
النص البرمجي:

+ يكتب #strong[حد الدالة] (Function Signature) أولاً؛ وهو: الاسم
  والمعطيات والمخرجات ووصفها (توثيقها)؛ #strong[دون أن يملأ تفاصيله]
  (وهذا مهم)
+ يكتب #strong[حالات الاختبار] (Test Cases) ثانيًا؛ وهي: استدعاءات
  بمدخلات مفترضة ومخرجات متوقعة. كما فعلنا في مثال خوارزمية البحث في:
  `test_cases`

وهو بين هذا وذاك ينتقل ويعود ويشكِّل الوحدة من الخارج. وإذا فرغ من ذلك؛
يبدأ بتشغيل الاختبار:

```sh
pytest .
```

وسيكون كل شيء أحمر، وكل حالة غير مطابقة؛ وذلك لأنه لم يكتب أي تفصيلٍ حتى
الآن. لكن ظهر له كل حالة يجب عليه تغطيتها، فلديه #strong[قائمة مهام]
(Todo list) مؤتمتة.

#block[
#set enum(numbering: "1.", start: 3)
+ يشرع بعد ذلك #strong[بملئ التفاصيل] (Implementation). وهو يعود بعد كل
  تعديلٍ ليرى ما تم من القائمة، وما انتقض بعد تمام، إلى أن يتم جميع
  المهام؛ وبالتالي يكون قد غطى جميع الحالات التي افترضها ابتداءً.
]

وقد لا يتأتى ذلك دائمًا -أقصد #strong[البدء] بالإجمال- مثلاً عند استكشاف
آليات جديدة لم نضبط تفاصيلها بعد.
