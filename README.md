# مكتبة py_automapper للغة APL

مكتبة automapper للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `automapper`.

## التثبيت

```
عمار مكتبة تحميل py_automapper
```

أو من داخل مشروعك:

```apl
استورد automapper
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `automapper`، فلازم تكون متسطبة:

```
pip install py-automapper
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 16، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوتومابير_مابير_ينيتياليزير_إنشاء_مابير` | `automapper.mapper_initializer.create_mapper` | دالة |
| `اوتومابير_وتيلس_هل_بريميتيف` | `automapper.utils.is_primitive` | دالة |
| `اوتومابير_وتيلس_هل_تسلسل` | `automapper.utils.is_sequence` | دالة |
| `اوتومابير_وتيلس_هل_ديكتيوناري` | `automapper.utils.is_dictionary` | دالة |
| `اوتومابير_وتيلس_هل_سوبسكريبتابل` | `automapper.utils.is_subscriptable` | دالة |
| `اوتومابير_وتيلس_هل_ينوم` | `automapper.utils.is_enum` | دالة |
| `اوتومابير_وتيلس_وبجيكت_يحتوي` | `automapper.utils.object_contains` | دالة |
| `اوتومابير_يكستينسيونس_افتراضي_مدّد` | `automapper.extensions.default.extend` | دالة |
| `اوتومابير_يكستينسيونس_بيدانتيك_سبيك_فونكتيون` | `automapper.extensions.pydantic.spec_function` | دالة |
| `اوتومابير_يكستينسيونس_بيدانتيك_مدّد` | `automapper.extensions.pydantic.extend` | دالة |
| `اوتومابير_يكستينسيونس_سقلالتشيمي_سبيك_فونكتيون` | `automapper.extensions.sqlalchemy.spec_function` | دالة |
| `اوتومابير_يكستينسيونس_سقلالتشيمي_سقلالتشيمي_سبيك_ديسيد` | `automapper.extensions.sqlalchemy.sqlalchemy_spec_decide` | دالة |
| `اوتومابير_يكستينسيونس_سقلالتشيمي_مدّد` | `automapper.extensions.sqlalchemy.extend` | دالة |
| `اوتومابير_يكسيبتيونس_دوبليكاتيد_ريجيستراتيون_خطأ` | `automapper.exceptions.DuplicatedRegistrationError` | دالة |
| `اوتومابير_يكسيبتيونس_سيركولار_ريفيرينك_خطأ` | `automapper.exceptions.CircularReferenceError` | دالة |
| `اوتومابير_يكسيبتيونس_مابينج_خطأ` | `automapper.exceptions.MappingError` | دالة |
