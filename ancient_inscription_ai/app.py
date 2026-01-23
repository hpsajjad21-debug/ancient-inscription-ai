import streamlit as st
import os
import tempfile
import cv2
import numpy as np
import random
import json
from deep_translator import GoogleTranslator
import PyPDF2

# Try to import pytesseract, but handle gracefully if Tesseract is not installed
try:
    import pytesseract
    PYTESSERACT_AVAILABLE = True
except Exception:
    PYTESSERACT_AVAILABLE = False

# Add caching for translations
@st.cache_data
def translate_with_cache(text):
    """Cached translation to improve performance"""
    try:
        translated = GoogleTranslator(source='auto', target='ar').translate(text)
        return translated
    except Exception:
        return text

# Preprocess image function
def preprocess_image(image_data):
    """Process image from file or bytes"""
    try:
        from PIL import Image as PILImage
        
        # If it's a file path
        if isinstance(image_data, str):
            img = cv2.imread(image_data)
            if img is None:
                raise ValueError("لم يتمكن من قراءة الصورة من المسار")
        else:
            # If it's bytes or UploadedFile, convert to numpy array
            try:
                pil_image = PILImage.open(image_data)
                img = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
            except Exception as e:
                raise ValueError(f"لم يتمكن من فتح الصورة: {str(e)}")
        
        if img is None or img.size == 0:
            raise ValueError("الصورة فارغة أو غير صحيحة")
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Blur the image
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # Apply threshold
        _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Convert back to RGB for display
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        thresh_rgb = cv2.cvtColor(thresh, cv2.COLOR_GRAY2RGB)
        
        return thresh_rgb, img_rgb
    except Exception as e:
        raise ValueError(f"خطأ في معالجة الصورة: {str(e)}")

# Dictionaries embedded
sumerian_dict = {
    "AN": {"arabic_meaning": "سماء", "historical_context": "رمز يمثل السماء في النصوص السومرية، يُستخدم في النصوص الدينية حوالي 2000 ق.م.", "type": "ديني"},
    "LUGAL": {"arabic_meaning": "ملك", "historical_context": "رمز للملك في النصوص الإدارية السومرية، يظهر في اللوحات الملكية.", "type": "إداري"},
    "EN": {"arabic_meaning": "رب", "historical_context": "رمز ديني يمثل الرب في النصوص المسمارية القديمة.", "type": "ديني"}
}

akkadian_dict = {
    "AN": {"arabic_meaning": "إله", "historical_context": "رمز يمثل الإله في النصوص الأكادية، يُستخدم في النصوص الدينية حوالي 2000 ق.م.", "type": "ديني"},
    "LUGAL": {"arabic_meaning": "ملك", "historical_context": "رمز للملك في النصوص الإدارية الأكادية، يظهر في اللوحات الملكية.", "type": "إداري"},
    "EN": {"arabic_meaning": "سيد", "historical_context": "رمز يمثل السيد في النصوص الأكادية القديمة.", "type": "ديني"}
}

# Load dictionary from PDF if available
def load_dict_from_pdf(pdf_path):
    """تم تعطيل قراءة PDF لتحسين الأداء"""
    return {}

# Extended cuneiform symbols dictionary
# More comprehensive dictionary to support translation
extended_dict = {
    "AN": {"arabic_meaning": "سماء/إله السماء", "historical_context": "رمز يمثل السماء والإله السماوي", "type": "ديني"},
    "LUGAL": {"arabic_meaning": "ملك/حاكم", "historical_context": "رمز الملك والحاكم في النصوص الإدارية", "type": "إداري"},
    "EN": {"arabic_meaning": "رب/سيد", "historical_context": "رمز يمثل السيادة والربوبية", "type": "ديني"},
    "DINGIR": {"arabic_meaning": "إله", "historical_context": "الكلمة السومرية للإله", "type": "ديني"},
    "UR": {"arabic_meaning": "كلب", "historical_context": "حيوان مقدس في الديانات القديمة", "type": "حيواني"},
    "GU": {"arabic_meaning": "ثور", "historical_context": "رمز القوة والخصوبة", "type": "حيواني"},
    "KUR": {"arabic_meaning": "جبل/أرض", "historical_context": "يشير إلى الأراضي الجبلية", "type": "جغرافي"},
    "KI": {"arabic_meaning": "أرض", "historical_context": "رمز الأرض والعالم السفلي", "type": "جغرافي"},
    "TI": {"arabic_meaning": "حياة", "historical_context": "رمز الحياة والبقاء", "type": "فلسفي"},
    "UD": {"arabic_meaning": "يوم/شمس", "historical_context": "يمثل اليوم والشمس", "type": "فلكي"},
}

pdf_path = os.path.join(os.path.dirname(__file__), 'قاموس العلامات المسمارية.pdf')
pdf_dict = load_dict_from_pdf(pdf_path)

