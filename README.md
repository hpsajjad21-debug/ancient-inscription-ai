# Ancient Inscription AI

تطبيق ويب يستخدم الذكاء الاصطناعي لتحليل النقوش القديمة مثل المسمارية والهيروغليفية.

## الميزات
- تحميل صور النقوش
- تحليل بالذكاء الاصطناعي
- شرح المعاني بالعربية مع السياق التاريخي
- توضيح بصري للرموز

## التثبيت
1. قم بتثبيت Python 3.8+
2. أنشئ بيئة افتراضية: `python -m venv .venv`
3. فعل البيئة: `.venv\Scripts\activate` (على Windows)
4. تثبيت المتطلبات: `pip install -r requirements.txt`

## التشغيل
في الطرفية، بعد تفعيل البيئة:
```
streamlit run streamlit_app.py
```

أو على Streamlit Cloud:
```
streamlit run ancient_inscription_ai/app.py
```

أو باستخدام Python مباشرة:
```
python -m streamlit run streamlit_app.py
```

إذا واجهت مشاكل في PowerShell، استخدم Command Prompt (cmd) بدلاً من PowerShell.

## استكشاف الأخطاء
- إذا حدث خطأ SSL، تأكد من تحديث pip: `python -m pip install --upgrade pip certifi`
- لـ pytesseract، قم بتثبيت Tesseract من https://github.com/UB-Mannheim/tesseract/wiki وأضف المسار إلى PATH.

## الاستخدام
1. اختر صورة النقش
2. حدد نوع النص (مسماري أو هيروغليفي)
3. شاهد النتائج

## ملاحظات
- النماذج الحالية تجريبية؛ للدقة، استخدم نماذج Hugging Face المتخصصة.
- يستخدم deep-translator للترجمة إلى العربية، والذي يعمل مع Python 3.14.
- تأكد من تثبيت Tesseract لـ pytesseract إذا لزم الأمر.