# 𒀭 نابو - Nabu AI - تطبيق تحليل النقوش المسمارية

تطبيق ويب متقدم يستخدم الذكاء الاصطناعي لتحليل صور النقوش القديمة مثل السومرية والأكادية.

## ✨ الميزات
- 📷 تحميل صور النقوش بصيغ متعددة (JPG, PNG)
- 🔍 تحليل تلقائي للنقوش المسمارية
- 🌍 دعم لغات متعددة (السومرية والأكادية)
- 📖 شرح معاني الرموز مع السياق التاريخي
- ⚡ أداء سريع ومحسّن
- 🎨 واجهة مستخدم جميلة وسهلة الاستخدام

## 🛠️ المتطلبات
- Python 3.8+
- pip (مدير الحزم)

## 📥 التثبيت

### 1. استنساخ المستودع
```bash
git clone https://github.com/hpsajjad21-debug/ancient-inscription-ai.git
cd ancient-inscription-ai
```

### 2. إنشاء بيئة افتراضية
```bash
python -m venv .venv
```

### 3. تفعيل البيئة الافتراضية

**على Linux/Mac:**
```bash
source .venv/bin/activate
```

**على Windows:**
```bash
.venv\Scripts\activate
```

### 4. تثبيت المكتبات المطلوبة
```bash
pip install -r requirements.txt
```

## 🚀 التشغيل

### تشغيل محلي
```bash
streamlit run ancient_inscription_ai/app.py
```

أو:
```bash
bash run_local.sh
```

سيتم فتح التطبيق على `http://localhost:8501`

### تشغيل على Streamlit Cloud
[https://ancient-inscription-ai-t5ndjanxxnuw4xpt8pcepp.streamlit.app/](https://ancient-inscription-ai-t5ndjanxxnuw4xpt8pcepp.streamlit.app/)

## 📖 كيفية الاستخدام

1. اختر صورة النقش من جهازك (JPG أو PNG)
2. اختر نوع النص (سومري أو أكادي)
3. انتظر معالجة الصورة
4. اعرض النتائج:
   - الصورة الأصلية والمعالجة
   - الترجمة الكاملة للنص
   - تفاصيل كل رمز مع السياق التاريخي

## 📦 المكتبات المستخدمة
- streamlit 1.53.1
- opencv-python-headless 4.13.0.90
- numpy 2.4.1
- Pillow 12.1.0
- deep-translator 1.11.4
- PyPDF2 3.0.1
- reportlab 4.4.9

## 🐛 استكشاف الأخطاء

**المشكلة: الصورة لا تُرفع**
- تأكد من استخدام صورة بصيغة JPG أو PNG
- تأكد من أن حجم الصورة معقول

**المشكلة: الكشف بطيء**
- هذا سلوك طبيعي - حاول صور بجودة أفضل

---

**الإصدار:** 2.0.0 | **الحالة:** ✅ يعمل بنجاح