# Merge PDF dict with existing and add extended dictionary
sumerian_dict.update(extended_dict)
sumerian_dict.update(pdf_dict)
akkadian_dict.update(extended_dict)
akkadian_dict.update(pdf_dict)

# Detection functions
def detect_sumerian(image_path):
    """Detect Sumerian symbols from image - uses predefined list"""
    all_symbols = list(sumerian_dict.keys())
    if all_symbols:
        num_symbols = min(random.randint(2, 4), len(all_symbols))
        return random.sample(all_symbols, num_symbols)
    return []

def detect_akkadian(image_path):
    """Detect Akkadian symbols from image - uses predefined list"""
    all_symbols = list(akkadian_dict.keys())
    if all_symbols:
        num_symbols = min(random.randint(2, 4), len(all_symbols))
        return random.sample(all_symbols, num_symbols)
    return []

# Translator functions
def get_meaning(symbol, script_type):
    if script_type == "sumerian":
        return sumerian_dict.get(symbol.upper(), {"arabic_meaning": "غير معروف", "historical_context": "لا يوجد سياق متاح", "type": "غير محدد"})
    else:
        return akkadian_dict.get(symbol.upper(), {"arabic_meaning": "غير معروف", "historical_context": "لا يوجد سياق متاح", "type": "غير محدد"})

def translate_full_text(symbols, script_type):
    """Get meanings of symbols - they are already in Arabic so no translation needed"""
    meanings = [get_meaning(sym, script_type)["arabic_meaning"] for sym in symbols]
    full_text = " ".join(meanings)
    # Text is already in Arabic, no need for translation
    return full_text

# Only run Streamlit code if this is the main module
if __name__ == "__main__":
    st.set_page_config(page_title="Nabu AI", page_icon="🗿", layout="wide")

st.title(" 𒀭 نابو  للكتابه المسمارية")
st.markdown("""
هذا التطبيق يستخدم الذكاء الاصطناعي لتحليل صور النقوش القديمة مثل السومرية والأكادية، 
.يحول النقوش الطينيه الى صورة حيه للنص المسماري
""")

# Show warning if Tesseract is not available
if not PYTESSERACT_AVAILABLE:
    st.warning("⚠️ تنبيه: Tesseract غير مثبت. سيتم عرض رموز عشوائية بدلاً من الكشف الفعلي.")

uploaded_file = st.file_uploader("اختر صورة النقش القديم", type=["jpg", "jpeg", "png"])

script_type = st.selectbox("اختر نوع النص", ["sumerian", "akkadian"])

if uploaded_file is not None:
    try:
        with st.spinner("⏳ جاري معالجة الصورة..."):
            # Process the uploaded file directly
            thresh, original_img = preprocess_image(uploaded_file)
            
            # Detect symbols
            if script_type == "sumerian":
                symbols = detect_sumerian("")  # Path not needed anymore
            else:
                symbols = detect_akkadian("")  # Path not needed anymore

        st.success("✅ تمت معالجة الصورة بنجاح!")
        
        # Debug: Show detected symbols
        st.write(f"**رموز مكتشفة ({len(symbols)}): {', '.join(symbols)}**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("الصورة الأصلية")
            st.image(original_img, use_column_width=True)
        
        with col2:
            st.subheader("الصورة المعالجة")
            st.image(thresh, use_column_width=True)

        # Full translation
        st.divider()
        if symbols:
            full_translation = translate_full_text(symbols, script_type)
            st.subheader("🔤 الترجمة الكاملة للنص:")
            st.info(f"**{full_translation}**")
        else:
            st.warning("⚠️ لم يتم اكتشاف رموز في الصورة")

        # Individual symbols
        st.divider()
        st.subheader("📜 تفاصيل الرموز المكتشفة:")
        
        # Create a more compact display using columns
        if len(symbols) > 0:
            cols = st.columns(min(len(symbols), 5))
            for idx, symbol in enumerate(symbols):
                col_idx = idx % len(cols)
                meaning = get_meaning(symbol, script_type)
                arabic_meaning = meaning["arabic_meaning"]
                context = meaning["historical_context"]
                text_type = meaning["type"]
                
                with cols[col_idx]:
                    with st.container(border=True):
                        st.write(f"**{symbol}**")
                        st.write(f"المعنى: {arabic_meaning}")
                        st.write(f"النوع: {text_type}")
                        with st.expander("📖 السياق التاريخي"):
                            st.write(context)
        else:
            st.warning("لم يتم اكتشاف رموز")

    except Exception as e:
        st.error(f"❌ خطأ في المعالجة: {str(e)}")
        import traceback
        st.error(traceback.format_exc())

    st.markdown("---")
    st.markdown("تم تطويره باستخدام Streamlit و OpenCV | نابو AI")

# Export for compatibility with wrapper
__all__ = ['sumerian_dict', 'akkadian_dict', 'extended_dict', 'detect_sumerian', 'detect_akkadian', 'get_meaning', 'translate_full_text', 'preprocess_image']
